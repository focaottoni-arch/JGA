// Uma fonte de tempo para o pulso, o HUD e o save. Cada segundo de missão é um segundo de verdade.
// Só conta enquanto a pessoa joga: cutscene, conversa e pausa não gastam o prazo.
const PRAZO16 = 90 * 60;   // 01:30:00
const ALERTAS16 = [[30 * 60, 'RESTAM 30 MINUTOS'], [15 * 60, 'RESTAM 15 MINUTOS'], [5 * 60, 'RESTAM 5 MINUTOS'], [60, 'RESTA 1 MINUTO']];
let atalhoRelogio16 = false;
const ALERTA16 = { s: '', t: 0 };

function migraRelogio16() {
  const antigo = S.eps[16];
  if (!antigo || antigo.relogioV === 3) return;
  const prazoAnterior = 14_400;   // prazo das versões até a 3.4.9
  if (antigo.parte01 && antigo.relogioV !== 2) {   // formato de antes da 3.4.8
    const gasto = 54_000 - cl(antigo.relogio ?? 54_000, 0, 54_000);
    antigo.relogio = Math.max(0, prazoAnterior - gasto);
    antigo.max = Math.max(3, antigo.max || 0);
    if ((antigo.pos ?? 2) === 2) antigo.pos = 3;
    if (EP().n === 16 && S.pos === 2) {
      S.pos = 3;
      S.max = Math.max(S.max, 3);
    }
  }
  // Mantém a mesma fração do prazo: quem tinha metade do tempo continua com metade.
  if (Number.isFinite(antigo.relogio)) antigo.relogio = cl(antigo.relogio, 0, prazoAnterior) / prazoAnterior * PRAZO16;
  antigo.relogioV = 3;
  salva();
}
migraRelogio16();

const estadoRelogio16 = () => REVER || S.eps[16];
const valorRelogio16 = () => estadoRelogio16()?.relogio;
// Antes de o guarda cair o relógio não aparece nem anda, mesmo com um tempo salvo de outra vez.
const relogioLigado16 = () => !!ROT && (ROT.i > 2 || !!ROT.relogio16);
const missao16EmCurso = () => MODO !== 'menu' && EP().n === 16 && relogioLigado16() && Number.isFinite(valorRelogio16());

// O 17 aciona o relógio depois de derrotar o guarda. É o começo da missão: prazo cheio e investigação do zero.
function ativaRelogio16() {
  const o = REVER || (S.eps[16] ||= {});
  ROT.relogio16 = 1;
  o.relogio = PRAZO16;
  if (!REVER) {
    o.relogioV = 3;
    delete o.busca;
    salva();
  }
}

function passoRelogio16(dt) {
  if (!missao16EmCurso() || PAUSA || REVER || MODO === 'cut' || VOZ.atual || document.hidden || dt <= 0) return;
  const o = estadoRelogio16();
  if (o.relogio <= 0) return;
  const anterior = o.relogio;
  o.relogio = Math.max(0, anterior - Math.min(dt, 1));
  for (const [marca, texto] of ALERTAS16) if (anterior > marca && o.relogio <= marca) {
    Object.assign(ALERTA16, { s: texto, t: 3.6 });
    som('alerta16');
  }
  if (o.relogio < 60 && Math.ceil(anterior) !== Math.ceil(o.relogio)) som('relogio16');
  // Persiste periodicamente. Pausa, troca de capítulo e fim também passam por salva().
  if (Math.ceil(anterior / 10) !== Math.ceil(o.relogio / 10)) salva();
}

function textoRelogio16(valor = valorRelogio16()) {
  if (!Number.isFinite(valor)) return '--:--:--';
  const t = Math.max(0, Math.ceil(valor));
  return [Math.floor(t / 3600), Math.floor(t / 60) % 60, t % 60].map(doisN).join(':');
}

// A cor muda aos poucos: verde, âmbar, laranja e vermelho.
const CORES_RELOGIO16 = [[5400, [210, 240, 172]], [2700, [226, 232, 160]], [1800, [240, 212, 136]], [900, [242, 172, 108]], [300, [242, 122, 92]], [0, [255, 78, 72]]];
function corRelogio16(v = valorRelogio16()) {
  if (!Number.isFinite(v)) return '#628371';
  const l = CORES_RELOGIO16;
  let i = 1;
  while (i < l.length - 1 && v < l[i][0]) i++;
  const [a, ca] = l[i - 1], [b, cb] = l[i], k = cl((a - v) / (a - b), 0, 1);
  return '#' + ca.map((q, j) => Math.round((q + (cb[j] - q) * k) / 6) * 6).map(q => Math.min(255, q).toString(16).padStart(2, '0')).join('');
}

function pintaPulso16(zoom = 2.65, y = VH / 2) {
  ret16(0, 0, VW, VH, '#10151f');
  cx.drawImage(IMG.relogio16, Math.round(VW / 2 - zoom * 131), Math.round(y - zoom * 63),
    262 * zoom, 126 * zoom);
  txt(textoRelogio16(), VW / 2 + zoom * 4, y + zoom * .5, {
    t: 59, a: 'center', c: relogioLigado16() ? corRelogio16() : '#628371',
    o: null, w: 94 * zoom,
  });
}

function hudRelogio16() {
  // Some nas lembranças, nos planos de perto e na cesta decisiva: ali o prazo está parado.
  if (!missao16EmCurso() || (MODO === 'cut' && !PAUSA && (cena.tela || ROT.cinema16))) return;
  const v = valorRelogio16(), cor = corRelogio16(v), critico = v <= 300, ultimo = v <= 60;
  const treme16 = ultimo && v > 0 && !PAUSA ? Math.round(Math.sin(tempo * 40)) : 0, x = (MODO === 'basquete16' ? VW - 126 : VW / 2) + treme16;   // na quadra ele sai da frente da cesta
  const interativo = !PAUSA && MODO === 'anda' && ROT?.i === 4 && !VOZ.atual;
  const apertou = interativo && area(x - 69, 4, 138, 38, () => { atalhoRelogio16 = true; }, 'pulso16');
  const bate = critico && tempo % 1 < .5;
  if (v <= 1800) ret16(x - 70, 4, 140, 37, bate ? '#ff5a4c' : v <= 900 ? '#8c4438' : '#75633c');
  caixa(x - 68, 6, 136, 33, critico ? '#321c22' : v <= 1800 ? '#2a2526' : '#19262c', { press: apertou ? 2 : 0 });
  txt(textoRelogio16(), x, 23, { t: 26, a: 'center', c: cor, w: 119 });
  ret16(x - 59, 35, 118, 2, '#10161d');
  ret16(x - 59, 35, 118 * v / PRAZO16, 2, cor);
  if (ALERTA16.t > 0 && !PAUSA && MODO !== 'cut') {
    ALERTA16.t -= 1 / 60;
    const k = Math.min(1, (3.6 - ALERTA16.t) * 5, ALERTA16.t * 3), w = 238;
    cx.globalAlpha = cl(k, 0, 1);
    const ax = MODO === 'basquete16' ? VW - 126 : VW / 2;
    caixa(ax - w / 2, 46, w, 30, '#3a2226');
    ret16(ax - w / 2 + 3, 46, w - 6, 2, cor);
    txt(ALERTA16.s, ax, 61, { t: 21, a: 'center', c: cor });
    cx.globalAlpha = 1;
  }
}

addEventListener('pagehide', () => { if (missao16EmCurso() && !REVER) salva(); });
