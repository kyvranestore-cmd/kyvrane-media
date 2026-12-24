package main

import (
	"errors"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"syscall"
	"time"
	"unsafe"

	"golang.org/x/sys/windows"
	"golang.org/x/sys/windows/registry"
)

var (
	shell32          = windows.NewLazySystemDLL("shell32.dll")
	procFileOp       = shell32.NewProc("SHFileOperationW")
	procQueryRecycle = shell32.NewProc("SHQueryRecycleBinW")
	procEmptyRecycle = shell32.NewProc("SHEmptyRecycleBinW")
)

// longPath erlaubt Pfade über 260 Zeichen.
func longPath(p string) string {
	if len(p) < 248 || strings.HasPrefix(p, `\\`) {
		return p
	}
	return `\\?\` + p
}

func attrs(info os.FileInfo) uint32 {
	if d, ok := info.Sys().(*syscall.Win32FileAttributeData); ok {
		return d.FileAttributes
	}
	return 0
}

// isCloudOnly: Platzhalter von OneDrive & Co. Lesen würde den Download auslösen.
func isCloudOnly(info os.FileInfo) bool {
	return attrs(info)&(windows.FILE_ATTRIBUTE_OFFLINE|windows.FILE_ATTRIBUTE_RECALL_ON_DATA_ACCESS|windows.FILE_ATTRIBUTE_RECALL_ON_OPEN) != 0
}

func isHidden(info os.FileInfo) bool {
	return attrs(info)&(windows.FILE_ATTRIBUTE_HIDDEN|windows.FILE_ATTRIBUTE_SYSTEM) != 0 || isCloudOnly(info)
}

func skipDir(string) bool { return false }

func isAdmin() bool { return windows.GetCurrentProcessToken().IsElevated() }

func fixedDrives() []driveInfo {
	mask, _ := windows.GetLogicalDrives()
	var out []driveInfo
	for i := range 26 {
		if mask&(1<<i) == 0 {
			continue
		}
		root := string(rune('A'+i)) + `:\`
		p, _ := windows.UTF16PtrFromString(root)
		if t := windows.GetDriveType(p); t != windows.DRIVE_FIXED && t != windows.DRIVE_REMOVABLE {
			continue
		}
		buf := make([]uint16, 261)
		label := ""
		if windows.GetVolumeInformation(p, &buf[0], uint32(len(buf)), nil, nil, nil, nil, 0) == nil {
			label = windows.UTF16ToString(buf)
		}
		out = append(out, driveInfo{Path: root, Label: label})
	}
	return out
}

func known(id *windows.KNOWNFOLDERID) string {
	p, err := windows.KnownFolderPath(id, windows.KF_FLAG_DONT_VERIFY)
	if err != nil {
		return ""
	}
	return p
}

func downloadsDir() string { return known(windows.FOLDERID_Downloads) }

func userFolders() [][2]string {
	return [][2]string{{"Downloads", downloadsDir()}, {"Desktop", known(windows.FOLDERID_Desktop)},
		{"Dokumente", known(windows.FOLDERID_Documents)}, {"Bilder", known(windows.FOLDERID_Pictures)},
		{"Videos", known(windows.FOLDERID_Videos)}, {"Musik", known(windows.FOLDERID_Music)}, {"OneDrive", os.Getenv("OneDrive")}}
}

func systemDirs() []string {
	return []string{os.Getenv("SystemRoot"), os.Getenv("ProgramFiles"), os.Getenv("ProgramFiles(x86)"), os.Getenv("ProgramW6432"), os.Getenv("ProgramData")}
}

func appDataDirs() []string {
	return []string{os.Getenv("LOCALAPPDATA"), os.Getenv("APPDATA"), filepath.Join(filepath.Dir(os.Getenv("LOCALAPPDATA")), "LocalLow")}
}

type shFileOp struct {
	hwnd     uintptr
	fn       uint32
	from, to *uint16
	flags    uint16
	aborted  int32
	names    uintptr
	title    *uint16
}

func moveToTrash(paths []string) {
	runtime.LockOSThread()
	defer runtime.UnlockOSThread()
	if windows.CoInitializeEx(0, windows.COINIT_APARTMENTTHREADED) == nil {
		defer windows.CoUninitialize()
	}
	const (
		foDelete = 3
		// ALLOWUNDO|NOCONFIRMATION|SILENT|NOERRORUI|WANTNUKEWARNING:
		// passt etwas nicht in den Papierkorb, fragt Windows selbst nach.
		flags = 0x40 | 0x10 | 0x4 | 0x400 | 0x4000
	)
	do := func(list []string) uintptr {
		var from []uint16
		for _, p := range list {
			u, err := windows.UTF16FromString(p)
			if err != nil {
				continue
			}
			from = append(from, u...)
		}
		if len(from) == 0 {
			return 0
		}
		from = append(from, 0)
		op := shFileOp{fn: foDelete, from: &from[0], flags: flags}
		r, _, _ := procFileOp.Call(uintptr(unsafe.Pointer(&op)))
		runtime.KeepAlive(from)
		if op.aborted != 0 {
			return 0 // Nutzer hat abgelehnt, nicht erneut fragen
		}
		return r
	}
	if do(paths) != 0 && len(paths) > 1 { // eine gesperrte Datei stoppt den ganzen Stapel
		for _, p := range paths {
			if _, err := os.Lstat(p); err == nil {
				do([]string{p})
			}
		}
	}
}

type recycleInfo struct {
	cb   uint32
	_    uint32
	size int64
	n    int64
}

func recycleBin() (int64, int64) {
	q := recycleInfo{}
	q.cb = uint32(unsafe.Sizeof(q))
	if r, _, _ := procQueryRecycle.Call(0, uintptr(unsafe.Pointer(&q))); r != 0 {
		return 0, 0
	}
	return q.size, q.n
}

func emptyRecycleBin() error {
	if r, _, _ := procEmptyRecycle.Call(0, 0, 7); r != 0 { // keine Rückfrage, kein Fenster, kein Ton
		return fmt.Errorf("Papierkorb: 0x%x", uint32(r))
	}
	return nil
}

func reveal(p string) error {
	// Explorer versteht nur /select,"pfad" als rohe Kommandozeile; Anführungszeichen gibt es in Pfaden nicht.
	cmd := exec.Command("explorer.exe")
	cmd.SysProcAttr = &syscall.SysProcAttr{CmdLine: `explorer.exe /select,"` + filepath.Clean(p) + `"`}
	if err := cmd.Start(); err != nil {
		return errors.New("Der Explorer lässt sich nicht öffnen.")
	}
	go cmd.Wait()
	return nil
}

func showError(msg string) {
	t, _ := windows.UTF16PtrFromString(msg)
	c, _ := windows.UTF16PtrFromString("Röntgen")
	windows.MessageBox(0, t, c, windows.MB_ICONERROR)
}

func openWindow(url string) error {
	var tries []string
	for _, exe := range []string{"msedge.exe", "chrome.exe", "brave.exe"} {
		for _, root := range []registry.Key{registry.LOCAL_MACHINE, registry.CURRENT_USER} {
			if k, err := registry.OpenKey(root, `SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\`+exe, registry.QUERY_VALUE); err == nil {
				if v, _, err := k.GetStringValue(""); err == nil {
					tries = append(tries, strings.Trim(v, `"`))
				}
				k.Close()
			}
		}
	}
	for _, env := range []string{"ProgramFiles(x86)", "ProgramFiles"} {
		tries = append(tries, filepath.Join(os.Getenv(env), `Microsoft\Edge\Application\msedge.exe`))
	}
	for _, exe := range tries {
		if _, err := os.Stat(exe); err != nil {
			continue
		}
		cmd := exec.Command(exe, "--app="+url, "--user-data-dir="+filepath.Join(configDir, "Fenster"),
			"--no-first-run", "--no-default-browser-check", "--window-size=1320,880")
		if cmd.Start() == nil {
			go cmd.Wait()
			return nil
		}
	}
	return windows.ShellExecute(0, nil, windows.StringToUTF16Ptr(url), nil, nil, windows.SW_SHOWNORMAL)
}

