// ---------- Grundlagen ----------
const m = location.hash.match(/k=([0-9a-f]+)/)
if (m) { sessionStorage.k = m[1]; history.replaceState(null, '', '/') }
const KEY = sessionStorage.k || ''
const $ = s => document.querySelector(s)
const main = $('#main')
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches

/** h('div.cls', {onclick}, ...kinder): Text landet immer als Text, nie als HTML. */
function h(tag, props, ...kids) {
  if (props instanceof Node || typeof props !== 'object' || props === null || Array.isArray(props)) { kids.unshift(props); props = {} }
  const [name, ...cls] = tag.split('.')
  const el = document.createElement(name)
  if (cls.length) el.className = cls.join(' ')
  for (const [k, v] of Object.entries(props)) {
    if (k === 'style') el.style.cssText = v
    else if (k in el && k !== 'list') el[k] = v
    else if (v !== undefined && v !== false) el.setAttribute(k, v)
  }
  el.append(...kids.flat(9).filter(x => x !== null && x !== undefined && x !== false))
  return el
}

async function api(path, data) {
  const r = await fetch('/api/' + path, { method: data ? 'POST' : 'GET', headers: { 'X-Roentgen': KEY }, body: data && JSON.stringify(data) })
  const j = await r.json().catch(() => ({ error: 'Unerwartete Antwort vom Programm.' }))
  if (!r.ok) throw new Error(j.error || 'Das hat nicht geklappt.')
  return j
}

const nf = (n, d = 0) => n.toLocaleString('de-DE', { minimumFractionDigits: d, maximumFractionDigits: d })
function size(b) {
  const neg = b < 0; b = Math.abs(b)
  let i = 0
  while (b >= 1000 && i < 4) { b /= 1024; i++ }
  return (neg ? '−' : '') + nf(b, i && b < 100 ? 1 : 0) + ' ' + ['B', 'KB', 'MB', 'GB', 'TB'][i]
}
const date = t => t ? new Date(t * 1000).toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' }) : ''
const plural = (n, one, many) => `${nf(n)} ${n === 1 ? one : many}`
const CATS = { video: 'Videos', image: 'Bilder', audio: 'Musik', doc: 'Dokumente', app: 'Programme', archive: 'Archive', code: 'Code', other: 'Sonstiges' }
const css = getComputedStyle(document.documentElement)
const COLOR = Object.fromEntries(Object.keys(CATS).map(c => [c, css.getPropertyValue('--' + c).trim()]))
const dot = c => h('span.dot', { style: `background:${COLOR[c]}` })

let toastT
function toast(msg) { const t = $('#toast'); t.textContent = msg; t.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), 5000) }
const attempt = fn => async (...a) => { try { return await fn(...a) } catch (e) { toast(e.message) } }

function confirmBox(title, text, yes) {
  const d = $('#dlg')
  return new Promise(res => {
    const no = h('button', { onclick: () => d.close('') }, 'Abbrechen')
    d.replaceChildren(h('h2', title), h('p', text), h('div.row', no, h('button.go', { onclick: () => d.close('ja') }, yes)))
    d.returnValue = ''
    d.onclose = () => res(d.returnValue === 'ja')
    d.showModal(); no.focus()
  })
}

function tip(ev, ...lines) {
  const t = $('#tip')
  if (!lines.length) { t.hidden = true; return }
  t.replaceChildren(...lines.map((l, i) => h('div' + (i ? '.mid' : ''), l)))
  t.hidden = false
  const r = t.getBoundingClientRect()
  t.style.left = Math.min(ev.clientX + 14, innerWidth - r.width - 8) + 'px'
  t.style.top = (ev.clientY + r.height + 24 > innerHeight ? ev.clientY - r.height - 10 : ev.clientY + 16) + 'px'
}

const reveal = attempt(path => api('reveal', { path }))

function reportTrash(r) {
  const n = r.done.length, f = r.failed.length
  toast((n ? `${plural(n, 'Element', 'Elemente')} im Papierkorb, ${size(r.freed)}.` : 'Nichts verschoben.') +
    (f ? ` ${nf(f)} ging nicht: ${r.failed[0].why}.` : ''))
}

// ---------- Auswahl für den Papierkorb ----------
const basket = { items: new Map(), onDone: null }
function drawBasket() {
  const b = $('#basket'), n = basket.items.size
  b.hidden = !n
  if (!n) return
  const sum = [...basket.items.values()].reduce((a, x) => a + x, 0)
  b.replaceChildren(h('b.num', `${plural(n, 'Element', 'Elemente')} ausgewählt, ${size(sum)}`),
    h('button.quiet', { onclick: () => { clearBasket(); basket.onClear?.() } }, 'Auswahl aufheben'),
    h('button.go', { onclick: ev => basket.run(ev) }, 'In den Papierkorb'))
}
function clearBasket() { basket.items.clear(); drawBasket() }
async function trashSelected(endpoint, after) {
  const paths = [...basket.items.keys()]
  $('#basket .go').disabled = true
  try {
    const r = await api(endpoint, { paths })
    clearBasket(); reportTrash(r); after(r)
  } catch (e) { toast(e.message); drawBasket() }
}

function fileTable(rows, reload) {
  basket.run = () => trashSelected('trash', reload)
  basket.onClear = reload
  return h('table', h('thead', h('tr', h('th', { 'aria-label': 'Auswahl' }), h('th', 'Name'), h('th.r', 'Größe'), h('th.r', 'Geändert'), h('th', { 'aria-label': 'Aktionen' }))),
    h('tbody', rows.map(f => h('tr',
      h('td', h('input', { type: 'checkbox', disabled: f.lock, checked: basket.items.has(f.path), title: f.lock ? 'Gehört zum System, bleibt hier' : '', 'aria-label': f.name + ' auswählen',
        onchange: e => { e.target.checked ? basket.items.set(f.path, f.size) : basket.items.delete(f.path); drawBasket() } })),
      h('td.name', h('div', { title: f.path }, dot(f.cat), ' ', f.name, f.dir ? h('span.low', '  Ordner') : null), h('div', h('small', f.path))),
      h('td.r', size(f.size)), h('td.r.mid', date(f.mtime)),
      h('td', h('button', { onclick: () => reveal(f.path) }, 'Zeigen'))))))
}

// ---------- Zustand ----------
const S = { info: null, live: null, hist: [], junk: null, auto: null, scan: null, procSort: 'mem' }
let view = null // { name, live(), leave() }

const VIEWS = {
  befund: ['Befund', viewBefund], live: ['Live', viewLive], speicher: ['Speicher', viewStorage], suche: ['Suche', viewSearch],
  doppelt: ['Doppelte', viewDupes], muell: ['Datenmüll', viewJunk], sortieren: ['Sortieren', viewSort], autostart: ['Autostart', viewAuto],
}
function go(name, arg) {
  view?.leave?.()
  clearBasket(); basket.onClear = null; tip()
  view = { name }
  main.replaceChildren(); main.scrollTop = 0
  drawNav()
  VIEWS[name][1](arg)
}
function drawNav() {
  const hint = {
    befund: '', live: S.live ? nf(S.live.cpu) + ' %' : '', muell: S.junk ? size(S.junk.reduce((a, j) => a + j.size, 0)) : '',
    autostart: S.auto ? String(S.auto.filter(a => a.on).length) : '', speicher: S.scan?.running ? 'scannt' : '',
  }
  const box = $('#links')
  if (!box.children.length) box.append(...Object.entries(VIEWS).map(([k, [label]]) => h('button', { onclick: () => go(k), 'data-k': k }, label, h('i.num'))))
  for (const b of box.children) {
    b.toggleAttribute('aria-current', b.dataset.k === view?.name)
    const t = hint[b.dataset.k] || ''
    if (b.lastChild.textContent !== t) b.lastChild.textContent = t
  }
}
const head = (title, text, ...right) => h('div.head', h('div', h('h1', title), text && h('p', text)), right.length ? h('div.row', right) : null)

