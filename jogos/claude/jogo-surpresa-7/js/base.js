'use strict';
// Base: tela 960x540, entrada (teclado, toque, controle), leitura de sequências, texto e progresso.
const W = 960, H = 540, PI2 = Math.PI * 2;
const cv = document.getElementById('jogo'); const g = cv.getContext('2d', { alpha: false }); let RES = 1;
function ajustaRes(r) { RES = r; cv.width = Math.round(W * r); cv.height = Math.round(H * r); }
const lim = (v, a, b) => v < a ? a : v > b ? b : v, ri = Math.round, mist = (a, b, t) => a + (b - a) * t;
const rnd = (a = 1, b) => b === undefined ? Math.random() * a : a + Math.random() * (b - a), sorteia = l => l[Math.random() * l.length | 0];
const suave = t => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);
// ---------- progresso ----------
const CHAVE = 'surpresa-7';
const novoSave = () => ({ v: 1, hist: 0, fim: 0, abertos: ['rin', 'dandara'], viu: {}, vit: 0, op: { mus: 7, sfx: 8, dif: 1, cheat: 0, barra: 0, tremor: 1, flash: 1, setas: 1 } });
let S = novoSave();
try { const q = JSON.parse(localStorage.getItem(CHAVE)); if (q && q.v === 1) { S = { ...S, ...q, op: { ...S.op, ...q.op } }; } } catch (e) { /* começa do zero */ }
const salvar = () => { try { localStorage.setItem(CHAVE, JSON.stringify(S)); } catch (e) { /* sem espaço */ } };
// ---------- texto ----------
const TIT = 'Bangers', TXT = '"Barlow Condensed"';
function txt(s, x, y, { t = 24, c = '#fff', al = 'left', f = TXT, p = 700, o, ow = 5, inc = 0, a = 1, sombra } = {}) {
  g.save(); g.globalAlpha *= a; g.translate(x, y); if (inc) g.transform(1, 0, -inc, 1, 0, 0); g.font = `${f === TIT ? 400 : p} ${t}px ${f}, sans-serif`; g.textAlign = al; g.textBaseline = 'alphabetic'; g.lineJoin = 'round';
  if (sombra) { g.fillStyle = sombra; g.fillText(s, 3, 4); } if (o) { g.strokeStyle = o; g.lineWidth = ow; g.strokeText(s, 0, 0); } g.fillStyle = Array.isArray(c) ? grad(0, -t * .8, 0, t * .1, c) : c; g.fillText(s, 0, 0); g.restore();
}
const larg = (s, t, f = TXT, p = 700) => { g.font = `${f === TIT ? 400 : p} ${t}px ${f}, sans-serif`; return g.measureText(s).width; };
// texto com setas desenhadas por nós (no Android as setas do sistema viram emoji)
const ANG = { '→': 0, '↘': 1, '↓': 2, '↙': 3, '←': 4, '↖': 5, '↑': 6, '↗': 7 };
function setas(s, x, y, o = {}) {
  const t = o.t || 24, P = s.replace(/ (?=[→↘↓↙←↖↑↗])/g, '').split(/([→↘↓↙←↖↑↗])/).filter(Boolean), L = P.map(q => q in ANG ? t * 1.05 : larg(q, t, TXT, o.p || 700)), tot = L.reduce((a, b) => a + b, 0); if (o.al === 'right') x -= tot; if (o.al === 'center') x -= tot / 2;
  P.forEach((q, i) => { if (q in ANG) { g.save(); g.translate(x + t * .52, y - t * .33); g.rotate(ANG[q] * Math.PI / 4); g.beginPath(); for (const [a, b] of [[-.4, -.13], [.02, -.13], [.02, -.36], [.45, 0], [.02, .36], [.02, .13], [-.4, .13]]) g.lineTo(a * t, b * t); g.closePath(); if (o.o) { g.strokeStyle = o.o; g.lineWidth = o.ow || 5; g.lineJoin = 'round'; g.stroke(); } g.fillStyle = '#ffd040'; g.fill(); g.restore(); } else txt(q, x, y, { ...o, al: 'left' }); x += L[i]; });
}
function quebrar(s, w, t, p = 500) { const L = []; let l = ''; for (const q of s.split(' ')) { const n = l ? l + ' ' + q : q; if (larg(n, t, TXT, p) > w && l) { L.push(l); l = q; } else l = n; } if (l) L.push(l); return L; }
function grad(x0, y0, x1, y1, cs) { const q = g.createLinearGradient(x0, y0, x1, y1); cs.forEach((c, i) => q.addColorStop(i / (cs.length - 1), c)); return q; }
const ret = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x, y, w, h); };
function inclinado(x, y, w, h, k, c) { g.fillStyle = c; g.beginPath(); g.moveTo(x + k, y); g.lineTo(x + w + k, y); g.lineTo(x + w, y + h); g.lineTo(x, y + h); g.closePath(); g.fill(); }
const OURO = ['#fff6c0', '#ffc838', '#e07818'], FOGO = ['#fff0a0', '#ff9a30', '#e02c28'];
// ---------- entrada ----------
const BOT = ['s', 'k', 'e', 'd'], TEC = { KeyJ: 's', KeyX: 's', KeyK: 'k', KeyC: 'k', KeyL: 'e', KeyV: 'e', KeyI: 'd', Space: 'd', ShiftLeft: 'd', Enter: 'ok', KeyZ: 'ok', Escape: 'pausa', KeyP: 'pausa', Digit1: 'c1', Digit2: 'c2', Digit3: 'c3', Digit4: 'c4', Digit5: 'c5' }, SETA = { ArrowLeft: 'esq', KeyA: 'esq', ArrowRight: 'dir', KeyD: 'dir', ArrowUp: 'cima', KeyW: 'cima', ArrowDown: 'baixo', KeyS: 'baixo' };
const I = { x: 0, y: 0, seg: {}, ap: {}, conf: false, toque: null, disp: matchMedia('(pointer:coarse)').matches ? 'toque' : 'teclado' };
const _k = new Set(), _tq = new Set(), _fila = new Set(), _joy = { id: null, x: 0, y: 0 }; let _toque = null, _ant = {}, _pant = {};
addEventListener('keydown', e => { Som.acordar(); if (e.code === 'KeyM' && !e.repeat) Som.mudo(); const q = SETA[e.code] || TEC[e.code]; if (!q) return; e.preventDefault(); I.disp = 'teclado'; if (!e.repeat) { _k.add(q); _fila.add(q); } });
addEventListener('keyup', e => _k.delete(SETA[e.code] || TEC[e.code])); addEventListener('blur', () => { _k.clear(); _tq.clear(); _joy.x = _joy.y = 0; });
cv.addEventListener('pointerdown', e => { Som.acordar(); if (e.pointerType === 'touch') I.disp = 'toque'; const b = cv.getBoundingClientRect(); _toque = { x: (e.clientX - b.left) / b.width * W, y: (e.clientY - b.top) / b.height * H }; });
const elJoy = document.getElementById('joy'), elBola = document.getElementById('bolinha'), elBase = document.getElementById('basej');
const elCruz = document.getElementById('cruz'), SETAS4 = [...elCruz.children];
// setas de manete: vale deslizar o dedo; entre duas setas sai a diagonal
function moveSetas(e) { const b = elCruz.getBoundingClientRect(), x = (e.clientX - b.left) / b.width * 2 - 1, y = (e.clientY - b.top) / b.height * 2 - 1; if (Math.hypot(x, y) < .2) { _joy.x = _joy.y = 0; } else { const a = Math.round(Math.atan2(y, x) / (Math.PI / 4)) * Math.PI / 4; _joy.x = Math.cos(a); _joy.y = Math.sin(a); } acendeSetas(); }
function acendeSetas() { const q = { cima: _joy.y < -.3, baixo: _joy.y > .3, esq: _joy.x < -.3, dir: _joy.x > .3 }; for (const i of SETAS4) i.classList.toggle('on', q[i.classList[0]]); }
function moveJoy(e) { if (S.op.setas) return moveSetas(e); const b = elBase.getBoundingClientRect(), r = b.width / 2; let x = (e.clientX - b.left - r) / r, y = (e.clientY - b.top - r) / r; const q = Math.hypot(x, y); if (q > 1) { x /= q; y /= q; } _joy.x = x; _joy.y = y; elBola.style.transform = `translate(${x * r * .55}px,${y * r * .55}px)`; }
elJoy.addEventListener('pointerdown', e => { e.preventDefault(); Som.acordar(); I.disp = 'toque'; _joy.id = e.pointerId; try { elJoy.setPointerCapture(e.pointerId); } catch (x) { /* toque simulado */ } moveJoy(e); });
elJoy.addEventListener('pointermove', e => { if (e.pointerId === _joy.id) moveJoy(e); });
for (const n of ['pointerup', 'pointercancel']) elJoy.addEventListener(n, e => { if (e.pointerId === _joy.id) { _joy.id = null; _joy.x = _joy.y = 0; elBola.style.transform = ''; acendeSetas(); } });
document.querySelectorAll('#toque button, #cheats button').forEach(b => { const a = b.dataset.a; b.addEventListener('pointerdown', e => { e.preventDefault(); Som.acordar(); I.disp = 'toque'; _tq.add(a); _fila.add(a); b.classList.add('ap'); }); for (const n of ['pointerup', 'pointercancel', 'pointerleave']) b.addEventListener(n, () => { _tq.delete(a); b.classList.remove('ap'); }); });
addEventListener('contextmenu', e => e.preventDefault());
let lerEntrada = () => {
  const q = new Set([..._k, ..._tq]), ap = {}; let x = (q.has('dir') ? 1 : 0) - (q.has('esq') ? 1 : 0), y = (q.has('baixo') ? 1 : 0) - (q.has('cima') ? 1 : 0);
  if (Math.hypot(_joy.x, _joy.y) > .34) { const a = Math.round(Math.atan2(_joy.y, _joy.x) / (Math.PI / 4)) * Math.PI / 4; x = Math.round(Math.cos(a)); y = Math.round(Math.sin(a)); }
  const pad = navigator.getGamepads && [...navigator.getGamepads()].find(Boolean), pn = {};
  if (pad) { const b = i => pad.buttons[i] && pad.buttons[i].pressed; if (Math.abs(pad.axes[0]) > .4) x = Math.sign(pad.axes[0]); if (Math.abs(pad.axes[1]) > .4) y = Math.sign(pad.axes[1]); if (b(14)) x = -1; if (b(15)) x = 1; if (b(12)) y = -1; if (b(13)) y = 1; pn.s = b(2); pn.k = b(0); pn.e = b(3) || b(5); pn.d = b(1) || b(7); pn.pausa = b(9); pn.ok = b(0); for (const c in pn) { if (pn[c]) { q.add(c); if (!_pant[c]) { ap[c] = true; I.disp = 'controle'; } } } _pant = pn; }
  for (const f of _fila) ap[f] = true; _fila.clear();
  I.x = lim(x, -1, 1); I.y = lim(y, -1, 1); if (I.x === 1 && !_ant.dir) ap.dir = true; if (I.x === -1 && !_ant.esq) ap.esq = true; if (I.y === -1 && !_ant.cima) ap.cima = true; if (I.y === 1 && !_ant.baixo) ap.baixo = true; _ant = { dir: I.x === 1, esq: I.x === -1, cima: I.y === -1, baixo: I.y === 1 };
  I.seg = {}; for (const c of q) I.seg[c] = true; I.ap = ap; I.toque = _toque; _toque = null; I.conf = !!(ap.ok || ap.s || (ap.d && I.disp === 'teclado'));
};
// ---------- sequências (tipo Hadouken) ----------
// Guarda as direções como no teclado numérico, já virado para o lado do rival: 6 é frente, 4 é trás, 2 é baixo.
class Leitor {
  constructor() { this.h = []; this.t = 0; }
  passo(x, y) { this.t++; const d = 5 + x - y * 3; const u = this.h[this.h.length - 1]; if (!u || u[0] !== d) this.h.push([d, this.t]); if (this.h.length > 24) this.h.shift(); }
  seq(n) { let s = ''; this.h.forEach(([d, t], i) => { const ate = i + 1 < this.h.length ? this.h[i + 1][1] : this.t; if (this.t - ate <= n && d !== 5) s += d; }); return s; }
  // devolve o golpe pedido: super, sobe, magia ou avanco
  golpe(b, folga = 1) { const n = 24 * folga | 0; if (b === 's') { if (/2.*6.*2.*6.?$/.test(this.seq(52 * folga | 0))) return 'super'; const s = this.seq(n); if (/6[^4]{0,2}2.*3$/.test(s) || /6[^4]{0,1}23$/.test(s)) return 'sobe'; if (/2.*6$/.test(s)) return 'magia'; } if (b === 'k' && /2.*4$/.test(this.seq(n))) return 'avanco'; return null; }
  limpa() { this.h = []; }
}
ajustaRes(1.25);
