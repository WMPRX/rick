// Procedural paper/card textures. Everything is seeded so every render worker draws identical pixels.
import * as THREE from '../vendor/three.module.js';

export function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export const hash = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

export function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }

export function toTex(c, repeat) {
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  return t;
}

export function noise(ctx, w, h, seed, amt = 16) {
  const r = rng(seed);
  const img = ctx.getImageData(0, 0, w, h); const d = img.data;
  for (let i = 0; i < d.length; i += 4) {
    const n = (r() - 0.5) * amt;
    d[i] += n; d[i + 1] += n; d[i + 2] += n;
  }
  ctx.putImageData(img, 0, 0);
  ctx.save();
  ctx.lineWidth = 0.7;
  for (let i = 0; i < (w * h) / 700; i++) {
    ctx.globalAlpha = 0.05 + r() * 0.05;
    ctx.strokeStyle = r() < 0.5 ? '#fff' : '#000';
    const x = r() * w, y = r() * h, a = r() * 6.28, l = 2 + r() * 9;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); ctx.stroke();
  }
  ctx.restore();
}

// Folded-card edges: darker, slightly worn borders.
export function edges(ctx, w, h, k = 0.45, frac = 0.07) {
  const g = Math.max(4, Math.min(w, h) * frac);
  const sides = [
    [0, 0, g, 0, 0, 0, g, h], [w, 0, w - g, 0, w - g, 0, g, h],
    [0, 0, 0, g, 0, 0, w, g], [0, h, 0, h - g, 0, h - g, w, g],
  ];
  for (const [x0, y0, x1, y1, rx, ry, rw, rh] of sides) {
    const gr = ctx.createLinearGradient(x0, y0, x1, y1);
    gr.addColorStop(0, `rgba(20,12,8,${k})`); gr.addColorStop(1, 'rgba(20,12,8,0)');
    ctx.fillStyle = gr; ctx.fillRect(rx, ry, rw, rh);
  }
}

export function creases(ctx, w, h, seed, n = 3) {
  const r = rng(seed + 9);
  for (let i = 0; i < n; i++) {
    const x0 = r() * w, y0 = r() * h, x1 = r() * w, y1 = r() * h;
    ctx.strokeStyle = 'rgba(255,255,255,0.10)'; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    ctx.strokeStyle = 'rgba(0,0,0,0.12)'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(x0 + 2, y0 + 1); ctx.lineTo(x1 + 2, y1 + 1); ctx.stroke();
  }
}

// Build a card texture: fill + pattern + creases + grain + folded edges.
export function card(w, h, fill, seed, draw, opts = {}) {
  const c = canvas(w, h); const ctx = c.getContext('2d');
  ctx.fillStyle = fill; ctx.fillRect(0, 0, w, h);
  if (draw) draw(ctx, w, h, rng(seed));
  creases(ctx, w, h, seed, opts.creases ?? 2);
  noise(ctx, w, h, seed, opts.noise ?? 16);
  if (opts.edges !== false) edges(ctx, w, h, opts.edgeK ?? 0.45);
  return toTex(c, opts.repeat);
}

