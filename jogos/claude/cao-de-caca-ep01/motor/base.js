// Base: salvar, tela deitada, vários dedos e ajudantes de desenho.
const CHV = 'jga-cao-de-caca', S = { v: 1, pos: 0, max: 0, op: { mus: 6, sfx: 8, dif: 1, auto: 0, setas: 0, trava: 1, trem: 1, voz: 1, entrada: 'auto' }, ctl: {}, ch: { vida: 0, forca: 0, foco: 0 }, est: { quedas: 0, golpes: 0, perf: 0, t: 0 }, zerou: 0, ep: 0, eps: {}, visto: null, fita: null }; let REVER = null;
(() => { try { const q = JSON.parse(localStorage.getItem(CHV)); if (q && q.v === 1) for (const k in S) if (q[k] !== undefined) S[k] = S[k] && typeof S[k] === 'object' ? Object.assign(S[k], q[k]) : q[k]; } catch (e) { } })();
if (S.zerou && !S.eps[1]) { S.eps[1] = { ok: 1, max: 6 }; S.max = 6; if (!S.pos) S.pos = 6; }  // quem terminou a versão antiga continua no encerramento novo
const salva = () => { try { localStorage.setItem(CHV, JSON.stringify(S)); } catch (e) { } };
const VH = 360, cv = document.getElementById('c'), mundo = document.createElement('canvas'), mx = mundo.getContext('2d'); let cx = cv.getContext('2d'), VW = 640, ESC = 1, PX = 4, MW = 400, MH = 216, EMPE = 0, ALTURA_MUNDO = 0;  // ALTURA_MUNDO: 0 = normal; outro valor pede um plano mais aberto, com essa altura em pixels do mundo
function medir() { const d = Math.min(window.devicePixelRatio || 1, /leve/.test(location.hash) ? 1.5 : 3), w = Math.max(1, Math.round(innerWidth * d)), h = Math.max(1, Math.round(innerHeight * d)); cv.width = w; cv.height = h; EMPE = h > w * 1.02; ESC = h / VH; VW = w / ESC; PX = Math.max(1, Math.ceil(h / 262)); MW = Math.min(Math.ceil(w / PX), 640); if (EMPE) return; if (Math.ceil(w / PX) > 640) PX = Math.ceil(w / 640); if (ALTURA_MUNDO) { PX = h / ALTURA_MUNDO; for (let p = 1; p < 9; p++) if (h / p >= ALTURA_MUNDO - 8 && h / p <= ALTURA_MUNDO + 26) PX = p; if (w / PX > 660) PX = w / 660; } MW = Math.ceil(w / PX); MH = Math.ceil(h / PX); mundo.width = MW; mundo.height = MH; mx.imageSmoothingEnabled = cx.imageSmoothingEnabled = false; }
addEventListener('resize', medir); medir();
// ---- imagens: só as da cena ficam abertas na memória ----
// Aberta, uma folha ocupa largura x altura x 4 bytes. Todas juntas passariam de 400 MB, e celular com pouca memória fecha o jogo. FOTOS guarda o arquivo fechado (leve);
// IMG.nome devolve a versão aberta e pede a abertura se faltar; soltaImg() fecha as que ninguém usa há um tempo. motor/usos.js diz o que cada capítulo usa.
const FOTOS = {}, IMG = {}, LEVE = location.hash === '#leve', MEM = { mb: 0, lim: LEVE ? 48 : (navigator.deviceMemory || 4) < 4 ? 80 : 120, agora: 0, usa: new Set() };
// Cada folha é aberta na memória comum, conferida e só então usada. Em alguns celulares a abertura falha calada e devolve a folha em branco: o boneco some naquele movimento.
// Por isso ref guarda quanto da folha é visível, confereImg() repete a conta na placa de vídeo durante o jogo, e a folha que sumiu é aberta de novo, quantas vezes precisar.
const FILA = { l: [], n: 0 }, PROVA = [];
function visivel(im, placa) {  // soma do que não é transparente, numa cópia pequena; -1 = a própria cópia falhou
  let g = PROVA[placa]; if (!g) { const c = document.createElement('canvas'); c.width = c.height = 160; g = PROVA[placa] = c.getContext('2d', { willReadFrequently: !placa }); }
  g.clearRect(0, 0, 160, 160); g.imageSmoothingEnabled = false; g.drawImage(im, 0, 0, 156, 160); g.fillStyle = '#fff'; g.fillRect(156, 0, 4, 160);
  const d = g.getImageData(0, 0, 160, 160).data; let v = 0; if (d[158 * 4 + 3] < 200) { PROVA[placa] = null; return -1; }
  for (let y = 0; y < 160; y++) for (let x = 0; x < 156; x++) v += d[(y * 160 + x) * 4 + 3]; return v;
}
async function abreFolha(f) {
  if (f.ruim > 1) { const i = new Image(); await new Promise((ok, no) => { i.onload = ok; i.onerror = no; i.src = PASTA[f.n] + f.n + '.png'; }); f.i = i; }
  if (f.i.decode) await f.i.decode();
  const c = document.createElement('canvas'); c.width = f.i.width; c.height = f.i.height; c.getContext('2d', { willReadFrequently: true }).drawImage(f.i, 0, 0);
  const v = visivel(c, 0); if (v <= 0) { c.width = 0; throw new Error('em branco'); } f.ref = v;
  if (f.sumiu > 2 || !window.createImageBitmap) { c.close = () => { c.width = 0; }; return c; }
  const b = await createImageBitmap(c); c.width = 0; return b;
}
// Diário: se o jogo fechar sozinho, a próxima abertura mostra no menu em que cena foi e quanta memória as imagens usavam. Sair do jogo apaga a anotação.
const DIARIO = { t: 0, antes: '', erro: '' };
try { DIARIO.antes = localStorage.getItem('cao-diario') || ''; localStorage.removeItem('cao-diario'); } catch (e) { }
addEventListener('error', e => { if (e.message) DIARIO.erro = String(e.message).slice(0, 70); });
addEventListener('unhandledrejection', e => { DIARIO.erro = String(e.reason?.message || e.reason).slice(0, 70); });
function anotaDiario(onde) { if (MEM.agora < DIARIO.t) return; DIARIO.t = MEM.agora + 2; try { if (onde) localStorage.setItem('cao-diario', onde + ' ' + Math.round(MEM.mb) + 'MB' + (MEM.refeitas ? ' r' + MEM.refeitas : '') + (DIARIO.erro ? ' ' + DIARIO.erro : '')); else localStorage.removeItem('cao-diario'); } catch (e) { } }
function andaFila() { while (FILA.n < 1 && FILA.l.length) { const f = FILA.l.shift(); FILA.n++; abreFolha(f).then(b => { f.b = b; f.ped = 0; f.ruim = 0; f.conf = 0; f.u = Math.max(f.u, MEM.agora); MEM.mb += f.mb; if (MEM.mb > MEM.lim) soltaImg(); }, () => { f.ped = 0; f.ruim = (f.ruim || 0) + 1; f.volta = MEM.agora + Math.min(4, .15 * 2 ** f.ruim); }).then(() => { FILA.n--; andaFila(); }); } }
const abreImg = n => { const f = FOTOS[n]; if (!f || f.b || f.ped || (f.volta || 0) > MEM.agora) return; f.ped = 1; FILA.l.push(f); andaFila(); };
function confereImg() {  // uma folha em uso por vez: primeiro as recém-abertas, depois a que está há mais tempo sem conferir
  if (MEM.agora > (MEM.faxina || 0)) { MEM.faxina = MEM.agora + 5; for (const f of Object.values(FOTOS)) if (f.b && !MEM.usa.has(f.n) && MEM.agora - f.u > 20) { f.b.close(); f.b = null; MEM.mb -= f.mb; } }   // o que esta cena não usa e está parado há 20 s
  if (MEM.agora < (MEM.prox || 0)) return; let q = null; for (const f of Object.values(FOTOS)) if (f.b && MEM.agora - f.u < .3 && (!q || (f.conf || 0) < (q.conf || 0))) q = f;
  if (!q) return; MEM.prox = MEM.agora + (q.conf ? 2 : .25); const v = visivel(q.b, 1); if (v < 0) return; q.conf = MEM.agora; if (v > q.ref * .6) return;
  q.b.close(); q.b = null; MEM.mb -= q.mb; q.sumiu = (q.sumiu || 0) + 1; MEM.refeitas = (MEM.refeitas || 0) + 1; MEM.prox = 0; abreImg(q.n);
}
function soltaImg(tudo) { const l = Object.values(FOTOS).filter(f => f.b).sort((a, b) => a.u - b.u); for (const f of l) { if (!tudo && MEM.mb <= MEM.lim) return; const velha = MEM.agora - f.u; if (tudo ? velha < .5 : velha < (MEM.usa.has(f.n) ? 12 : 3)) continue; f.b.close(); f.b = null; MEM.mb -= f.mb; } }
const pedeImg = l => { MEM.usa = new Set(l || []); for (const n of MEM.usa) abreImg(n); if (MEM.mb > MEM.lim) soltaImg(); }, faltaImg = () => { for (const n of MEM.usa) if (FOTOS[n] && FOTOS[n].ped === 1 && !FOTOS[n].ruim) return 1; return 0; };
const carrega = Promise.all(Object.values(PASTAS).flatMap(l => l.split(' ')).map(n => new Promise((ok, no) => { const i = new Image(), f = FOTOS[n] = { n, i, b: null, ped: 0, u: 0, mb: 0 }; Object.defineProperty(IMG, n, { enumerable: true, get() { f.u = MEM.agora; if (f.b) return f.b; if (!f.ped) abreImg(n); return f.i; } }); i.onload = () => { f.mb = i.width * i.height * 4 / 1048576; ok(); }; i.onerror = () => no(new Error('faltou ' + n)); i.src = PASTA[n] + n + '.png'; })));
const F1 = '"Jersey 10", "Arial Narrow", sans-serif';
function txt0(s, x, y, { t = 16, c = '#fff', a = 'left', o = '#0c0a12', w = 0 } = {}) { cx.font = t + 'px ' + F1; cx.textAlign = a; cx.textBaseline = 'middle'; if (w && cx.measureText(s).width > w) cx.font = Math.max(8, t * w / cx.measureText(s).width) + 'px ' + F1; if (o) { cx.lineJoin = 'round'; cx.lineWidth = Math.max(2, t / 6); cx.strokeStyle = o; cx.strokeText(s, x, y); } cx.fillStyle = c; cx.fillText(s, x, y); }
// texto pronto em imagem: contorno grosso custa caro para refazer a cada quadro
let TX = new Map(), txK = 0, txP = 0; function txt(s, x, y, o = {}) { const t = o.t || 16; if (t % 1 || t > 60 || Math.abs(cx.getTransform().a - ESC) > 1e-3) return txt0(s, x, y, o); if (txK !== ESC) { txK = ESC; TX.clear(); txP = 0; } const k = s + '|' + t + (o.c || '') + '|' + (o.w || 0) + (o.o === null ? 'n' : ''); let q = TX.get(k); if (!q) { const w = Math.min(larg(s, t), o.w || 9999) + t / 2 + 6, h = t * 1.5 + 4, c = document.createElement('canvas'); c.width = Math.ceil(w * ESC); c.height = Math.ceil(h * ESC); const g = c.getContext('2d'); g.setTransform(ESC, 0, 0, ESC, 0, 0); const m = cx; cx = g; txt0(s, t / 4 + 3, h / 2, { ...o, a: 'left' }); cx = m; q = { c, h, l: w - t / 2 - 6 }; txP += c.width * c.height; if (TX.size > 160 || txP > 2.5e6) for (const [z, v] of [...TX].slice(0, 60)) { txP -= v.c.width * v.c.height; v.c.width = 0; TX.delete(z); } TX.set(k, q); } const X = x - t / 4 - 3 - (o.a === 'center' ? q.l / 2 : o.a === 'right' ? q.l : 0); cx.drawImage(q.c, X, y - q.h / 2, q.c.width / ESC, q.c.height / ESC); }
const larg = (s, t = 16) => { cx.font = t + 'px ' + F1; return cx.measureText(s).width; };
function linhas(s, w, t = 16) { const o = []; let l = ''; for (const p of s.split(' ')) { const q = l ? l + ' ' + p : p; if (larg(q, t) > w && l) { o.push(l); l = p; } else l = q; } if (l) o.push(l); return o; }
const cor = (c, k) => { const n = parseInt(c.slice(1), 16), f = v => Math.round(k < 0 ? v * (1 + k) : v + (255 - v) * k); return `rgb(${f(n >> 16)},${f(n >> 8 & 255)},${f(n & 255)})`; };
function caixa(x, y, w, h, c = '#2c2834', { a = 1, press = 0, bor = '#0c0a12' } = {}) { const v = cx.globalAlpha; cx.globalAlpha = v * a; cx.fillStyle = bor; cx.fillRect(x + 2, y, w - 4, h); cx.fillRect(x, y + 2, w, h - 4); cx.fillStyle = cor(c, -.38); cx.fillRect(x + 2, y + 2, w - 4, h - 4); cx.fillStyle = cor(c, .26); cx.fillRect(x + 2, y + 2 + press, w - 4, h - 6 - press); cx.fillStyle = c; cx.fillRect(x + 3, y + 3 + press, w - 6, h - 8 - press); cx.globalAlpha = v; }
// toque: áreas refeitas a cada quadro; o direcional e os golpes aceitam dedos ao mesmo tempo
let HIT = []; const DEDOS = new Map(), C = { dx: 0, dy: 0, def: 0, tiro: 0 }, TEC = {};
const area = (x, y, w, h, f, id, o = {}) => { HIT.push({ x, y, w, h, f, id, ...o }); for (const d of DEDOS.values()) if (d.id === id) return 1; return 0; };
const ponto = e => { const r = cv.getBoundingClientRect(), k = cv.width / r.width; return [(e.clientX - r.left) * k / ESC, (e.clientY - r.top) * k / ESC]; }, acha = (x, y) => { for (let i = HIT.length - 1; i >= 0; i--) { const h = HIT[i]; if (x >= h.x && x <= h.x + h.w && y >= h.y && y <= h.y + h.h) return h; } return null; };
function bot(x, y, w, h, s, f, { c = '#3c3848', t = 20, off = 0, sub, id = s, tc = '#fff' } = {}) { const p = area(x, y, w, h, off ? () => som('nao') : () => { som('menu'); f(); }, id) && !off ? 2 : 0; caixa(x, y, w, h, off ? '#24222c' : c, { press: p }); txt(s, x + w / 2, y + h / 2 + p - 1 - (sub ? 7 : 0), { t, a: 'center', c: off ? '#7c7888' : tc, w: w - 10 }); if (sub) txt(sub, x + w / 2, y + h / 2 + p + 9, { t: 14, a: 'center', c: '#b8b0c0', w: w - 8 }); }
let STK = null; cv.addEventListener('pointerdown', e => { e.preventDefault(); Som.acordar(); const [x, y] = ponto(e), h = acha(x, y); try { cv.setPointerCapture(e.pointerId); } catch (_) { } const d = { id: h && h.id, x, y, x0: x, y0: y }; DEDOS.set(e.pointerId, d); if (h && h.stick) { STK = d; d.cx = h.cx; d.cy = h.cy; if (!S.op.setas && !S.op.trava) { d.cx = x; d.cy = y; } direc(d); } else if (h && h.ja) h.f(x, y); });
cv.addEventListener('pointermove', e => { const d = DEDOS.get(e.pointerId); if (!d) return; [d.x, d.y] = ponto(e); if (d === STK) direc(d); });
function direc(d) { let x = d.x - d.cx, y = d.y - d.cy; const n = Math.hypot(x, y); if (n < 7) { C.dx = C.dy = 0; return; } if (S.op.setas) { const a = Math.round(Math.atan2(y, x) / (Math.PI / 4)) * Math.PI / 4; C.dx = Math.cos(a); C.dy = Math.sin(a); return; } const k = Math.min(1, n / 34) / n; C.dx = x * k; C.dy = y * k; if (!S.op.trava && n > 46) { d.cx += x * (1 - 46 / n); d.cy += y * (1 - 46 / n); }  /* travado, a base não segue o dedo */ }
const solta = (e, vale) => { const d = DEDOS.get(e.pointerId); if (!d) return; DEDOS.delete(e.pointerId); if (d === STK) { STK = null; C.dx = C.dy = 0; return; } if (!vale) return; const [x, y] = ponto(e), h = acha(x, y); if (h && h.id === d.id && !h.ja && !h.stick) h.f(x, y); };
cv.addEventListener('pointerup', e => solta(e, 1)); cv.addEventListener('pointercancel', e => solta(e, 0)); addEventListener('contextmenu', e => e.preventDefault());
// Teclado, mouse e controle físico: motor/controles.js
