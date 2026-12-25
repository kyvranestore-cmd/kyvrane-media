#!/usr/bin/env python3
"""Cut night-city footage to a beat, lay a transparent HTML text overlay on top, add the beat.

Usage: python3 tools/compose_reel.py <overlay.html> <out.mp4> <seed> <style> <clip1.mp4> [clip2.mp4 ...]
  - Beat is generated with tools/make_beat.py (seed/style); every cut lands on a bar (4 beats).
  - Each clip in footage/ is 4 s, 1080x1920; we take a slice from it per cut (clips may repeat).
  - The overlay page gets ?bpm=<bpm>&cut=<seconds per cut> and is rendered with a transparent background;
    use CSS animations (paused + seeked per frame) and/or window.onFrame(t_ms).
"""
import sys, subprocess, tempfile, os, re, json
html, out, seed, style, *clips = sys.argv[1:]
html = os.path.abspath(html); out = os.path.abspath(out); clips = [os.path.abspath(c) for c in clips]
here = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp(prefix='compose-')
n_cuts = max(len(clips), 6)
# 1) beat
beat_wav = os.path.join(tmp, 'beat.wav')
probe = subprocess.run(['python3', os.path.join(here, 'make_beat.py'), '1', beat_wav, seed, style], capture_output=True, text=True).stdout
bpm = int(re.search(r'(\d+) bpm', probe).group(1))
cut = 4 * 60 / bpm
total = round(cut * n_cuts, 3)
subprocess.run(['python3', os.path.join(here, 'make_beat.py'), str(total), beat_wav, seed, style], check=True)
# 2) background: concat slices, slight push-in per cut, grade + grain
parts = []
for i in range(n_cuts):
    c = clips[i % len(clips)]
    p = os.path.join(tmp, f'p{i}.mp4')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(0.2 if i % 2 == 0 else 1.6), '-t', str(cut), '-i', c,
        '-vf', f"scale=1188:2112,zoompan=z='1+0.0009*on':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,"
               "eq=contrast=1.1:brightness=-0.03:saturation=0.95,noise=alls=10:allf=t,vignette=PI/5",
        '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', p], check=True)
    parts.append(p)
lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
bg = os.path.join(tmp, 'bg.mp4')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', bg], check=True)
# 3) overlay frames (transparent PNGs)
fr = os.path.join(tmp, 'ov'); os.makedirs(fr)
js = r"""
const { chromium } = require('playwright'); const path = require('path');
(async () => { const [html, q, n, dir] = process.argv.slice(2);
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(html) + '?' + q); await p.evaluate(() => document.fonts.ready);
  for (let i = 0; i < +n; i++) { const t = i * 1000 / 30;
    await p.evaluate(t => { document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }); if (window.onFrame) window.onFrame(t); }, t);
    await p.screenshot({ path: path.join(dir, String(i).padStart(5, '0') + '.png'), omitBackground: true }); }
  await b.close(); })();"""
jsf = os.path.join(tmp, 'ov.js'); open(jsf, 'w').write(js)
subprocess.run(['node', jsf, html, f'bpm={bpm}&cut={cut:.4f}', str(int(total * 30)), fr], check=True, cwd=here)
# 4) final mux
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', bg, '-framerate', '30', '-i', os.path.join(fr, '%05d.png'), '-i', beat_wav,
    '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a', '-shortest',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-profile:v', 'high', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
print(json.dumps({'out': out, 'bpm': bpm, 'cut': round(cut, 3), 'seconds': total}))