// ---------- Befund ----------
const TOWER = `<svg viewBox="0 0 640 700" role="group" aria-label="Röntgenbild deines PCs">
<defs>
<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter>
<linearGradient id="bone" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9eef7" stop-opacity=".5"/><stop offset=".5" stop-color="#a7cede" stop-opacity=".22"/><stop offset="1" stop-color="#d9eef7" stop-opacity=".42"/></linearGradient>
<linearGradient id="thin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe0ee" stop-opacity=".17"/><stop offset="1" stop-color="#bfe0ee" stop-opacity=".07"/></linearGradient>
</defs>
<g style="mix-blend-mode:screen" stroke="#cbe5f0" stroke-opacity=".5" fill="none">
<rect x="166" y="48" width="308" height="590" rx="16" fill="url(#thin)" stroke-width="2"/>
<rect x="175" y="57" width="290" height="572" rx="10" stroke-opacity=".2"/>
<path d="M192 638v14h46v-14M402 638v14h46v-14" fill="url(#bone)"/>
<rect x="190" y="82" width="222" height="352" rx="4" fill="#9ccbdd" fill-opacity=".09" stroke-opacity=".3"/>
<g id="traces" stroke-opacity=".17"></g>
<g fill="#d9eef7" fill-opacity=".5" stroke="none"><circle cx="199" cy="91" r="3.5"/><circle cx="403" cy="91" r="3.5"/><circle cx="199" cy="425" r="3.5"/><circle cx="403" cy="425" r="3.5"/><circle cx="199" cy="262" r="3.5"/><circle cx="403" cy="262" r="3.5"/></g>
<g fill="url(#bone)" stroke-opacity=".3"><rect x="196" y="104" width="20" height="66"/><rect x="196" y="178" width="20" height="30"/><rect x="196" y="214" width="20" height="42"/></g>
<g><rect x="198" y="292" width="232" height="66" rx="5" fill="url(#bone)"/><path d="M206 358v10h112v-10" fill="url(#bone)"/>
<g id="gfan1" transform="translate(256 325)"></g><g id="gfan2" transform="translate(326 325)"></g><g id="gfan3" transform="translate(394 325)"></g></g>
<g><rect x="190" y="522" width="166" height="96" rx="6" fill="url(#bone)"/><g id="psu" transform="translate(248 570)"></g>
<path d="M312 534v72M320 534v72M328 534v72M336 534v72M344 534v72" stroke-opacity=".3"/><path d="M356 552c40 0 26-92 50-118M356 566c60 0 44-90 66-140M356 580c74 0 70-200 72-260" stroke-width="3" stroke-opacity=".26"/></g>
</g>
<g class="part" tabindex="0" role="button" data-go="live" id="p-cpu"><g style="mix-blend-mode:screen"><circle id="cpuglow" cx="284" cy="184" r="62" fill="#e8f7ff" filter="url(#soft)" opacity=".1"/><rect x="236" y="136" width="96" height="96" rx="8" fill="url(#bone)" stroke="#cbe5f0" stroke-opacity=".6"/><g id="cpufan" transform="translate(284 184)" stroke="#cbe5f0" stroke-opacity=".6" fill="none"></g></g><path class="leader" d="M236 160H150L128 138H24"/><text class="lbl" x="24" y="104">Prozessor</text><text class="val" x="24" y="129" id="v-cpu"></text></g>
<g class="part" tabindex="0" role="button" data-go="live" id="p-ram"><g id="ram" style="mix-blend-mode:screen"></g><path class="leader" d="M400 170H494L516 148H616"/><text class="lbl" x="616" y="114" text-anchor="end">Arbeitsspeicher</text><text class="val" x="616" y="139" text-anchor="end" id="v-ram"></text></g>
<g class="part" tabindex="0" role="button" data-go="speicher" id="p-disk"><rect x="364" y="440" width="100" height="170" fill="transparent"/><g id="disk" style="mix-blend-mode:screen"></g><path class="leader" d="M456 520H498L520 498H616"/><text class="lbl" x="616" y="464" text-anchor="end" id="l-disk"></text><text class="val" x="616" y="489" text-anchor="end" id="v-disk"></text></g>
<g class="part" tabindex="0" role="button" data-go="live" id="p-net"><path class="leader" d="M196 235H150L128 257H24"/><text class="lbl" x="24" y="278">Netzwerk</text><text class="val" x="24" y="302" id="v-net"></text></g>
<g class="part" tabindex="0" role="button" data-go="live" id="p-up"><path class="leader" d="M190 570H150L128 548H24"/><text class="lbl" x="24" y="514">Läuft seit</text><text class="val" x="24" y="539" id="v-up"></text></g>
</svg>`
const SVG = 'http://www.w3.org/2000/svg'
const s = (tag, a) => { const e = document.createElementNS(SVG, tag); for (const k in a) e.setAttribute(k, a[k]); return e }

function fan(el, r, blades) {
  el.append(s('circle', { r, 'stroke-opacity': .5 }), s('circle', { r: r * .24, fill: '#d9eef7', 'fill-opacity': .4 }))
  const g = s('g', {})
  for (let i = 0; i < blades; i++) g.append(s('path', { d: `M${r * .22} 0C${r * .4} ${-r * .36} ${r * .74} ${-r * .4} ${r * .92} ${-r * .12}C${r * .7} ${-r * .02} ${r * .46} ${r * .1} ${r * .22} 0Z`, transform: `rotate(${i * 360 / blades})`, fill: '#d9eef7', 'fill-opacity': .24, 'stroke-opacity': .36 }))
  el.append(g)
  return g
}

function uptime(sec) {
  const d = Math.floor(sec / 86400), hrs = Math.floor(sec / 3600)
  return d ? plural(d, 'Tag', 'Tagen') : hrs ? plural(hrs, 'Stunde', 'Stunden') : plural(Math.max(1, Math.floor(sec / 60)), 'Minute', 'Minuten')
}