// ---------- patterns ----------
export function plaid(ctx, w, h, r, c1 = '#7d1d1b', c2 = '#2f5a38', s = 26) {
  ctx.globalAlpha = 0.55;
  for (let x = 0; x < w; x += s * 2) { ctx.fillStyle = c2; ctx.fillRect(x, 0, s * 0.8, h); }
  for (let y = 0; y < h; y += s * 2) { ctx.fillStyle = c2; ctx.fillRect(0, y, w, s * 0.8); }
  ctx.globalAlpha = 0.6; ctx.fillStyle = '#1b1310';
  for (let x = s * 1.2; x < w; x += s * 2) ctx.fillRect(x, 0, 3, h);
  for (let y = s * 1.2; y < h; y += s * 2) ctx.fillRect(0, y, w, 3);
  ctx.globalAlpha = 1;
}
export function knit(ctx, w, h, r) {
  ctx.strokeStyle = 'rgba(90,70,45,0.45)'; ctx.lineWidth = 2;
  for (let y = 0; y < h; y += 10) for (let x = 0; x < w; x += 12) {
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 6, y + 8); ctx.lineTo(x + 12, y); ctx.stroke();
  }
  ctx.strokeStyle = 'rgba(255,245,220,0.25)'; ctx.lineWidth = 1;
  for (let y = 4; y < h; y += 10) for (let x = 0; x < w; x += 12) {
    ctx.beginPath(); ctx.moveTo(x + 2, y); ctx.lineTo(x + 6, y + 4); ctx.stroke();
  }
}
export function mud(ctx, w, h, r, k = 1) {
  for (let i = 0; i < 90 * k; i++) {
    const y = h * Math.pow(r(), 0.5), x = r() * w, s = 3 + r() * 22 * (y / h);
    ctx.fillStyle = `rgba(${50 + r() * 30 | 0},${38 + r() * 20 | 0},${20 + r() * 10 | 0},${0.2 + r() * 0.4})`;
    ctx.beginPath(); ctx.ellipse(x, y, s, s * (0.4 + r() * 0.8), r() * 3, 0, 7); ctx.fill();
  }
  ctx.strokeStyle = 'rgba(30,22,14,0.35)';
  for (let i = 0; i < 40 * k; i++) {
    const x = r() * w; ctx.lineWidth = 1 + r() * 3;
    ctx.beginPath(); ctx.moveTo(x, h * r() * 0.5); ctx.lineTo(x + (r() - 0.5) * 8, h); ctx.stroke();
  }
}
export function stains(ctx, w, h, r, n = 25) {
  for (let i = 0; i < n; i++) {
    const x = r() * w, y = r() * h, s = 5 + r() * 40;
    const g = ctx.createRadialGradient(x, y, 0, x, y, s);
    g.addColorStop(0, 'rgba(60,55,45,0.35)'); g.addColorStop(1, 'rgba(60,55,45,0)');
    ctx.fillStyle = g; ctx.fillRect(x - s, y - s, s * 2, s * 2);
  }
}
export function hairStrands(ctx, w, h, r, col = '#1c140f', n = 140, y0 = 0, y1 = 1) {
  ctx.strokeStyle = col;
  for (let i = 0; i < n; i++) {
    ctx.globalAlpha = 0.5 + r() * 0.5; ctx.lineWidth = 1 + r() * 2.5;
    const x = r() * w;
    ctx.beginPath(); ctx.moveTo(x, h * y0);
    ctx.bezierCurveTo(x + (r() - 0.5) * 20, h * (y0 + (y1 - y0) * 0.4), x + (r() - 0.5) * 30, h * (y0 + (y1 - y0) * 0.7), x + (r() - 0.5) * 24, h * y1 * (0.85 + r() * 0.15));
    ctx.stroke();
  }
  ctx.globalAlpha = 1;
}

// ---------- signs ----------
export function mileSign() {
  return card(256, 384, '#1f5a3b', 77, (ctx, w, h) => {
    ctx.strokeStyle = '#e8eadf'; ctx.lineWidth = 9; ctx.strokeRect(14, 14, w - 28, h - 28);
    ctx.fillStyle = '#eef0e6'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.font = '800 62px Inter'; ctx.fillText('MILE', w / 2, 110);
    ctx.font = '900 170px Inter'; ctx.fillText('14', w / 2, 255);
  }, { edgeK: 0.3 });
}

export function lookSign() {
  return card(1024, 720, '#b38a5c', 31, (ctx, w, h, r) => {
    // corrugated cardboard streaks
    for (let y = 0; y < h; y += 6) { ctx.fillStyle = `rgba(90,60,30,${0.05 + r() * 0.06})`; ctx.fillRect(0, y, w, 2); }
    stains(ctx, w, h, r, 30);
    ctx.fillStyle = '#16110d'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const line = (txt, y, size) => {
      ctx.font = `900 ${size}px Inter`;
      const total = ctx.measureText(txt).width; let x = w / 2 - total / 2;
      for (const ch of txt) {
        const cw = ctx.measureText(ch).width;
        ctx.save(); ctx.translate(x + cw / 2, y + (r() - 0.5) * 10); ctx.rotate((r() - 0.5) * 0.12);
        ctx.fillText(ch, 0, 0); ctx.restore(); x += cw;
      }
    };
    line('LOOK IN', h * 0.33, 230); line('THE BACK', h * 0.71, 230);
    // tape
    ctx.fillStyle = 'rgba(235,225,200,0.85)';
    for (const [x, y, a] of [[40, 40, -0.6], [w - 40, 40, 0.6], [40, h - 40, 0.6], [w - 40, h - 40, -0.6]]) {
      ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillRect(-60, -18, 120, 36); ctx.restore();
    }
  }, { edgeK: 0.55, noise: 22 });
}

