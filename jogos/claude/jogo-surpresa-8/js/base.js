'use strict';
// Base: duas telas (mundo 3D embaixo, painel 2D em cima), entrada, texto e progresso.
const W = 960, H = 540, PI2 = Math.PI * 2;
const cv3 = document.getElementById('mundo'), cv = document.getElementById('jogo'); const g = cv.getContext('2d'); let RES = 1, RES3 = 1;
function ajustaRes(r) { RES = r; cv.width = ri(W * r); cv.height = ri(H * r); }
function ajustaRes3(r) { RES3 = r; cv3.width = ri(W * r); cv3.height = ri(H * r); }
const lim = (v, a, b) => v < a ? a : v > b ? b : v, ri = Math.round, mist = (a, b, t) => a + (b - a) * t;
const rnd = (a = 1, b) => b === undefined ? Math.random() * a : a + Math.random() * (b - a), sorteia = l => l[Math.random() * l.length | 0];
const suave = t => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);
// ---------- progresso ----------
const CHAVE = 'surpresa-8';
const novoSave = () => ({ v: 1, hist: 0, fim: 0, quem: 'lira', rec: {}, viu: {}, lat0: 0, op: { mus: 8, sfx: 7, dif: 1, lat: 0, tremor: 1, flash: 1, imortal: 0, sozinho: 0, livre: 0, botoes: 1 } });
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
function quebrar(s, w, t, p = 500) { const L = []; let l = ''; for (const q of s.split(' ')) { const n = l ? l + ' ' + q : q; if (larg(n, t, TXT, p) > w && l) { L.push(l); l = q; } else l = n; } if (l) L.push(l); return L; }
function grad(x0, y0, x1, y1, cs) { const q = g.createLinearGradient(x0, y0, x1, y1); cs.forEach((c, i) => q.addColorStop(i / (cs.length - 1), c)); return q; }
const ret = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x, y, w, h); };
function inclinado(x, y, w, h, k, c) { g.fillStyle = c; g.beginPath(); g.moveTo(x + k, y); g.lineTo(x + w + k, y); g.lineTo(x + w, y + h); g.lineTo(x, y + h); g.closePath(); g.fill(); }
const OURO = ['#fff6c0', '#ffc838', '#e07818'], FOGO = ['#fff0a0', '#ff9a30', '#e02c28'];
// ---------- entrada ----------
// No ritmo cada toque vale na hora em que aconteceu: por isso o toque vai direto para quem estiver ouvindo (aoTocar), sem esperar o quadro.
const TEC = { KeyF: 'a', KeyW: 'a', ArrowUp: 'a', KeyD: 'a', KeyJ: 'b', KeyS: 'b', ArrowDown: 'b', KeyK: 'b', ArrowLeft: 'esq', KeyA: 'esq', ArrowRight: 'dir', KeyL: 'dir', Space: 'ok', Enter: 'ok', KeyZ: 'ok', Escape: 'pausa', KeyP: 'pausa' };
const I = { ap: {}, toque: null, conf: false, x: 0, y: 0, disp: matchMedia('(pointer:coarse)').matches ? 'toque' : 'teclado', seg: { a: 0, b: 0 } };
const _k = new Set(), _fila = new Set(), _dedo = new Map(); let _toque = null, _pant = {}, aoTocar = null, aoSoltar = null;
const elA = document.getElementById('ba'), elB = document.getElementById('bb');
function faixa(l, on, ts) { const n = I.seg[l] + (on ? 1 : -1); I.seg[l] = Math.max(0, n); (l === 'a' ? elA : elB).classList.toggle('ap', I.seg[l] > 0); if (on) aoTocar && aoTocar(l === 'a' ? 1 : 0, ts); else if (!I.seg[l]) aoSoltar && aoSoltar(l === 'a' ? 1 : 0, ts); }
addEventListener('keydown', e => { Som.acordar(); if (e.code === 'KeyM' && !e.repeat) Som.mudo(); const q = TEC[e.code]; if (!q) return; e.preventDefault(); I.disp = 'teclado'; if (e.repeat) return; _fila.add(e.code === 'ArrowUp' ? 'cima' : e.code === 'ArrowDown' ? 'baixo' : q); if (!_k.has(e.code)) { _k.add(e.code); if (q === 'a' || q === 'b') faixa(q, true, e.timeStamp); else if (q === 'ok' && aoTocar) aoTocar(2, e.timeStamp); } });
addEventListener('keyup', e => { const q = TEC[e.code]; if (_k.delete(e.code) && (q === 'a' || q === 'b')) faixa(q, false, e.timeStamp); });
const soltaTudo = () => { _k.clear(); _dedo.clear(); I.seg.a = I.seg.b = 0; elA.classList.remove('ap'); elB.classList.remove('ap'); }; addEventListener('blur', soltaTudo);
// jogando: metade esquerda da tela = cima, metade direita = baixo (os botões mostram onde)
addEventListener('pointerdown', e => { Som.acordar(); if (e.pointerType === 'touch') I.disp = 'toque'; if (e.target.closest && e.target.closest('#bp')) return; if (aoTocar) { e.preventDefault(); if (e.pointerType === 'mouse' && e.button > 2) return; const l = e.pointerType === 'mouse' && e.button === 2 ? 'b' : e.clientX < innerWidth / 2 ? 'a' : 'b'; _dedo.set(e.pointerId, l); faixa(l, true, e.timeStamp); } const b = cv.getBoundingClientRect(); _toque = { x: (e.clientX - b.left) / b.width * W, y: (e.clientY - b.top) / b.height * H }; }, { passive: false });
for (const n of ['pointerup', 'pointercancel']) addEventListener(n, e => { const l = _dedo.get(e.pointerId); if (l) { _dedo.delete(e.pointerId); faixa(l, false, e.timeStamp); } });
document.getElementById('bp').addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); Som.acordar(); I.disp = 'toque'; _fila.add('pausa'); });
addEventListener('contextmenu', e => e.preventDefault()); addEventListener('touchmove', e => e.preventDefault(), { passive: false });
function lerEntrada() {
  const ap = {}, pad = navigator.getGamepads && [...navigator.getGamepads()].find(Boolean), pn = {};
  if (pad) { const b = i => pad.buttons[i] && pad.buttons[i].pressed; pn.a = b(12) || b(13) || b(14) || b(15) || b(4) || b(6); pn.b = b(0) || b(1) || b(2) || b(3) || b(5) || b(7); pn.pausa = b(9); pn.cima = b(12); pn.baixo = b(13); pn.esq = b(14); pn.dir = b(15); pn.ok = b(0); for (const c in pn) if (!!pn[c] !== !!_pant[c]) { if (pn[c]) { ap[c] = true; I.disp = 'controle'; } if (aoTocar && (c === 'a' || c === 'b')) faixa(c, !!pn[c], performance.now()); } _pant = pn; }
  for (const f of _fila) ap[f] = true; _fila.clear(); I.ap = ap; I.x = (ap.dir ? 1 : 0) - (ap.esq ? 1 : 0); I.y = (ap.baixo ? 1 : 0) - (ap.cima ? 1 : 0); I.toque = _toque; _toque = null; I.conf = !!ap.ok;
}
