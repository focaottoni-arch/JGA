// EP. 04 — estado da missão e controles dos trechos de ritmo.
const PRAZO_FUGA17 = 300;
const CAP_FUGA17 = 3, CAP_CAPTURA17 = 8, CAP_CONCLUSAO17 = 9;
const estadoFuga17 = () => S.eps[17] ||= {};
const naFuga17 = () => ROT?.k.startsWith('17.') && ROT.i >= CAP_FUGA17 && ROT.i < CAP_CAPTURA17;
const textoRelogio17 = () => {
  const t = Math.ceil(estadoFuga17().fugaT ?? PRAZO_FUGA17);
  return '00:' + doisN(Math.floor(t / 60)) + ':' + doisN(t % 60);
};
function passoRelogio17(dt) {
  if (!naFuga17() || REVER || PAUSA || document.hidden || ESPIMG > 0 && faltaImg()) return;
  const estado = estadoFuga17();
  if (estado.fugaT == null) return;
  estado.fugaT = Math.max(0, estado.fugaT - dt);
  esperaSalvar17 += dt;
  if (esperaSalvar17 >= 5 || estado.fugaT === 0) {
    esperaSalvar17 = 0;
    salva();
  }
  if (estado.fugaT === 0) comeca(CAP_CAPTURA17);
}
let esperaSalvar17 = 0;
function hudFuga17() {
  if ((!naFuga17() && MODO !== 'ritmo17') || REVER) return;
  const x = VW / 2;
  if (naFuga17()) {
    caixa(x - 56, 5, 112, 30, '#232c3e');
    txt(textoRelogio17(), x, 19, { t: 22, a: 'center', c: estadoFuga17().fugaT < 30 ? '#ff7777' : '#f1dfb2' });
  }
  if (MODO === 'cut' || MODO === 'ritmo17') bot(VW - 48, 5, 42, 30, 'II', () => { PAUSA = 'pausa'; salva(); }, { id: 'pausa-fuga17' });
}

const PALCOS_FUGA17 = {
  'enfermaria-fuga': [[130,147,248,185],[398,146,496,193],[630,146,754,180]],
  'patio-cca-fuga': [[135,154,255,185],[380,154,450,204],[640,154,760,185]],
  'galeria-fuga': [[120,132,250,184],[350,132,478,184],[637,132,767,184]],
  'cais-fuga': [[80,131,140,173],[230,135,300,171],[674,131,797,168]],
};
for (const [nome, moveis] of Object.entries(PALCOS_FUGA17)) {
  MP[nome] = { w: 900, h: 430, s: [[0,0,900,120], [0,395,900,430], ...moveis] };
}
const ELENCO_FUGA17 = ['crianca17','pre17','adolescente17','jovem17','brayan17','aluno17','cientistaNovo17','guardaFuga17','nadador17'];
for (const [i, nome] of ELENCO_FUGA17.entries()) {
  FOL[nome] = { n: 'elenco-fuga-' + i, i: 0, p: { id: 0, 'examinar': 9, 'reagir': 10 } };
  for (let j = 0; j < 8; j++) FOL[nome].p['passo' + j] = j + 1;
}

function* bibliotecaFuga17() {
  const amb = montaInterior16(1359, 711, 2, true);
  let edgar = amb.gente.find(p => p.e === 'edgar16');
  if (!edgar) {
    const ficha = PESSOAS_INTERIOR16.biblioteca.find(p => p.id === 'edgar16');
    edgar = pessoaInterior16(ficha, 'biblioteca');
    amb.gente.push(edgar);
  }
  const eu = ator('u16', L.j.x, L.j.y, 2, { an:'parado:0' });
  L = null;
  amb.foco = eu;
  corta((edgar.x + eu.x) / 2, 691, 1.55);
  yield junto(abre(.4), esperaInterior16(amb, .42));
  return [amb, eu, edgar];
}

function palcoFuga17(nome, x = 450, y = 225, z = 1) {
  cenario(nome, x, y, z);
  ROT.semPular = 1;
  Som.musica(null);
  if (nome === 'galeria-fuga') {
    cena.extra = (g, ox) => {
      const intensidade = .07 + .045 * Math.sin(tempo * 4);
      g.fillStyle = 'rgba(235,70,61,' + intensidade + ')';
      g.fillRect(-ox, 0, 900, 430);
    };
  }
}

function ritmoFuga17(total, titulo, desenha) {
  let marcados = 0, t = 0, apertado = false, mensagem = 'Aperte na marca';
  const alvo = () => marcados % 2 ? 'maoB' : 'maoA';
  const aperte = acao => {
    if (apertado || marcados >= total) return;
    apertado = true;
    if (acao === alvo() && Math.abs(t - .66) <= .24) {
      marcados++;
      mensagem = 'CERTO';
    } else mensagem = 'Aguarde a próxima marca';
  };
  const q = jogando(dt => {
    t += dt;
    if (t >= 1.06) { t %= 1.06; apertado = false; }
    for (const a of ['maoA','maoB']) if (Entrada.nova(a)) aperte(a);
    if (marcados < total) return false;
    q.fim();
    return true;
  }, () => {});
  q.ini = () => {
    MODO = 'ritmo17';
    cena.frente = dt => {
      desenha?.(dt, marcados / total);
      const x = VW / 2;
      caixa(x - 156, 276, 312, 68, '#25293c');
      txt(titulo, x, 289, { t: 21, a:'center' });
      barra(x - 102, 305, 204, 8, Math.min(1,t/1.06), '#e4b77f');
      cx.fillStyle = '#ecf8ee';
      cx.fillRect(x + 23, 302, 3, 14);
      txt(mensagem + '  ·  ' + marcados + '/' + total, x, 327, { t: 16, a:'center' });
      for (const [i, a] of ['maoA','maoB'].entries()) {
        bot(x + (i ? 162 : -218), 285, 56, 48, i ? 'B' : 'A', () => aperte(a),
          { id:'fuga-' + a, c:a === alvo() ? '#704c53' : '#3e495e' });
      }
    };
  };
  q.fim = () => { MODO = 'cut'; cena.frente = null; };
  return q;
}