func junkRules() []junkRule {
	local, roam, home := os.Getenv("LOCALAPPDATA"), os.Getenv("APPDATA"), os.Getenv("USERPROFILE")
	in := func(base string, subs ...string) (out []string) {
		if base == "" {
			return nil
		}
		for _, s := range subs {
			out = append(out, filepath.Join(base, s))
		}
		return
	}
	browser := func(base string) []string {
		return in(base, `*\Cache\Cache_Data`, `*\Code Cache`, `*\GPUCache`, `ShaderCache`, `GrShaderCache`)
	}
	electron := func(base string) []string {
		return in(base, `Cache\Cache_Data`, `Code Cache`, `GPUCache`, `CachedData`)
	}
	cat := func(l ...[]string) (out []string) {
		for _, x := range l {
			out = append(out, x...)
		}
		return
	}
	sub := func(base, p string) string {
		if base == "" {
			return ""
		}
		return filepath.Join(base, p)
	}
	day := 24 * time.Hour
	return []junkRule{
		{ID: "temp", Name: "Temporäre Dateien", Desc: "Reste von Installationen und Programmen, älter als 3 Tage.", Globs: cat(in(local, "Temp"), in(os.Getenv("SystemRoot"), "Temp")), MinAge: 3 * day, Default: true},
		{ID: "browser", Name: "Browser-Cache", Desc: "Chrome, Edge, Brave, Opera, Firefox. Logins, Verlauf und Lesezeichen bleiben. Browser am besten vorher schließen.", Globs: cat(
			browser(sub(local, `Google\Chrome\User Data`)), browser(sub(local, `Microsoft\Edge\User Data`)), browser(sub(local, `BraveSoftware\Brave-Browser\User Data`)),
			in(local, `Opera Software\*\Cache\Cache_Data`, `Opera Software\*\*\Cache\Cache_Data`, `Mozilla\Firefox\Profiles\*\cache2`)), Default: true},
		{ID: "apps", Name: "App-Cache", Desc: "Discord, Slack, Teams, VS Code. Wird beim nächsten Start neu geladen.", Globs: cat(
			electron(sub(roam, "discord")), electron(sub(roam, "Slack")), electron(sub(roam, `Microsoft\Teams`)), electron(sub(roam, "Code"))), Default: true},
		{ID: "crash", Name: "Absturzberichte", Desc: "Speicherabbilder und Fehlerberichte.", Globs: in(local, "CrashDumps", `Microsoft\Windows\WER\ReportArchive`, `Microsoft\Windows\WER\ReportQueue`), Default: true},
		{ID: "thumbs", Name: "Vorschaubilder", Desc: "Miniaturansichten des Explorers. Windows baut sie neu auf.", Globs: in(local, `Microsoft\Windows\Explorer`), Match: "thumbcache_*.db", Default: false},
		{ID: "shader", Name: "Grafik-Cache", Desc: "Shader von NVIDIA, AMD und DirectX. Spiele können danach beim ersten Start kurz ruckeln.", Globs: in(local, "D3DSCache", `NVIDIA\DXCache`, `NVIDIA\GLCache`, `AMD\DxCache`, `AMD\DxcCache`), Default: false},
		{ID: "dev", Name: "Entwickler-Cache", Desc: "npm, pip, Yarn. Pakete werden bei Bedarf neu geladen.", Globs: cat(in(local, `npm-cache\_cacache`, `pip\cache`, `Yarn\Cache`), in(home, `.cache\pip`)), Default: false},
	}
}
