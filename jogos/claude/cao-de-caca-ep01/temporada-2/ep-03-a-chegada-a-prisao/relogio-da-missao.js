// Uma fonte de tempo para o pulso, o HUD e o save.
// A versão anterior só gravava os segundos restantes ao fechar a Parte 01.
const PRAZO16 = 4 * 60 * 60;
const RITMO_RELOGIO16 = 12;
let atalhoRelogio16 = false;

function migraRelogio16() {
  const antigo = S.eps[16];
  if (!antigo?.parte01 || antigo.relogioV === 2) return;
  const anterior = 54_000;  // unidade do formato legado
  const gasto = anterior - cl(antigo.relogio ?? anterior, 0, anterior);
  antigo.relogio = Math.max(0, PRAZO16 - gasto);
  antigo.relogioV = 2;
  antigo.max = Math.max(3, antigo.max || 0);
  if ((antigo.pos ?? 2) === 2) antigo.pos = 3;
  if (EP().n === 16 && S.pos === 2) {
    S.pos = 3;
    S.max = Math.max(S.max, 3);
  }
  salva();
}
migraRelogio16();

const estadoRelogio16 = () => REVER || S.eps[16];
const valorRelogio16 = () => estadoRelogio16()?.relogio;
const missao16EmCurso = () => MODO !== 'menu' && EP().n === 16 && Number.isFinite(valorRelogio16());

function ativaRelogio16() {
  const o = REVER || (S.eps[16] ||= {});
  if (Number.isFinite(o.relogio)) return;
  o.relogio = PRAZO16;
  if (!REVER) {
    o.relogioV = 2;
    salva();
  }
}

function passoRelogio16(dt) {
  if (!missao16EmCurso() || PAUSA || REVER?.para || document.hidden || dt <= 0) return;
  const o = estadoRelogio16();
  if (o.relogio <= 0) return;
  const anterior = o.relogio;
  o.relogio = Math.max(0, anterior - dt * RITMO_RELOGIO16);
  // Persiste periodicamente. Pausa, troca de capítulo e fim também passam por salva().
  if (!REVER && (Math.ceil(anterior / RITMO_RELOGIO16) !== Math.ceil(o.relogio / RITMO_RELOGIO16))) salva();
}

function textoRelogio16(valor = valorRelogio16()) {
  if (!Number.isFinite(valor)) return '--:--:--';
  const t = Math.max(0, Math.ceil(valor));
  return [Math.floor(t / 3600), Math.floor(t / 60) % 60, t % 60].map(doisN).join(':');
}

function pintaPulso16(zoom = 2.65, y = VH / 2) {
  ret16(0, 0, VW, VH, '#10151f');
  cx.drawImage(IMG.relogio16, Math.round(VW / 2 - zoom * 131), Math.round(y - zoom * 63),
    262 * zoom, 126 * zoom);
  txt(textoRelogio16(), VW / 2 + zoom * 4, y + zoom * .5, {
    t: 59, a: 'center', c: Number.isFinite(valorRelogio16()) ? '#d2f0ac' : '#628371',
    o: null, w: 94 * zoom,
  });
}

function hudRelogio16() {
  if (!missao16EmCurso()) return;
  const x = VW / 2;
  const cor = valorRelogio16() <= 600 ? '#ef9e83' : '#d2f0ac';
  const interativo = !PAUSA && MODO === 'anda' && ROT?.i === 4 && !VOZ.atual;
  const apertou = interativo && area(x - 69, 4, 138, 38, () => { atalhoRelogio16 = true; }, 'pulso16');
  caixa(x - 68, 6, 136, 33, '#19262c', { press: apertou ? 2 : 0 });
  txt(textoRelogio16(), x, 23, { t: 26, a: 'center', c: cor, w: 119 });
}

addEventListener('pagehide', () => { if (missao16EmCurso() && !REVER) salva(); });
addEventListener('keydown', e => {
  if (e.code === 'KeyR' && !e.repeat && !PAUSA && MODO === 'anda' && ROT?.k === '16.4' && !VOZ.atual) {
    atalhoRelogio16 = true;
  }
});
