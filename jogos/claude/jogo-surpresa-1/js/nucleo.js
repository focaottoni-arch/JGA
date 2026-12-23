// Tela, entrada, fonte de pixels e salvamento.
const cv = document.getElementById('jogo'), g = cv.getContext('2d');
cv.width = W; cv.height = H; g.imageSmoothingEnabled = false;
const rnd = (a = 1, b) => b === undefined ? Math.random() * a : a + Math.random() * (b - a);
const lim = (x, a, b) => Math.max(a, Math.min(b, x));
const ri = Math.round, PI2 = Math.PI * 2;
const TOQUE = matchMedia('(pointer:coarse)').matches;

// ---------- salvamento ----------
const CHAVE = 'fio-de-queijo-1';
const novoSave = () => ({ v: 1, fases: {}, farelos: 0, itens: {}, chapeu: '', no: 0, intro: 0, fim: 0,
  op: { mus: 7, sfx: 8, tremor: 1, flash: 1, calmo: 0 } });
let S = novoSave();
try {
  const d = JSON.parse(localStorage.getItem(CHAVE));
  if (d && d.v === 1) S = { ...novoSave(), ...d, op: { ...novoSave().op, ...d.op } };
} catch (e) {}
function salvar() { try { localStorage.setItem(CHAVE, JSON.stringify(S)); } catch (e) {} }

// ---------- entrada: ações, não teclas ----------
const TECLAS = {
  ArrowLeft: 'esq', KeyA: 'esq', ArrowRight: 'dir', KeyD: 'dir', ArrowUp: 'cima', KeyW: 'cima', ArrowDown: 'baixo', KeyS: 'baixo',
  Space: 'pulo', KeyZ: 'pulo', KeyK: 'pulo', KeyX: 'fio', KeyJ: 'fio', KeyC: 'dash', KeyL: 'dash', ShiftLeft: 'dash', ShiftRight: 'dash',
  Enter: 'ok', Escape: 'pausa', KeyP: 'pausa',
};
const ACOES = ['esq', 'dir', 'cima', 'baixo', 'pulo', 'fio', 'dash', 'ok', 'pausa'];
const I = { seg: {}, ap: {}, disp: TOQUE ? 'toque' : 'teclado', toque: null };
const _tec = new Set(), _tq = new Set(), _fila = new Set(); let _pad = new Set();
addEventListener('keydown', e => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.code === 'KeyM' && !e.repeat) { Som.mudo(); return; }
  const a = TECLAS[e.code]; if (!a) return;
  e.preventDefault(); Som.acordar(); I.disp = 'teclado';
  if (!e.repeat) { _tec.add(e.code); _fila.add(a); }
});
addEventListener('keyup', e => _tec.delete(e.code));
addEventListener('blur', () => { _tec.clear(); _tq.clear(); if (window.pausaAuto) pausaAuto(); });
document.addEventListener('visibilitychange', () => { if (document.hidden && window.pausaAuto) pausaAuto(); });
cv.addEventListener('pointerdown', e => {
  Som.acordar(); cv.focus(); const r = cv.getBoundingClientRect();
  I._t = { x: (e.clientX - r.left) * W / r.width, y: (e.clientY - r.top) * H / r.height };
});
for (const b of document.querySelectorAll('[data-a]')) {
  const a = b.dataset.a, on = e => { e.preventDefault(); Som.acordar(); I.disp = 'toque'; _tq.add(a); _fila.add(a); b.classList.add('on'); },
    off = e => { e.preventDefault(); _tq.delete(a); b.classList.remove('on'); };
  if (a === 'esq' || a === 'dir') continue;
  b.addEventListener('pointerdown', on); for (const n of ['pointerup', 'pointercancel', 'pointerleave']) b.addEventListener(n, off);
}
{ // direcional: dá para deslizar o dedo de um lado para o outro
  const d = document.getElementById('dpad'), bs = [...d.querySelectorAll('[data-a]')];
  const marca = e => {
    e.preventDefault(); I.disp = 'toque'; const r = d.getBoundingClientRect(), a = e.clientX < r.left + r.width / 2 ? 'esq' : 'dir';
    if (!_tq.has(a)) { _tq.delete('esq'); _tq.delete('dir'); _tq.add(a); _fila.add(a); }
    bs.forEach(b => b.classList.toggle('on', b.dataset.a === a));
  };
  const solta = () => { _tq.delete('esq'); _tq.delete('dir'); bs.forEach(b => b.classList.remove('on')); };
  d.addEventListener('pointerdown', e => { Som.acordar(); d.setPointerCapture(e.pointerId); marca(e); });
  d.addEventListener('pointermove', e => { if (d.hasPointerCapture(e.pointerId)) marca(e); });
  for (const n of ['pointerup', 'pointercancel', 'lostpointercapture']) d.addEventListener(n, solta);
}
addEventListener('contextmenu', e => { if (e.target.closest('#caixa,#toque')) e.preventDefault(); });

