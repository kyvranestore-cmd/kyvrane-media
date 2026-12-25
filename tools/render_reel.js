// Render an HTML page with CSS animations to a 1080x1920 MP4 (30 fps, silent AAC track).
// Usage: node tools/render_reel.js <page.html> <seconds> <out.mp4> [audio.wav] [query e.g. bpm=136]
// Without audio a silent track is added. Instagram Reels should always get a beat (tools/make_beat.py).
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'); const path = require('path'); const os = require('os');
(async () => {
  const [html, secs, out, audio, query] = process.argv.slice(2);
  const fps = 30, n = Math.round(parseFloat(secs) * fps);
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'reel-'));
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(html) + (query ? '?' + query : ''));
  await page.evaluate(() => document.fonts.ready);
  for (let i = 0; i < n; i++) {
    const t = i * 1000 / fps;
    await page.evaluate(t => { document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; });
      if (window.onFrame) window.onFrame(t); }, t);
    await page.screenshot({ path: path.join(dir, String(i).padStart(5, '0') + '.png') });
  }
  await browser.close();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(fps), '-i', path.join(dir, '%05d.png'),
    ...(audio ? ['-i', audio] : ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo']), '-shortest',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]);
  fs.rmSync(dir, { recursive: true });
  console.log('ok', out, n, 'frames');
})();