function viewBefund() {
  const film = h('div.filmbox'), list = h('div')
  film.innerHTML = TOWER // feste Zeichnung ohne fremde Daten
  const title = h('div')
  main.append(title, h('div.befund', film, list))
  const q = id => film.querySelector('#' + id)

  const fans = [[q('cpufan'), 38, 9, 1], [q('gfan1'), 25, 9, .5], [q('gfan2'), 25, 9, -.5], [q('gfan3'), 25, 9, .5], [q('psu'), 38, 7, .3]].map(([e, r, b, f]) => [fan(e, r, b), f])
  let seed = 7
  const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647
  for (let i = 0; i < 46; i++) {
    const x = 200 + rnd() * 190, y = 110 + rnd() * 300, a = 12 + rnd() * 44, b = (rnd() - .5) * 50
    q('traces').append(s('path', { d: `M${x} ${y}h${Math.min(a, 400 - x)}l8 ${b > 0 ? 8 : -8}v${b}` }))
  }
  const sticks = [0, 1, 2, 3].map(i => {
    const x = 350 + i * 14, g = s('g', {}), fill = s('rect', { x, width: 9, fill: '#eaf8ff', 'fill-opacity': .72, rx: 1 })
    g.append(s('rect', { x, y: 110, width: 9, height: 140, rx: 2, fill: 'url(#bone)', stroke: '#cbe5f0', 'stroke-opacity': .5 }), fill)
    q('ram').append(g); return fill
  })
  // Laufwerke als Platten im Käfig, Füllstand = Belegung.
  const drives = S.info.drives.slice(0, 4)
  drives.forEach((d, i) => {
    const y = 505 - (drives.length - 1) * 19 + i * 38
    const g = s('g', {})
    g.append(s('rect', { x: 372, y, width: 84, height: 30, rx: 4, fill: 'url(#bone)', stroke: '#cbe5f0', 'stroke-opacity': .5 }),
      s('rect', { x: 376, y: y + 4, width: 76 * d.used / 100, height: 22, rx: 2, fill: d.used > 90 ? '#f4d03c' : '#eaf8ff', 'fill-opacity': .62 }))
    q('disk').append(g)
  })
  const worst = [...S.info.drives].sort((a, b) => b.used - a.used)[0]
  if (worst) { q('l-disk').textContent = `Laufwerk ${worst.path.replace('\\', '')}`; q('v-disk').textContent = `${nf(worst.used)} % voll` }
  for (const p of film.querySelectorAll('.part')) {
    p.setAttribute('aria-label', p.querySelector('.lbl').textContent)
    p.onclick = () => go(p.dataset.go)
    p.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(p.dataset.go) } }
  }

  let angle = 0, speed = .6, raf, lastT = 0
  const spin = t => {
    const dt = Math.min(50, t - lastT); lastT = t
    speed += ((.05 + (S.live?.cpu || 0) / 100 * .7) - speed) * .02
    angle += speed * dt
    for (const [g, f] of fans) g.setAttribute('transform', `rotate(${(angle * f).toFixed(1)})`)
    raf = requestAnimationFrame(spin)
  }
  if (!calm) raf = requestAnimationFrame(spin)

  let shown = ''
  const findings = () => {
    const F = [], L = S.live
    const add = (warn, title, text, btn, fn) => F.push({ warn, title, text, btn, fn })
    for (const d of S.info.drives) {
      if (d.used > 85) add(true, `${d.path} ist zu ${nf(d.used)} % voll`, `Noch ${size(d.free)} frei. Ab etwa 90 % werden Updates und Programme zickig.`, 'Durchleuchten', () => go('speicher', d.path))
    }
    if (S.junk) {
      const sum = S.junk.filter(j => j.default).reduce((a, j) => a + j.size, 0)
      if (sum > 200 * 2 ** 20) add(sum > 2 ** 30, `${size(sum)} Datenmüll`, 'Caches und Reste, die Programme selbst neu anlegen.', 'Ansehen', () => go('muell'))
    }
    if (L) {
      const top = [...L.procs].filter(p => !p.lock).sort((a, b) => b.mem - a.mem)[0], pct = L.memUsed / L.memTotal * 100
      if (pct > 80) add(true, `Arbeitsspeicher zu ${nf(pct)} % belegt`, top ? `Am meisten braucht ${top.name} mit ${size(top.mem)}.` : '', 'Prozesse', () => go('live'))
      else if (top && top.mem > L.memTotal * .2) add(false, `${top.name} belegt ${size(top.mem)} RAM`, `Verteilt auf ${plural(top.count, 'Prozess', 'Prozesse')}.`, 'Prozesse', () => go('live'))
      if (L.uptime > 10 * 86400) add(true, `Seit ${uptime(L.uptime)} kein Neustart`, '„Herunterfahren“ zählt bei Windows oft nicht. Klick auf „Neu starten“ räumt wirklich auf.')
    }
    if (S.auto) {
      const n = S.auto.filter(a => a.on).length
      if (n > 5) add(n > 8, `${n} Programme starten automatisch mit`, 'Jedes davon bremst das Hochfahren.', 'Ausmisten', () => go('autostart'))
    }
    if (!S.scan?.done && S.info.drives.length) add(false, 'Speicher noch nicht durchleuchtet', 'Ein Scan zeigt, welche Ordner und Dateien den Platz fressen.', 'Scannen', () => go('speicher'))
    else if (S.scan?.growth?.length) {
      const g = S.scan.growth[0]
      if (g.delta > 0) add(false, `${size(g.delta)} dazugekommen`, `In ${g.path}, seit dem Scan vom ${date(S.scan.since)}.`, 'Ansehen', () => go('speicher', { open: g.path }))
    }
    F.sort((a, b) => b.warn - a.warn)
    const sig = JSON.stringify(F.map(f => [f.title, f.text]))
    if (sig === shown) return
    shown = sig
    const w = F.filter(f => f.warn).length
    title.replaceChildren(head(w ? (w === 1 ? 'Eine Auffälligkeit' : `${w} Auffälligkeiten`) : 'Alles im grünen Bereich', `${S.info.host}, ${S.live?.model || 'Live-Aufnahme'}`))
    list.replaceChildren(...F.map(f => h('div.finding', h('span.pin' + (f.warn ? '.warn' : '')), h('b', f.title), f.text && h('p', f.text), f.btn && h('button', { onclick: f.fn }, f.btn))))
    if (!F.length) list.append(h('div.finding', h('span.pin.ok'), h('b', 'Nichts gefunden, was dich bremst')))
  }
  view.refresh = findings
  view.live = () => {
    const L = S.live
    q('v-cpu').textContent = nf(L.cpu) + ' %'
    q('cpuglow').setAttribute('opacity', .06 + L.cpu / 100 * .9)
    const r = L.memUsed / L.memTotal
    q('v-ram').textContent = nf(r * 100) + ' %'
    for (const f of sticks) { f.setAttribute('y', 250 - 140 * r); f.setAttribute('height', 140 * r) }
    q('v-net').textContent = '↓ ' + size(L.down) + '/s'
    q('v-up').textContent = uptime(L.uptime)
    findings()
  }
  view.leave = () => cancelAnimationFrame(raf)
  findings()
  if (S.live) view.live()
}

