package main

import (
	"encoding/json"
	"errors"
	"os"
	"runtime"
	"sort"
	"strings"
	"sync"
	"sync/atomic"
	"time"

	"github.com/shirou/gopsutil/v4/cpu"
	"github.com/shirou/gopsutil/v4/disk"
	"github.com/shirou/gopsutil/v4/host"
	"github.com/shirou/gopsutil/v4/mem"
	"github.com/shirou/gopsutil/v4/net"
	"github.com/shirou/gopsutil/v4/process"
)

type procGroup struct {
	Name  string  `json:"name"`
	Count int     `json:"count"`
	CPU   float64 `json:"cpu"`
	Mem   uint64  `json:"mem"`
	Lock  bool    `json:"lock"`
}

type sample struct {
	Cores    []float64   `json:"cores"`
	CPU      float64     `json:"cpu"`
	Model    string      `json:"model"`
	MemUsed  uint64      `json:"memUsed"`
	MemTotal uint64      `json:"memTotal"`
	Down     float64     `json:"down"`
	Up       float64     `json:"up"`
	Read     float64     `json:"read"`
	Write    float64     `json:"write"`
	Uptime   uint64      `json:"uptime"`
	Procs    []procGroup `json:"procs"`
	NumProcs int         `json:"numProcs"`
}

var latest atomic.Pointer[[]byte]

type procSeen struct {
	p    *process.Process
	name string
	cpu  float64
}

var (
	procMu    sync.Mutex
	procCache = map[int32]*procSeen{}
)

func sampleLoop() {
	model := ""
	if c, err := cpu.Info(); err == nil && len(c) > 0 {
		model = strings.TrimSpace(c[0].ModelName)
	}
	cpu.Percent(0, true)
	s := sample{Cores: []float64{}, Procs: []procGroup{}}
	var lastIn, lastOut, lastR, lastW uint64
	last := time.Now()
	procsAt := time.Time{}
	for i := 0; ; i++ {
		// Ohne Fenster wird nichts gemessen.
		if i > 3 && clients.Load() == 0 {
			time.Sleep(500 * time.Millisecond)
			continue
		}
		dt := time.Since(last).Seconds()
		last = time.Now()
		s.Model = model
		if c, err := cpu.Percent(0, true); err == nil && len(c) > 0 {
			s.Cores, s.CPU = c, 0
			for _, v := range c {
				s.CPU += v / float64(len(c))
			}
		} else if c, err := cpu.Percent(0, false); err == nil && len(c) > 0 { // Werte pro Kern fehlen
			s.CPU = c[0]
		}
		if m, err := mem.VirtualMemory(); err == nil {
			s.MemTotal, s.MemUsed = m.Total, m.Total-m.Available
		}
		rate := func(now uint64, prev *uint64) float64 {
			d := 0.0
			if i > 0 && now >= *prev && dt > 0 {
				d = float64(now-*prev) / dt
			}
			*prev = now
			return d
		}
		if n, err := net.IOCounters(true); err == nil {
			var in, out uint64
			for _, c := range n {
				if low := strings.ToLower(c.Name); low == "lo" || strings.Contains(low, "loopback") {
					continue
				}
				in += c.BytesRecv
				out += c.BytesSent
			}
			s.Down, s.Up = rate(in, &lastIn), rate(out, &lastOut)
		}
		if d, err := disk.IOCounters(); err == nil {
			var r, w uint64
			for _, c := range d {
				r += c.ReadBytes
				w += c.WriteBytes
			}
			s.Read, s.Write = rate(r, &lastR), rate(w, &lastW)
		}
		s.Uptime, _ = host.Uptime()
		if time.Since(procsAt) > 2*time.Second {
			s.Procs, s.NumProcs = sampleProcs(time.Since(procsAt).Seconds())
			procsAt = time.Now()
		}
		if b, err := json.Marshal(s); err == nil {
			latest.Store(&b)
		}
		time.Sleep(time.Second)
	}
}

func sampleProcs(dt float64) ([]procGroup, int) {
	pids, err := process.Pids()
	if err != nil {
		return []procGroup{}, 0
	}
	procMu.Lock()
	defer procMu.Unlock()
	alive := map[int32]*procSeen{}
	groups := map[string]*procGroup{}
	for _, pid := range pids {
		seen := procCache[pid]
		var used float64
		if seen != nil { // PID könnte neu vergeben sein
			if ok, err := seen.p.IsRunning(); err != nil || !ok {
				seen = nil
			}
		}
		fresh := seen == nil
		if fresh {
			p, err := process.NewProcess(pid)
			if err != nil {
				continue
			}
			name, err := p.Name()
			if err != nil || name == "" {
				continue
			}
			seen = &procSeen{p: p, name: name}
		}
		alive[pid] = seen
		if t, err := seen.p.Times(); err == nil {
			total := t.User + t.System
			if !fresh && dt > 0 {
				used = max(0, (total-seen.cpu)/dt*100/float64(runtime.NumCPU()))
			}
			seen.cpu = total
		}
		g := groups[seen.name]
		if g == nil {
			g = &procGroup{Name: seen.name, Lock: vital(seen.name)}
			groups[seen.name] = g
		}
		g.Count++
		g.CPU += used
		if m, err := seen.p.MemoryInfo(); err == nil && m != nil {
			g.Mem += m.RSS
		}
	}
	procCache = alive
	all := make([]procGroup, 0, len(groups))
	for _, g := range groups {
		all = append(all, *g)
	}
	// Die größten nach RAM und nach CPU, ohne Doppelte.
	pick := map[string]procGroup{}
	for _, by := range []func(a, b procGroup) bool{
		func(a, b procGroup) bool { return a.Mem > b.Mem }, func(a, b procGroup) bool { return a.CPU > b.CPU }} {
		sort.Slice(all, func(i, j int) bool { return by(all[i], all[j]) })
		for _, g := range all[:min(len(all), 25)] {
			pick[g.Name] = g
		}
	}
	out := make([]procGroup, 0, len(pick))
	for _, g := range pick {
		out = append(out, g)
	}
	return out, len(pids)
}

// vital: Prozesse, deren Ende Windows oder die Sitzung abschießt.
func vital(name string) bool {
	switch strings.TrimSuffix(strings.ToLower(name), ".exe") {
	case "system", "system idle process", "registry", "secure system", "memory compression", "memcompression", "smss", "csrss", "wininit",
		"winlogon", "services", "lsass", "lsaiso", "svchost", "dwm", "explorer", "fontdrvhost", "sihost", "msmpeng",
		"spoolsv", "audiodg", "ctfmon", "taskhostw", "runtimebroker", "conhost", "dllhost", "wudfhost", "vmmem", "roentgen",
		"systemd", "init", "kthreadd", "xorg", "dbus-daemon":
		return true
	}
	return false
}

func killGroup(name string) (any, error) {
	if vital(name) {
		return nil, errors.New(name + " gehört zum System und wird nicht beendet.")
	}
	procMu.Lock()
	defer procMu.Unlock()
	killed, failed := 0, 0
	for pid, s := range procCache {
		if s.name != name || int(pid) == os.Getpid() {
			continue
		}
		if ok, err := s.p.IsRunning(); err != nil || !ok {
			continue
		}
		if s.p.Kill() == nil {
			killed++
		} else {
			failed++
		}
	}
	if killed == 0 && failed > 0 {
		return nil, errors.New("Keine Berechtigung, " + name + " zu beenden.")
	}
	return map[string]int{"killed": killed}, nil
}