export function roadTex() {
  const c = canvas(256, 1024), ctx = c.getContext('2d'), r = rng(5);
  ctx.fillStyle = '#26282b'; ctx.fillRect(0, 0, 256, 1024);
  for (let i = 0; i < 40; i++) { // wet patches
    const x = r() * 256, y = r() * 1024, s = 20 + r() * 80;
    const g = ctx.createRadialGradient(x, y, 0, x, y, s);
    g.addColorStop(0, 'rgba(10,12,16,0.5)'); g.addColorStop(1, 'rgba(10,12,16,0)');
    ctx.fillStyle = g; ctx.fillRect(x - s, y - s, 2 * s, 2 * s);
  }
  noise(ctx, 256, 1024, 6, 26);
  ctx.fillStyle = '#d9d6c8';
  for (let y = 0; y < 1024; y += 256) ctx.fillRect(124, y, 8, 130); // centre dashes
  ctx.fillRect(10, 0, 6, 1024); ctx.fillRect(240, 0, 6, 1024);     // edge lines
  return toTex(c, [1, 25]);
}

export function seatTex() {
  return card(256, 256, '#2c1514', 41, (ctx, w, h) => {
    ctx.strokeStyle = 'rgba(0,0,0,0.45)'; ctx.lineWidth = 3;
    for (let x = 32; x < w; x += 48) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(255,180,160,0.12)'; ctx.lineWidth = 1;
    for (let x = 36; x < w; x += 48) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
  });
}

export function carTex() {
  return card(512, 256, '#6e1f1a', 52, (ctx, w, h, r) => {
    ctx.fillStyle = '#d9c9a6'; ctx.fillRect(0, h * 0.42, w, h * 0.12); // cream stripe
    stains(ctx, w, h, r, 18);
    ctx.fillStyle = 'rgba(120,60,20,0.35)';
    for (let i = 0; i < 25; i++) { ctx.beginPath(); ctx.arc(r() * w, h * (0.75 + r() * 0.25), 2 + r() * 6, 0, 7); ctx.fill(); }
  }, { edgeK: 0.5 });
}

// Rain drops on glass. Drawn every sub-sample from film time; wipers clear them.
export class GlassDrops {
  constructor(seed, n = 170, wipers = null) {
    this.c = canvas(512, 256); this.ctx = this.c.getContext('2d');
    this.tex = toTex(this.c); this.wipers = wipers;
    const r = rng(seed);
    this.d = Array.from({ length: n }, () => ({ u: r(), v: r(), s: 1.5 + r() * 4.5, P: 0.5 + r() * 2.2, h: r(), run: r() < 0.15 }));
  }
  lastPass(t, phi) {
    const { P, max } = this.wipers; const f = phi / max; // wiper visits angle phi at phase f/2 and 1-f/2
    const k = Math.floor(t / P);
    let best = -1e9;
    for (const kk of [k - 1, k]) for (const ph of [f / 2, 1 - f / 2]) { const tp = (kk + ph) * P; if (tp <= t && tp > best) best = tp; }
    return best;
  }
  draw(t) {
    const { ctx, c } = this; ctx.clearRect(0, 0, c.width, c.height);
    for (const d of this.d) {
      const kb = Math.floor(t / d.P - d.h); const born = (kb + d.h) * d.P;
      if (this.wipers) {
        let phi = null; let pass = -1e9;
        for (const p of this.wipers.pivots) {
          const dx = (d.u - p[0]) * 2, dy = d.v - p[1];
          if (Math.hypot(dx, dy) < this.wipers.len) { phi = Math.atan2(dy, dx); if (phi < 0) phi = 0; if (phi > this.wipers.max) continue; pass = Math.max(pass, this.lastPass(t, phi)); }
        }
        if (phi !== null && born < pass) continue;
      }
      const age = t - born; const x = d.u * c.width; let y = (1 - d.v) * c.height;
      if (d.run) y += Math.min(age * 25, 60);
      ctx.fillStyle = 'rgba(10,15,25,0.55)'; ctx.beginPath(); ctx.ellipse(x, y, d.s, d.s * 1.15, 0, 0, 7); ctx.fill();
      ctx.fillStyle = 'rgba(200,215,235,0.75)'; ctx.beginPath(); ctx.arc(x - d.s * 0.3, y - d.s * 0.35, d.s * 0.35, 0, 7); ctx.fill();
    }
    this.tex.needsUpdate = true;
  }
}