function lerEntrada() {
  const pads = navigator.getGamepads ? navigator.getGamepads() : []; const novo = new Set();
  for (const q of pads) if (q) {
    const b = n => q.buttons[n] && q.buttons[n].pressed;
    if (b(14) || q.axes[0] < -.4) novo.add('esq'); if (b(15) || q.axes[0] > .4) novo.add('dir');
    if (b(12) || q.axes[1] < -.5) novo.add('cima'); if (b(13) || q.axes[1] > .5) novo.add('baixo');
    if (b(0)) novo.add('pulo'); if (b(2) || b(7) || b(5)) novo.add('fio'); if (b(1) || b(3) || b(6) || b(4)) novo.add('dash');
    if (b(9)) novo.add('pausa');
  }
  if (novo.size) I.disp = 'controle'; _pad = novo;
  const h = {}; for (const k of _tec) h[TECLAS[k]] = true; for (const a of _tq) h[a] = true; for (const a of _pad) h[a] = true;
  for (const a of ACOES) {
    const antes = I.seg[a], q = _fila.has(a);
    I.ap[a] = q || (!!h[a] && !antes); I.seg[a] = !!h[a] || q;
  }
  _fila.clear(); I.toque = I._t || null; I._t = null;
  I.conf = I.ap.pulo || I.ap.ok; I.volta = I.ap.pausa || I.ap.dash;
}
const NOMES = {
  teclado: { mover: 'as setas', pulo: 'ESPAÇO', fio: 'X', dash: 'C' },
  toque: { mover: 'o direcional', pulo: 'PULO', fio: 'FIO', dash: 'ROLA' },
  controle: { mover: 'o analógico', pulo: 'A', fio: 'X', dash: 'B' },
};
const dica = s => s.replace(/\{(\w+)\}/g, (_, a) => NOMES[I.disp][a]);