// ---------- Live ----------
const SPAN = 90
function lineChart(cv, series, max, fmt, hoverX) {
  const w = cv.clientWidth, H = cv.clientHeight, dpr = devicePixelRatio
  if (cv.width !== Math.round(w * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(H * dpr) }
  const c = cv.getContext('2d')
  c.setTransform(dpr, 0, 0, dpr, 0, 0); c.clearRect(0, 0, w, H)
  const X = i => w - 5 - (series[0].data.length - 1 - i) * (w - 10) / (SPAN - 1), Y = v => H - 3 - v / max * (H - 20)
  c.strokeStyle = '#233844'; c.lineWidth = 1; c.fillStyle = '#8097a3'; c.font = '12px Archivo'
  for (const f of [0, 1]) { c.beginPath(); c.moveTo(0, Y(max * f)); c.lineTo(w, Y(max * f)); c.stroke() }
  c.fillText(fmt(max), 0, 11)
  for (const { data, color } of series) {
    c.beginPath(); data.forEach((v, i) => i ? c.lineTo(X(i), Y(v)) : c.moveTo(X(i), Y(v)))
    c.strokeStyle = color; c.lineWidth = 2; c.lineJoin = 'round'; c.stroke()
    if (series.length === 1) { c.lineTo(X(data.length - 1), Y(0)); c.lineTo(X(0), Y(0)); c.globalAlpha = .13; c.fillStyle = color; c.fill(); c.globalAlpha = 1 }
  }
  if (hoverX === null || hoverX === undefined) return null
  const n = series[0].data.length, i = Math.max(0, Math.min(n - 1, Math.round(n - 1 - (w - 5 - hoverX) / ((w - 10) / (SPAN - 1)))))
  c.strokeStyle = '#8097a3'; c.lineWidth = 1; c.beginPath(); c.moveTo(X(i), 14); c.lineTo(X(i), H); c.stroke()
  for (const { data, color } of series) { c.beginPath(); c.arc(X(i), Y(data[i]), 4, 0, 7); c.fillStyle = color; c.fill(); c.strokeStyle = '#13212a'; c.lineWidth = 2; c.stroke() }
  return i
}
const nice = v => { let n = 100 * 1024; while (n < v) n *= 2; return n }

function viewLive() {
  const defs = [
    ['Prozessor', [['cpu', 'Last', '--video']], () => 100, v => nf(v) + ' %'],
    ['Arbeitsspeicher', [['memUsed', 'Belegt', '--video']], L => L.memTotal, size],
    ['Netzwerk', [['down', 'Laden', '--video'], ['up', 'Senden', '--image']], null, v => size(v) + '/s'],
    ['Datenträger', [['read', 'Lesen', '--video'], ['write', 'Schreiben', '--image']], null, v => size(v) + '/s'],
  ]
  const charts = defs.map(([title, ser, max, fmt]) => {
    const big = h('span.big'), cv = h('canvas', { role: 'img', 'aria-label': title + ' im Verlauf' })
    let ev = null
    const draw = () => {
      if (!S.hist.length) return
      const series = ser.map(([k, , col]) => ({ data: S.hist.map(x => x[k]), color: css.getPropertyValue(col).trim() }))
      const top = max ? max(S.live) : nice(Math.max(...series.flatMap(x => x.data)))
      const i = lineChart(cv, series, top, fmt, ev && ev.offsetX)
      if (ev) tip(ev, `vor ${S.hist.length - 1 - i} s`, ...ser.map(([, n], j) => `${n}: ${fmt(series[j].data[i])}`))
      big.replaceChildren(...ser.flatMap(([k, n, col], j) => ser.length > 1 ? [h('span', { style: `font-size:16px;margin-left:${j ? 16 : 0}px` }, h('i.key', { style: `background:var(${col})` }), h('span.mid', { style: 'font-weight:450' }, n + ' '), fmt(S.live[k]))] : [fmt(S.live[k])]))
    }
    cv.onmousemove = e => { ev = e; draw() }
    cv.onmouseleave = () => { ev = null; tip(); draw() }
    return { el: h('div.chart', h('header', h('h2', title), big), cv), draw }
  })
  const cores = h('div.cores'), tbody = h('tbody'), info = h('span.mid')
  const th = (k, label) => h('th.r', { 'data-k': k }, h('button', { onclick: () => { S.procSort = k; procs(true) } }, label))
  const cpuTh = th('cpu', 'CPU'), memTh = th('mem', 'RAM')
  main.append(head('Live', 'Was dein PC gerade tut. Programme mit mehreren Prozessen sind zusammengefasst.'),
    h('div.charts', charts.map(c => c.el)), h('div.chart', { hidden: !S.live?.cores.length }, h('header', h('h2', 'Kerne'), info), h('div', { style: 'height:8px' }), cores),
    h('table', h('thead', h('tr', h('th', 'Programm'), h('th.r', 'Prozesse'), cpuTh, memTh, h('th', { 'aria-label': 'Aktion' }))), tbody))
  let last = ''
  const procs = force => {
    if (tbody.matches(':hover') && !force) return // unter der Maus nichts verschieben
    const list = [...S.live.procs].sort((a, b) => b[S.procSort] - a[S.procSort]).slice(0, 25)
    const sig = JSON.stringify(list) + S.procSort
    if (sig === last) return
    last = sig
    for (const t of [cpuTh, memTh]) t.dataset.k === S.procSort ? t.setAttribute('aria-sort', 'descending') : t.removeAttribute('aria-sort')
    tbody.replaceChildren(...list.map(p => h('tr', h('td.name', h('div', p.name)), h('td.r.mid', nf(p.count)), h('td.r', nf(p.cpu, 1) + ' %'), h('td.r', size(p.mem)),
      h('td', h('button', { disabled: p.lock, title: p.lock ? 'Gehört zum System' : '', onclick: attempt(async () => {
        if (!await confirmBox(`${p.name} beenden?`, `${plural(p.count, 'Prozess wird', 'Prozesse werden')} sofort beendet. Was dort nicht gespeichert ist, geht verloren.`, 'Beenden')) return
        await api('kill', { name: p.name }); toast(p.name + ' beendet.')
      }) }, 'Beenden')))))
  }
  view.live = () => {
    charts.forEach(c => c.draw())
    if (cores.children.length !== S.live.cores.length) cores.replaceChildren(...S.live.cores.map(() => h('i')))
    S.live.cores.forEach((v, i) => { cores.children[i].style.setProperty('--v', v + '%'); cores.children[i].title = `Kern ${i + 1}: ${nf(v)} %` })
    info.textContent = `${plural(S.live.cores.length, 'Thread', 'Threads')}, ${plural(S.live.numProcs, 'Prozess', 'Prozesse')}`
    procs()
  }
  if (S.live) view.live()
}

// ---------- Speicher ----------
function squarify(items, x, y, w, H, out) {
  let total = items.reduce((a, i) => a + i.s, 0)
  let i = 0
  while (i < items.length && w > .5 && H > .5 && total > 0) {
    const short = Math.min(w, H), scale = w * H / total
    let row = [], sum = 0, best = Infinity
    while (i < items.length) {
      const a = items[i].s * scale, ns = sum + a
      const hi = Math.max(row.length ? row[0].s * scale : a, a), lo = Math.min(row.length ? row[row.length - 1].s * scale : a, a)
      const worst = Math.max(short * short * hi / (ns * ns), ns * ns / (short * short * lo))
      if (worst > best) break
      best = worst; sum = ns; row.push(items[i++])
    }
    const thick = sum / short
    let p = w >= H ? y : x
    for (const it of row) {
      const len = it.s * scale / thick
      out.push(w >= H ? [it, x, p, thick, len] : [it, p, y, len, thick])
      p += len
    }
    total -= row.reduce((a, r) => a + r.s, 0)
    if (w >= H) { x += thick; w -= thick } else { y += thick; H -= thick }
  }
}
const joinPath = (a, b) => /[\\/]$/.test(a) ? a + b : a + S.info.sep + b
const shade = (hex, f) => '#' + [1, 3, 5].map(i => Math.round(Math.max(0, Math.min(255, f > 0 ? parseInt(hex.substr(i, 2), 16) + (255 - parseInt(hex.substr(i, 2), 16)) * f : parseInt(hex.substr(i, 2), 16) * (1 + f)))).toString(16).padStart(2, '0')).join('')
const GRAD = Object.fromEntries(Object.entries(COLOR).map(([k, v]) => [k, [shade(v, .1), shade(v, -.42)]]))

function treemap(box, onOpen, onHover) {
  const cv = h('canvas'), ov = h('canvas')
  box.append(cv, ov)
  let cells = [], tree, base, W, H
  const fit = c => { const d = devicePixelRatio; c.width = W * d; c.height = H * d; const g = c.getContext('2d'); g.setTransform(d, 0, 0, d, 0, 0); return g }
  function draw() {
    W = box.clientWidth; H = box.clientHeight
    if (!tree || !W) return
    const g = fit(cv); fit(ov); cells = []
    g.fillStyle = '#0b1319'; g.fillRect(0, 0, W, H); g.textBaseline = 'middle'
    const clip = (t, w) => { if (g.measureText(t).width <= w) return t; let n = Math.floor(t.length * w / g.measureText(t).width); while (n > 0 && g.measureText(t.slice(0, n) + '…').width > w) n--; return n > 2 ? t.slice(0, n) + '…' : '' }
    const put = (node, path, top, x, y, w, hh, depth) => {
      const out = []; squarify(node.k, x, y, w, hh, out)
      for (const [k, kx, ky, kw, kh] of out) {
        const kp = k.r ? path : joinPath(path, k.n), t = top || (k.r ? null : k)
        const cell = { k, path: kp, top: t, x: kx, y: ky, w: kw, h: kh }
        if (kw < 1.5 || kh < 1.5) continue
        cells.push(cell)
        const gap = depth === 0 ? 1.5 : .75, ix = kx + gap, iy = ky + gap, iw = kw - 2 * gap, ih = kh - 2 * gap
        if (iw <= 0 || ih <= 0) continue
        if (k.k && iw > 26 && ih > 26) {
          const bar = iw > 54 && ih > 44 ? 20 : 0
          g.fillStyle = ['#1e323e', '#192b35', '#15252e', '#122029', '#101c24'][depth] || '#101c24'
          g.fillRect(ix, iy, iw, ih)
          if (bar) {
            g.font = `${depth ? 500 : 640} 12.5px Archivo`; g.fillStyle = depth ? '#a3b7c1' : '#e6eff3'
            const sz = size(k.s), sw = g.measureText(sz).width, showS = iw > sw + 90
            g.fillText(clip(k.n, iw - 12 - (showS ? sw + 10 : 0)), ix + 6, iy + 11)
            if (showS) { g.fillStyle = '#8097a3'; g.fillText(sz, ix + iw - sw - 6, iy + 11) }
          }
          put(k, kp, t, ix + 2, iy + bar + (bar ? 0 : 2), iw - 4, ih - bar - (bar ? 2 : 4), depth + 1)
          continue
        }
        const [a, b] = GRAD[k.c]
        const lg = g.createLinearGradient(ix, iy, ix, iy + ih); lg.addColorStop(0, a); lg.addColorStop(1, b)
        g.fillStyle = lg; g.fillRect(ix, iy, iw, ih)
        if (iw > 58 && ih > 22) {
          g.font = '540 12.5px Archivo'
          g.save(); g.beginPath(); g.rect(ix, iy, iw, ih); g.clip()
          g.shadowColor = '#000b'; g.shadowBlur = 3; g.fillStyle = '#fff'
          g.fillText(clip(k.r ? 'Kleinkram' : k.n, iw - 12), ix + 6, iy + 12)
          if (ih > 40) { g.globalAlpha = .85; g.font = '12px Archivo'; g.fillText(size(k.s), ix + 6, iy + 28) }
          g.restore()
        }
      }
    }
    put(tree, base, null, 0, 0, W, H, 0)
  }
  const at = e => { let f = null; for (const c of cells) if (e.offsetX >= c.x && e.offsetX < c.x + c.w && e.offsetY >= c.y && e.offsetY < c.y + c.h) f = c; return f }
  function mark(c) {
    const g = ov.getContext('2d'); g.clearRect(0, 0, W, H)
    if (!c) return
    const t = cells.find(x => x.k === c.top)
    if (t && t !== c) { g.strokeStyle = '#e6eff3aa'; g.lineWidth = 1.5; g.strokeRect(t.x + 1.5, t.y + 1.5, t.w - 3, t.h - 3) }
    g.strokeStyle = '#f4d03c'; g.lineWidth = 2.5; g.strokeRect(c.x + 1.5, c.y + 1.5, c.w - 3, c.h - 3)
  }
  ov.onmousemove = e => {
    const c = at(e); mark(c); onHover(c?.top)
    ov.style.cursor = c?.top ? 'pointer' : 'default'
    if (!c) return tip()
    c.k.r ? tip(e, `${plural(c.k.r, 'kleines Element', 'kleine Elemente')}, ${size(c.k.s)}`, c.path) : tip(e, `${c.k.n}, ${size(c.k.s)}`, c.path, c.k.d ? plural(c.k.f, 'Datei', 'Dateien') : CATS[c.k.c])
  }
  ov.onmouseleave = () => { mark(); tip(); onHover() }
  ov.onclick = e => { const c = at(e); if (c?.top) { tip(); onOpen(c.top) } }
  const ro = new ResizeObserver(draw); ro.observe(box)
  return {
    stop: () => ro.disconnect(),
    hover: k => mark(cells.find(c => c.k === k)),
    show(t, path, fromName) { // fromName: aus dieser Kachel heraus hineinzoomen
      const c = fromName && cells.find(x => x.top === x.k && x.k.n === fromName)
      let old
      if (c && !calm) { old = h('canvas'); old.width = cv.width; old.height = cv.height; old.getContext('2d').drawImage(cv, 0, 0) }
      tree = t; base = path; draw()
      if (old) {
        old.style.cssText = 'pointer-events:none;transform-origin:0 0'
        box.append(old)
        const sx = W / c.w, sy = H / c.h
        old.animate([{ transform: 'none', opacity: 1 }, { transform: `scale(${sx},${sy}) translate(${-c.x}px,${-c.y}px)`, opacity: 0 }], { duration: 300, easing: 'cubic-bezier(.3,0,.2,1)' }).onfinish = () => old.remove()
      }
    },
  }
}

const storage = { path: '', tab: 'map', cat: '', older: '' }

async function startScan(path) {
  await api('scan', { path })
  S.scan = { running: true, files: 0, bytes: 0, current: '' }
  storage.path = ''
  pollScan()
}
let polling = false
async function pollScan() {
  if (polling) return
  polling = true
  try {
    do {
      S.scan = await api('scan'); view.scan?.(); drawNav()
      if (S.scan.running) await new Promise(r => setTimeout(r, 200))
    } while (S.scan.running)
  } catch { /* Programm beendet; das meldet der Live-Stream */ }
  polling = false
}

function viewStorage(arg) {
  if (arg?.open) { storage.path = arg.open; storage.tab = 'map' }
  let map
  const top = h('div'), bodyEl = h('div', { style: 'display:contents' })
  main.append(top, bodyEl)
  const begin = attempt(async p => { await startScan(p); was = true; draw() })

  function chooser() {
    const inp = h('input.grow', { type: 'text', placeholder: S.info.os === 'windows' ? 'z. B. D:\\Spiele' : '/home', 'aria-label': 'Ordnerpfad' })
    return h('div.scanbox', h('h1', 'Was soll durchleuchtet werden?'),
      h('div.drives', S.info.drives.map(d => h('button', { onclick: () => begin(d.path) }, h('b', d.label ? `${d.label} (${d.path.replace('\\', '')})` : d.path),
        h('span.bar' + (d.used > 85 ? '.full' : ''), { style: `--w:${d.used}%` }), h('span.mid.num', `${size(d.free)} frei von ${size(d.total)}`)))),
      h('div.row', S.info.folders.map(f => h('button', { onclick: () => begin(f.path) }, f.name))),
      h('form.row', { style: 'width:min(560px,66vw)', onsubmit: e => { e.preventDefault(); if (inp.value.trim()) begin(inp.value) } }, inp, h('button', { type: 'submit' }, 'Ordner scannen')),
      S.scan?.done && h('button.quiet', { onclick: () => { chooseNew = false; draw() } }, 'Zurück zum letzten Scan'))
  }
  let chooseNew = false, counters

  function draw() {
    map?.stop(); map = null; counters = null; clearBasket(); basket.onClear = null
    top.replaceChildren(); bodyEl.replaceChildren()
    if (S.scan?.running) {
      chooseNew = false
      counters = [h('div.count'), h('div.mid.num'), h('div.path')]
      bodyEl.append(h('div.scanbox', counters[0], counters[1], h('div.beam'), counters[2], h('button', { onclick: () => api('scan/cancel', {}) }, 'Abbrechen')))
      tick(); return
    }
    if (!S.scan?.done || chooseNew) { bodyEl.append(chooser()); return }
    const seg = (k, l) => h('button', { 'aria-pressed': String(storage.tab === k), onclick: () => { storage.tab = k; draw() } }, l)
    top.append(head('Speicher', `${size(S.scan.bytes)} in ${plural(S.scan.files, 'Datei', 'Dateien')}, gescannt in ${nf(S.scan.took, 1)} s.` +
      (S.scan.cloud ? ` ${size(S.scan.cloud)} liegen nur in der Cloud und belegen hier nichts.` : '') +
      (S.scan.denied ? ` ${plural(S.scan.denied, 'Ordner war', 'Ordner waren')} gesperrt.` : ''),
      h('div.seg', seg('map', 'Karte'), seg('files', 'Größte Dateien')), h('button', { onclick: () => { chooseNew = true; draw() } }, 'Neuer Scan')))
    storage.tab === 'map' ? drawMap() : drawFiles()
  }
  function tick() {
    if (!counters) return
    counters[0].textContent = size(S.scan.bytes)
    counters[1].textContent = `${plural(S.scan.files, 'Datei', 'Dateien')} erfasst`
    counters[2].textContent = S.scan.current
  }

  function drawMap() {
    const crumbs = h('div.crumbs'), box = h('div', { id: 'map' }), legend = h('div.legend'), kids = h('div.kids'), acts = h('div.row')
    const g = S.scan.growth || []
    bodyEl.append(h('div.storage', h('div.mapwrap', crumbs, box, legend), h('div.side', acts, kids,
      g.length ? h('div.growth', h('h2', `Seit ${date(S.scan.since)}`), g.slice(0, 5).map(r => h('button', { title: r.path, onclick: () => r.size ? open(r.path) : toast('Den Ordner gibt es nicht mehr.') }, h('span', '\u200e' + r.path), h('span.num' + (r.delta > 0 ? '' : '.mid'), (r.delta > 0 ? '+' : '') + size(r.delta))))) : null)))
    const enter = k => k.d ? open(joinPath(storage.path, k.n), k.n) : fileMenu(k)
    const btns = new Map()
    map = treemap(box, enter, k => { for (const [n, b] of btns) b.classList.toggle('on', n === k) })

    async function fileMenu(k) {
      const p = joinPath(storage.path, k.n)
      const d = $('#dlg')
      const lock = (await api('files?limit=500&under=' + encodeURIComponent(storage.path) + '&q=' + encodeURIComponent(k.n))).rows.find(r => r.path === p)?.lock
      d.onclose = null
      d.replaceChildren(h('h2', k.n), h('p', `${size(k.s)}, ${CATS[k.c]}. ${p}`), h('div.row', h('button.quiet', { onclick: () => d.close() }, 'Schließen'),
        h('button', { onclick: () => { d.close(); reveal(p) } }, 'Im Explorer zeigen'),
        h('button.go', { disabled: lock, title: lock ? 'Gehört zum System' : '', onclick: attempt(async () => { d.close(); reportTrash(await api('trash', { paths: [p] })); open(storage.path) }) }, 'In den Papierkorb')))
      d.showModal()
    }
    const open = attempt(async (path, from) => {
      const t = await api('tree?path=' + encodeURIComponent(path || ''))
      if (!map) return
      storage.path = t.path
      const rel = t.path === t.root ? [] : t.path.slice(t.root.length).split(/[\\/]/).filter(Boolean)
      let acc = t.root
      crumbs.replaceChildren(h('button', { onclick: () => open(t.root) }, t.root), ...rel.flatMap(p => { acc = joinPath(acc, p); const to = acc; return [h('span.low', '›'), h('button', { onclick: () => open(to) }, p)] }))
      legend.replaceChildren(...Object.entries(CATS).filter(([c]) => t.cats[c] > 0).sort((a, b) => t.cats[b[0]] - t.cats[a[0]]).map(([c, l]) => h('span', dot(c), l, h('span.num', { style: 'color:var(--ink)' }, size(t.cats[c])))))
      acts.replaceChildren(h('button', { onclick: () => reveal(t.path) }, 'Im Explorer zeigen'), t.path === t.root ? '' : h('button', { onclick: attempt(async () => {
        const n = t.path.split(/[\\/]/).pop()
        if (!await confirmBox(`„${n}“ in den Papierkorb?`, `${plural(t.tree.f, 'Datei', 'Dateien')}, ${size(t.tree.s)}. Bis du den Papierkorb leerst, kannst du alles wiederherstellen.`, 'In den Papierkorb')) return
        const r = await api('trash', { paths: [t.path] }); reportTrash(r)
        open(r.done.length ? acc.slice(0, acc.length - n.length).replace(/(.)[\\/]$/, (x, y) => y === ':' ? x : y) : t.path)
      }) }, 'Ordner löschen'))
      btns.clear()
      const list = (t.tree.k || []).slice(0, 120)
      kids.replaceChildren(...list.map(k => {
        const b = h('button', { onclick: () => k.r ? null : enter(k), onmouseenter: () => map.hover(k), onmouseleave: () => map.hover() }, dot(k.c), h('span', { title: k.n || '' }, k.r ? plural(k.r, 'kleines Element', 'kleine Elemente') : k.n), h('span.num.mid', size(k.s)), h('em', { style: `--w:${k.s / list[0].s * 100}%` }))
        btns.set(k, b); return b
      }))
      if (!list.length) kids.append(h('p.empty', 'Hier liegt nichts, was Platz belegt.'))
      map.show({ ...t.tree, k: t.tree.k || [] }, t.path, from)
    })
    document.fonts.ready.then(() => open(storage.path))
  }

  function drawFiles() {
    const sel = (k, opts, label) => h('select', { 'aria-label': label, onchange: e => { storage[k] = e.target.value; load() } }, opts.map(([v, l]) => h('option', { value: v, selected: storage[k] === v }, l)))
    const out = h('div'), info = h('span.mid.num')
    bodyEl.append(h('div.row', sel('cat', [['', 'Alle Arten'], ...Object.entries(CATS)], 'Art'),
      sel('older', [['', 'Egal wie alt'], ['180', 'Älter als 6 Monate'], ['365', 'Älter als 1 Jahr'], ['1095', 'Älter als 3 Jahre']], 'Alter'), info), out)
    const load = attempt(async () => {
      const r = await api(`files?limit=200&cat=${storage.cat}&older=${storage.older}`)
      info.textContent = `${plural(r.hits, 'Treffer', 'Treffer')}, zusammen ${size(r.bytes)}`
      out.replaceChildren(r.rows.length ? fileTable(r.rows, load) : h('p.empty', 'Dazu passt keine Datei.'))
    })
    load()
  }
  let was = S.scan?.running
  view.scan = () => { if (S.scan.running !== was) { was = S.scan.running; draw() } else tick() }
  view.leave = () => map?.stop()
  if (typeof arg === 'string' && !S.scan?.running) begin(arg)
  else draw()
}

// ---------- Suche ----------
let lastQuery = ''
function viewSearch() {
  const inp = h('input.search', { type: 'search', placeholder: 'Dateiname oder Teile davon, z. B. rechnung 2024 pdf', value: lastQuery, 'aria-label': 'Suchen', disabled: !S.scan?.done })
  const out = h('div'), info = h('span.mid.num')
  let cat = '', sort = 'size'
  const sel = (label, opts, fn) => h('select', { 'aria-label': label, onchange: e => { fn(e.target.value); load() } }, opts.map(([v, l]) => h('option', { value: v }, l)))
  main.append(head('Suche', S.scan?.done ? `Findet Dateien und Ordner in ${S.scan.path}, sofort beim Tippen.` : ''), inp)
  if (!S.scan?.done) {
    out.append(h('div.empty', h('p', S.scan?.running ? 'Der Scan läuft noch. Danach kannst du hier suchen.' : 'Die Suche nutzt den letzten Scan. Es gibt noch keinen.'), h('button.go', { onclick: () => go('speicher') }, S.scan?.running ? 'Scan ansehen' : 'Jetzt scannen')))
    main.append(out)
    view.scan = () => { if (S.scan.done && !S.scan.running) go('suche') }
    return
  }
  main.append(h('div.row', sel('Art', [['', 'Alle Arten'], ...Object.entries(CATS)], v => cat = v), sel('Sortierung', [['size', 'Größte zuerst'], ['new', 'Neueste zuerst']], v => sort = v), info), out)
  let seq = 0
  const load = attempt(async () => {
    lastQuery = inp.value
    const my = ++seq
    if (!lastQuery.trim()) { out.replaceChildren(); info.textContent = ''; return }
    const r = await api(`files?dirs=1&limit=200&cat=${cat}&sort=${sort}&q=${encodeURIComponent(lastQuery)}`)
    if (my !== seq) return // eine neuere Eingabe ist schon unterwegs
    info.textContent = plural(r.hits, 'Treffer', 'Treffer') + (r.hits > 200 ? ', die ersten 200' : '')
    out.replaceChildren(r.rows.length ? fileTable(r.rows, load) : h('p.empty', `Nichts gefunden für „${lastQuery}“.`))
  })
  let t
  inp.oninput = () => { clearTimeout(t); t = setTimeout(load, 90) }
  inp.focus(); load()
}

// ---------- Doppelte ----------
function viewDupes() {
  const bodyEl = h('div.stack')
  const places = [{ name: 'Alles von mir', path: S.info.home }, ...S.info.folders, ...S.info.drives.map(d => ({ name: d.path, path: d.path }))]
  const where = h('select', { 'aria-label': 'Wo suchen' }, places.map(p => h('option', { value: p.path }, p.name)))
  const min = h('select', { 'aria-label': 'Mindestgröße' }, [[1048576, 'ab 1 MB'], [104857600, 'ab 100 MB'], [10240, 'ab 10 KB']].map(([v, l]) => h('option', { value: v }, l)))
  const btn = h('button.go', { onclick: attempt(async () => { await api('dupes', { path: where.value, minSize: +min.value }); poll() }) }, 'Suchen')
  main.append(head('Doppelte', 'Vergleicht den Inhalt, nicht den Namen. Programmordner bleiben außen vor, und von jeder Datei bleibt immer mindestens eine Kopie.', where, min, btn), bodyEl)
  let alive = true
  view.leave = () => { alive = false }
  async function poll() {
    btn.disabled = true
    try {
      for (;;) {
        const d = await api('dupes')
        if (!alive) return
        if (!d.running) { draw(d); break }
        bodyEl.replaceChildren(h('div.scanbox', h('div.count', plural(d.seen, 'Datei', 'Dateien')), h('div.beam'), h('div.mid.num', d.todo ? `${size(d.read)} von ${size(d.todo)} verglichen` : 'Suche gleich große Dateien'), h('button', { onclick: () => api('dupes/cancel', {}) }, 'Abbrechen')))
        await new Promise(r => setTimeout(r, 300))
      }
    } catch (e) { toast(e.message) }
    btn.disabled = false
  }
  function draw(d) {
    clearBasket()
    if (!d.done) return bodyEl.replaceChildren(h('p.empty', 'Wähl oben, wo gesucht werden soll.'))
    if (!d.groups.length) return bodyEl.replaceChildren(h('p.empty', 'Keine doppelten Dateien gefunden.'))
    basket.run = () => trashSelected('dupes/trash', async () => draw(await api('dupes')))
    basket.onClear = () => draw(d)
    const groups = d.groups.map(g => {
      const boxes = []
      const sync = () => { // die letzte übrige Kopie ist nicht abwählbar
        const free = boxes.filter(b => !b.checked)
        boxes.forEach((b, i) => { b.disabled = free.length === 1 && !b.checked; b.parentNode.classList.toggle('gone', b.checked); b.checked ? basket.items.set(g.files[i].path, g.size) : basket.items.delete(g.files[i].path) })
      }
      const el = h('div.group', h('header', dot(g.cat), h('b', g.files[0].path.split(/[\\/]/).pop()), h('span.num.mid', `${nf(g.files.length)} × ${size(g.size)}`)),
        g.files.map(f => {
          const b = h('input', { type: 'checkbox', onchange: () => { sync(); drawBasket() } }); boxes.push(b)
          return h('label', b, h('span', { title: f.path }, f.path), h('span.num.low', date(f.mtime)), h('button', { onclick: e => { e.preventDefault(); reveal(f.path) } }, 'Zeigen'))
        }))
      const newest = g.files.reduce((best, f, i) => f.mtime > g.files[best].mtime ? i : best, 0) // bei Gleichstand das wahrscheinliche Original
    return { el, keep: i => { boxes.forEach((b, j) => b.checked = j !== (i < 0 ? newest : 0)); sync() } }
    })
    const all = i => { groups.forEach(g => g.keep(i)); drawBasket() }
    bodyEl.replaceChildren(h('div.row', h('h2.grow', `${size(d.waste)} durch ${plural(d.total, 'Datei', 'Dateien')} mit Kopien` + (d.total > d.groups.length ? `, die größten ${d.groups.length} unten` : '')),
      h('button', { onclick: () => all(0) }, 'Überall älteste behalten'), h('button', { onclick: () => all(-1) }, 'Überall neueste behalten')), ...groups.map(g => g.el))
  }
  poll()
}

// ---------- Datenmüll ----------
async function loadJunk() { S.junk = await api('junk'); drawNav(); view.refresh?.() }
function viewJunk() {
  const bodyEl = h('div')
  const btn = h('button.go', { disabled: true }, 'Aufräumen')
  main.append(head('Datenmüll', 'Dateien, die Programme selbst neu anlegen. Sie werden direkt gelöscht, damit der Platz sofort frei ist.', btn), bodyEl)
  const on = new Set()
  const sync = () => { const n = S.junk.filter(j => on.has(j.id)).reduce((a, j) => a + j.size, 0); btn.disabled = !on.size; btn.textContent = on.size ? `${size(n)} löschen` : 'Aufräumen' }
  const draw = () => {
    if (!S.junk) return bodyEl.replaceChildren(h('p.empty', 'Messe …'))
    on.clear(); S.junk.filter(j => j.default).forEach(j => on.add(j.id)); sync()
    bodyEl.replaceChildren(...S.junk.map(j => h('label.item', h('input', { type: 'checkbox', checked: j.default, onchange: e => { e.target.checked ? on.add(j.id) : on.delete(j.id); sync() } }), h('b', j.name), h('p', `${j.desc} ${plural(j.files, 'Datei', 'Dateien')}.`), h('span.r', size(j.size)))))
    if (!S.junk.length) bodyEl.append(h('p.empty', 'Hier ist alles sauber.'))
  }
  btn.onclick = attempt(async () => {
    const names = S.junk.filter(j => on.has(j.id)).map(j => j.name).join(', ')
    if (!await confirmBox('Endgültig löschen?', `${names}. Das landet nicht im Papierkorb.`, btn.textContent)) return
    btn.disabled = true; btn.textContent = 'Räume auf …'
    try {
      const r = await api('junk/clean', { ids: [...on] })
      toast(`${size(r.freed)} frei gemacht.` + (r.locked ? ` ${plural(r.locked, 'Datei war', 'Dateien waren')} in Benutzung und ${r.locked === 1 ? 'bleibt' : 'bleiben'} liegen.` : ''))
    } finally { await loadJunk(); S.info = await api('info'); if (view.name === 'muell') draw() }
  })
  draw()
  loadJunk().then(() => view.name === 'muell' && draw()).catch(e => toast(e.message))
}

// ---------- Sortieren ----------
function viewSort() {
  const out = h('div.stack')
  const where = h('select', { 'aria-label': 'Ordner', onchange: () => load() }, S.info.folders.filter(f => f.name !== 'OneDrive').map(f => h('option', { value: f.path }, f.name)))
  const btn = h('button.go', { disabled: true }, 'Sortieren'), undo = h('button', { hidden: true }, 'Rückgängig')
  main.append(head('Sortieren', 'Räumt lose Dateien in Unterordner nach Art. Überschreibt nie etwas und lässt sich komplett zurücknehmen.', where, undo, btn), out)
  const skip = new Set()
  let total = 0
  const label = () => { const n = total - skip.size; btn.disabled = !n; btn.textContent = n ? `${plural(n, 'Datei', 'Dateien')} sortieren` : 'Sortieren' }
  const load = async () => {
    skip.clear(); total = 0; label()
    try {
      if (!where.value) throw new Error('Kein passender Ordner gefunden.')
      const r = await api('sort?path=' + encodeURIComponent(where.value))
      undo.hidden = !r.undo; total = r.rows.length; label()
      const by = Object.groupBy(r.rows, x => x.folder)
      out.replaceChildren(total ? h('div.folders', Object.entries(by).map(([f, rows]) => h('div.group', h('header', dot(rows[0].cat), h('b', f), h('span.mid.num', nf(rows.length))),
        rows.slice(0, 60).map(x => h('label', h('input', { type: 'checkbox', checked: true, onchange: e => { e.target.checked ? skip.delete(x.name) : skip.add(x.name); label() } }), h('span', { title: x.name }, x.name), h('span.num.low', size(x.size)))),
        rows.length > 60 && h('p.low', `und ${nf(rows.length - 60)} weitere`)))) : h('p.empty', 'Hier liegt nichts Loses herum.'))
    } catch (e) { out.replaceChildren(h('p.empty', e.message)) }
  }
  btn.onclick = attempt(async () => {
    btn.disabled = true
    try { const r = await api('sort', { path: where.value, skip: [...skip] }); toast(`${plural(r.moved, 'Datei', 'Dateien')} einsortiert.` + (r.failed ? ` ${nf(r.failed)} ging nicht.` : '')) } finally { load() }
  })
  undo.onclick = attempt(async () => { undo.disabled = true; try { const r = await api('sort/undo', {}); toast(`${plural(r.moved, 'Datei', 'Dateien')} zurückgelegt.`) } finally { undo.disabled = false; load() } })
  load()
}

// ---------- Autostart ----------
async function loadAuto() { S.auto = (await api('autostart')).sort((a, b) => b.on - a.on || a.name.localeCompare(b.name, 'de')); drawNav(); view.refresh?.() }
function viewAuto() {
  const out = h('div')
  main.append(head('Autostart', 'Startet bei jeder Anmeldung mit. Das ist derselbe Schalter wie im Task-Manager, also jederzeit umkehrbar.'), out)
  const draw = () => {
    out.replaceChildren(...S.auto.map(a => h('label.item', h('input.sw', { type: 'checkbox', role: 'switch', checked: a.on, disabled: a.locked, onchange: async e => {
      try { await api('autostart', { id: a.id, on: e.target.checked }); a.on = e.target.checked; drawNav() } catch (x) { e.target.checked = a.on; toast(x.message) }
    } }), h('b', a.name), h('p', { title: a.cmd }, a.locked ? 'Gilt für alle Benutzer. Zum Ändern Röntgen als Administrator starten.' : a.cmd))))
    if (!S.auto.length) out.append(h('p.empty', 'Kein Programm startet automatisch mit.'))
  }
  loadAuto().then(() => view.name === 'autostart' && draw()).catch(e => toast(e.message))
}

// ---------- Start ----------
const es = new EventSource('/api/live?k=' + KEY)
let lost
es.onmessage = e => {
  clearTimeout(lost); lost = null; $('#gone').hidden = true
  S.live = JSON.parse(e.data)
  S.hist.push(S.live); if (S.hist.length > SPAN) S.hist.shift()
  if (!view) return
  view.live?.(); drawNav()
}
es.onerror = () => { lost ||= setTimeout(() => { $('#gone').hidden = false }, 4000) }
addEventListener('keydown', e => { if ((e.ctrlKey || e.metaKey) && e.key === 'f') { e.preventDefault(); go('suche') } })

try {
  S.info = await api('info')
  S.scan = await api('scan')
  $('#navfoot').textContent = 'Alles bleibt auf diesem PC.'
  go('befund')
  if (S.scan.running) pollScan()
  loadJunk().catch(() => {}); loadAuto().catch(() => {})
} catch { $('#gone').hidden = false }
