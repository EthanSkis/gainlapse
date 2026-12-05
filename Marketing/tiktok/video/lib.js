// Shared helpers for frame-exact, deterministic video pages.
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const prog = (t, a, b) => clamp((t - a) / (b - a));
const lerp = (a, b, p) => a + (b - a) * p;
const eo3 = p => 1 - Math.pow(1 - p, 3);
const eo5 = p => 1 - Math.pow(1 - p, 5);
const ei3 = p => p * p * p;
const eio3 = p => (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
const eob = p => { const c1 = 1.4, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };
// damped spring 0 -> 1
const spring = (p, k = 9, z = 0.42) => (p <= 0 ? 0 : 1 - Math.exp(-z * k * p) * Math.cos(k * p * Math.sqrt(1 - z * z)));
const $ = s => document.querySelector(s);

// deterministic pseudo random
function rnd(i) { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

// Build word spans. *word* = accent colour.
function words(el, text) {
  el.innerHTML = '';
  el._w = [];
  let acc = false;
  const toks = text.split(' ');
  toks.forEach((w, i) => {
    if (w === '/') { el.appendChild(document.createElement('br')); return; }
    const s = document.createElement('span');
    s.className = 'w';
    let on = acc;
    if (w.startsWith('*')) { on = true; acc = true; w = w.slice(1); }
    if (w.endsWith('*') || w.endsWith('*.') || w.endsWith('*,')) { acc = false; w = w.replace('*', ''); }
    s.textContent = w;
    if (on) s.classList.add('acc');
    el.appendChild(s);
    el._w.push(s);
    if (i < toks.length - 1 && toks[i + 1] !== '/') el.appendChild(document.createTextNode(' '));
  });
}
// Animate words in (staggered rise + unblur) and out.
function reveal(el, t, tin, tout, opt = {}) {
  const st = opt.stagger ?? 0.055, d = opt.dur ?? 0.5, rise = opt.rise ?? 46;
  const visible = t >= tin - 0.01 && (tout == null || t < tout + 0.35);
  el.style.visibility = visible ? 'visible' : 'hidden';
  if (!visible) return;
  const q = tout == null ? 0 : ei3(prog(t, tout, tout + 0.28));
  el._w.forEach((s, i) => {
    const p = eo3(prog(t, tin + i * st, tin + i * st + d));
    const o = p * (1 - q);
    const y = (1 - p) * rise - q * 34;
    const b = (1 - p) * 12 + q * 10;
    s.style.opacity = o.toFixed(3);
    s.style.transform = `translateY(${y.toFixed(1)}px)`;
    s.style.filter = b > 0.05 ? `blur(${b.toFixed(1)}px)` : 'none';
  });
}
// Fade + rise a whole element.
function fadeEl(el, t, tin, tout, opt = {}) {
  const d = opt.dur ?? 0.45, rise = opt.rise ?? 40;
  const p = eo3(prog(t, tin, tin + d));
  const q = tout == null ? 0 : ei3(prog(t, tout, tout + (opt.outDur ?? 0.3)));
  const o = p * (1 - q);
  el.style.visibility = o > 0.001 ? 'visible' : 'hidden';
  el.style.opacity = o.toFixed(3);
  const extra = opt.transform ? ' ' + opt.transform : '';
  el.style.transform = `translateY(${((1 - p) * rise - q * (opt.outRise ?? 30)).toFixed(1)}px)${extra}`;
  const b = (1 - p) * (opt.blur ?? 10) + q * 8;
  el.style.filter = b > 0.05 ? `blur(${b.toFixed(1)}px)` : 'none';
  return o;
}

// Film grain: pre-baked noise tiles, swapped every frame.
function makeGrain(canvas, n = 8) {
  const w = 540, h = 960;
  canvas.width = w; canvas.height = h;
  const ctx = canvas.getContext('2d');
  const tiles = [];
  for (let k = 0; k < n; k++) {
    const img = ctx.createImageData(w, h);
    let seed = 1234 + k * 99991;
    for (let i = 0; i < img.data.length; i += 4) {
      seed = (seed * 1664525 + 1013904223) >>> 0;
      const v = seed >>> 24;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = v;
      img.data[i + 3] = 255;
    }
    tiles.push(img);
  }
  return frame => ctx.putImageData(tiles[frame % n], 0, 0);
}

// Catmull-Rom -> cubic bezier path through points
function smoothPath(pts, tension = 0.5) {
  if (pts.length < 2) return '';
  let d = `M${pts[0][0].toFixed(1)},${pts[0][1].toFixed(1)}`;
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
    const c1 = [p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3];
    const c2 = [p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3];
    d += ` C${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`;
  }
  return d;
}
