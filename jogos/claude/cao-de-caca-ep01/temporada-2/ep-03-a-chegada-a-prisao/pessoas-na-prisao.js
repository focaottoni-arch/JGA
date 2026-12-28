// As rotinas são civis. As falas conhecem somente o cotidiano local.
// x, y e caminho usam as coordenadas do prédio inteiro (mapas-interior.js). Quem senta tem o pé alinhado com a cadeira de atelie/predio16.py.
Object.assign(NOMES, {
  u16:'17', ramos16:'RAMOS', lidia16:'LÍDIA', ines16:'INÊS', nilo16:'NILO',
  ivo16:'IVO', bento16:'BENTO', rui16:'RUI', dario16:'DARIO', omar16:'OMAR',
  vicente16:'VICENTE', edgar16:'DR. EDGAR', preso16:'PRESIDIÁRIO', q16:'17', inst16:'INSTRUTOR',
});
ELENCO_INTERNO16.preso16 = SPRITES16.preso16;

// dica: a pista de que a pessoa fala. A conversa ajuda a achar o caminho, mas a pista só conta depois da atividade dela.
// evento: a conversa abre uma atividade própria (pistas-da-prisao.js e basquete-cenas.js).
const PESSOAS_INTERIOR16 = {
  docas: [
    { id:'ramos16', x:860, y:150, d:3, a:'radio', caminho:[[752,158],[860,150]],
      fala:'O vento vai virar. Já dá pra ouvir no vidro da passagem.' },
  ],
  galeria: [
    { id:'lidia16', x:640, y:628, d:0, a:'anotando', caminho:[[748,632],[640,628]],
      fala:'As placas levam a todos os setores. No pátio agora tem gente do bloco de cima.' },
  ],
  celas: [
    { id:'nilo16', x:300, y:440, d:0, a:'parado', caminho:[[430,456],[300,440]],
      dica:'mesa', fala:'O Edgar? Prefere a mesa do fundo da biblioteca. Diz que ali a lâmpada não reflete nos óculos.' },
  ],
  refeitorio: [
    { id:'ivo16', x:218, y:759, d:1, a:'comendo', evento:'ivo', dica:'caderno',
      fala:'O Edgar saiu apressado. Um caderno verde debaixo do braço, como sempre.' },
    { id:'bento16', x:260, y:759, d:1, a:'comendo', volta:'sentado', fase:3,
      fala:'Hoje o caldo veio quente. Ontem a gente teve que fingir que era salada.' },
  ],
  biblioteca: [
    { id:'rui16', x:1216, y:691, d:2, a:'lendo', dica:'mesa', fala:'O pessoal devolve os livros no balcão. O de capa verde fica lá na mesa, com quem escreveu.' },
    { id:'edgar16', x:1402, y:689, d:3, a:'lendo', volta:'pensativo', se:() => edgarNaBiblioteca16() },
  ],
  academia: [
    { id:'dario16', x:310, y:1210, d:0, a:'treino',
      fala:'O segredo é não contar em voz alta. O Nilo sempre inventa duas repetições a mais.' },
  ],
  patio: [
    { id:'preso16', x:862, y:806, d:0, a:'quicando', evento:'quadra', dica:'quadra' },
    { id:'omar16', x:672, y:1060, d:2, a:'sentado', volta:'conversa-sentado', fase:2,
      dica:'mesa', fala:'No pátio ele fica só um pouco. Quando o vento aperta, vai escrever embaixo daquela luz no fundo da biblioteca.' },
    { id:'vicente16', x:708, y:1060, d:3, a:'conversa-sentado', volta:'sentado', fase:5,
      fala:'O Omar diz que sabe o barulho de cada onda. Eu digo que sabe o de cada banco rangendo.' },
  ],
  controle: [
    { id:'ines16', x:690, y:468, d:3, a:'anotando',
      dica:'caderno', fala:'O Edgar pegou o caderno de capa verde e foi pra leitura. O livro dele ficou no balcão.' },
  ],
};

function pessoaInterior16(info, sala) {
  const a = ator(info.id, info.x, info.y, info.d, { t: info.fase || 0, an: info.a + ':0' });
  a.ambiente = info;
  a.sala = sala;
  a.fase = info.fase || 0;
  a.alvo = 0;
  a.espera = 2.2 + a.fase * .4;
  a.acaoAtual = info.a;
  return a;
}

function animaPessoaInterior16(a, dt, amb) {
  const info = a.ambiente, j = L?.j;
  if (a.parado || a.preso) { a.an = quadroAcao16(a.e, 'conversando', VOZ.atual?.e === a.e ? tempo : 0, 5); return; }
  let k = info.a;
  if (VOZ.atual?.e === a.e) {
    k = a.acaoAtual.includes('sentado') ? 'conversa-sentado' : 'conversando';
    if (!ELENCO_INTERNO16[a.e][k]) k = 'conversando';
    if (j && info.figurante && k === 'conversando' && ELENCO_INTERNO16[a.e].conversando[2] !== ELENCO_INTERNO16[a.e]['conversa-sentado']?.[2]) {   // em pé, vira para quem fala com ele
      const dx = j.x - a.x, dy = j.y - a.y;
      a.d = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 2 : 3) : dy > 0 ? 0 : 1;
      a.virou = 1;
    }
  } else if (amb?.fixo && (ELENCO_INTERNO16[a.e].torcendo || ELENCO_INTERNO16[a.e].vibra)) {   // tem jogo na quadra
    a.d = info.olha ?? info.d;
    a.virou = 1;
    k = (a.t + (info.fase || 0)) % 5 < 2.2 ? (ELENCO_INTERNO16[a.e].vibra ? 'parado' : 'sentado') : ELENCO_INTERNO16[a.e].vibra ? 'vibra' : 'torcendo';
  } else if (info.caminho && a.espera <= 0) {
    const [x, y, vira] = info.caminho[a.alvo];
    const dx = x - a.x, dy = y - a.y;
    const d = Math.hypot(dx, dy);
    const passo = 34 * dt;
    if (info.figurante && j && d > passo && Math.hypot(j.x - a.x, j.y - a.y) < 26 && (j.x - a.x) * dx + (j.y - a.y) * dy > 0) {
      k = 'parado';   // espera o 17 sair da frente
    } else if (d <= passo) {
      a.x = x; a.y = y;
      if (vira != null) a.d = vira;
      a.alvo = (a.alvo + 1) % info.caminho.length;
      a.espera = 3.3;
    } else {
      a.x += dx * passo / d;
      a.y += dy * passo / d;
      a.d = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 2 : 3) : (dy > 0 ? 0 : 1);
      k = 'andando';
    }
  } else {
    a.espera -= dt;
    if (a.virou) { a.virou = 0; a.d = info.caminho?.[(a.alvo + info.caminho.length - 1) % info.caminho.length][2] ?? info.d; }
    if (info.volta && (a.t + (info.fase || 0)) % 10 > 6) k = info.volta;
  }
  if (a.acaoAtual !== k) {
    a.acaoAtual = k;
    a.fase = 0;
  }
  a.fase += dt;
  a.an = quadroAcao16(a.e, k, a.fase, k === 'andando' ? 9 : k === 'quicando' ? 12 : k === 'treino' ? 6 : 5);
}