// ---------- fonte 5x7 (colunas em hexadecimal, bit 0 = topo) ----------
const GL = {};
{
  const base = `!:5F ":07 00 07 #:14 7F 14 7F 14 %:23 13 08 64 62 &:36 49 56 20 50 ':07 (:1C 22 41 ):41 22 1C *:2A 1C 7F 1C 2A +:08 08 3E 08 08 ,:50 30 -:08 08 08 08 .:60 60 /:20 10 08 04 02
0:3E 51 49 45 3E 1:42 7F 40 2:42 61 51 49 46 3:21 41 45 4B 31 4:18 14 12 7F 10 5:27 45 45 45 39 6:3C 4A 49 49 30 7:01 71 09 05 03 8:36 49 49 49 36 9:06 49 49 29 1E ?:02 01 51 09 06
A:7E 11 11 11 7E B:7F 49 49 49 36 C:3E 41 41 41 22 D:7F 41 41 41 3E E:7F 49 49 49 41 F:7F 09 09 09 01 G:3E 41 49 49 7A H:7F 08 08 08 7F I:41 7F 41 J:20 40 41 3F 01 K:7F 08 14 22 41 L:7F 40 40 40 40 M:7F 02 0C 02 7F
N:7F 04 08 10 7F O:3E 41 41 41 3E P:7F 09 09 09 06 Q:3E 41 51 21 5E R:7F 09 19 29 46 S:46 49 49 49 31 T:01 01 7F 01 01 U:3F 40 40 40 3F V:1F 20 40 20 1F W:3F 40 38 40 3F X:63 14 08 14 63 Y:07 08 70 08 07 Z:61 51 49 45 43
a:20 54 54 54 78 b:7F 48 44 44 38 c:38 44 44 44 20 d:38 44 44 48 7F e:38 54 54 54 18 f:08 7E 09 01 g:18 A4 A4 A4 7C h:7F 08 04 04 78 i:44 7D 40 j:40 80 84 7D k:7F 10 28 44 l:41 7F 40 m:7C 04 18 04 78 n:7C 08 04 04 78 o:38 44 44 44 38
p:FC 24 24 24 18 q:18 24 24 18 FC r:7C 08 04 04 08 s:48 54 54 54 20 t:04 3F 44 40 u:3C 40 40 20 7C v:1C 20 40 20 1C w:3C 40 30 40 3C x:44 28 10 28 44 y:1C A0 A0 A0 7C z:44 64 54 4C 44 ı:44 7C 40`;
  for (const m of base.matchAll(/(\S):((?:[0-9A-F]{2}(?:\s+|$))+)/g)) GL[m[1]] = m[2].trim().split(/\s+/).map(h => parseInt(h, 16));
  GL[':'] = [0x36, 0x36]; GL[' '] = [0, 0, 0]; GL['·'] = [8, 8]; GL['>'] = [0x41, 0x22, 0x14, 8]; GL['<'] = [8, 0x14, 0x22, 0x41];
  GL['♥'] = [0x0E, 0x1F, 0x3E, 0x1F, 0x0E]; GL['x'] = GL.x;
}
const _tx = new Map();
function _texto(str, cor) {
  const k = cor + str; let c = _tx.get(k); if (c) return c;
  if (_tx.size > 400) _tx.clear();
  c = document.createElement('canvas'); c.width = Math.max(1, larguraTxt(str)); c.height = 13; const x = c.getContext('2d'); x.fillStyle = cor;
  let px = 0;
  for (const ch of str) {
    const n = ch.normalize('NFD'), ac = n[1]; let b = n[0]; if (b === 'i' && ac) b = 'ı';
    const gl = GL[b] || GL['?'], w = gl.length, mai = b >= 'A' && b <= 'Z', m = px + (w >> 1), y = mai ? 0 : 2;
    gl.forEach((col, i) => { for (let j = 0; j < 8; j++) if (col >> j & 1) x.fillRect(px + i, j + 3, 1, 1); });
    const p = (a, d) => x.fillRect(m + a, y + d, 1, 1);
    if (ac === '\u0301') { p(1, 0); p(0, 1); } else if (ac === '\u0300') { p(-1, 0); p(0, 1); }
    else if (ac === '\u0302') { p(0, 0); p(-1, 1); p(1, 1); } else if (ac === '\u0303') { p(-2, 1); p(-1, 0); p(0, 1); p(1, 0); }
    else if (ac === '\u0327') { x.fillRect(m, 10, 1, 2); x.fillRect(m - 1, 11, 1, 1); }
    px += w + 1;
  }
  _tx.set(k, c); return c;
}
function larguraTxt(str) { let w = 0; for (const ch of str) w += (GL[ch.normalize('NFD')[0]] || GL['?']).length + 1; return Math.max(0, w - 1); }
// al: 0 esquerda, .5 centro, 1 direita. o: cor do contorno. z: escala
function txt(str, x, y, cor = '#fff', { al = 0, o, z = 1 } = {}) {
  str = String(str); x = ri(x - larguraTxt(str) * z * al); y = ri(y) - 3 * z;
  const d = (c, dx, dy) => g.drawImage(c, x + dx, y + dy, c.width * z, c.height * z);
  if (o) { const c = _texto(str, o); for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1], [1, 1], [-1, 1], [0, 2]]) d(c, a * Math.ceil(z / 2), b * Math.ceil(z / 2)); }
  d(_texto(str, cor), 0, 0);
}
function quebrar(str, larg) {
  const l = []; let a = '';
  for (const p of str.split(' ')) { const n = a ? a + ' ' + p : p; if (larguraTxt(n) > larg && a) { l.push(a); a = p; } else a = n; }
  l.push(a); return l;
}
const ret = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(ri(x), ri(y), ri(w), ri(h)); };
function painel(x, y, w, h, f = '#fff3d6', b = '#4a2438', s = '#e6c48f') {
  ret(x + 1, y, w - 2, h, b); ret(x, y + 1, w, h - 2, b); ret(x + 2, y + 1, w - 4, h - 2, f); ret(x + 1, y + 2, w - 2, h - 4, f); ret(x + 2, y + h - 3, w - 4, 2, s);
}
