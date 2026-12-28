// As rotinas são civis. As falas conhecem somente o cotidiano local.
// x, y e caminho usam as coordenadas do prédio inteiro (mapas-interior.js). Quem senta tem o pé alinhado com a cadeira de atelie/predio16.py.
Object.assign(NOMES, {
  u16:'17', ramos16:'RAMOS', lidia16:'LÍDIA', ines16:'INÊS', nilo16:'NILO',
  ivo16:'IVO', bento16:'BENTO', rui16:'RUI', dario16:'DARIO', omar16:'OMAR',
  vicente16:'VICENTE', edgar16:'DR. EDGAR',
});

const PESSOAS_INTERIOR16 = {
  entrada: [
    { id:'ramos16', x:760, y:678, d:3, a:'radio', caminho:[[624,678],[760,678]],
      fala:'O vento vai virar. Já dá pra ouvir no vidro da passagem.' },
  ],
  galeria: [
    { id:'lidia16', x:786, y:440, d:0, a:'anotando', caminho:[[755,485],[786,440]],
      fala:'As placas levam a todos os setores. No pátio agora tem gente do bloco de cima.' },
  ],
  celas: [
    { id:'nilo16', x:268, y:212, d:0, a:'parado', caminho:[[268,182],[352,190],[352,214],[268,212]],
      pista:'mesa', fala:'O Edgar? Prefere a mesa do fundo da biblioteca. Diz que ali a lâmpada não reflete nos óculos.' },
  ],
  refeitorio: [
    { id:'ivo16', x:78, y:463, d:1, a:'comendo', fala:'O Edgar saiu apressado. Um caderno verde debaixo do braço, como sempre.', pista:'caderno' },
    { id:'bento16', x:120, y:463, d:1, a:'comendo', volta:'sentado', fase:3,
      fala:'Hoje o caldo veio quente. Ontem a gente teve que fingir que era salada.' },
  ],
  biblioteca: [
    { id:'rui16', x:820, y:221, d:2, a:'lendo', fala:'O pessoal devolve os livros no balcão. O de capa verde fica lá na mesa, com quem escreveu.' },
    { id:'edgar16', x:1026, y:213, d:3, a:'lendo', volta:'pensativo' },
  ],
  academia: [
    { id:'dario16', x:290, y:704, d:0, a:'treino',
      fala:'O segredo é não contar em voz alta. O Nilo sempre inventa duas repetições a mais.' },
  ],
  patio: [
    { id:'omar16', x:546, y:493, d:2, a:'sentado', volta:'conversa-sentado', fase:2,
      pista:'mesa', fala:'No pátio ele fica só um pouco. Quando o vento aperta, vai escrever embaixo daquela luz no fundo da biblioteca.' },
    { id:'vicente16', x:582, y:493, d:3, a:'conversa-sentado', volta:'sentado', fase:5,
      fala:'O Omar diz que sabe o barulho de cada onda. Eu digo que sabe o de cada banco rangendo.' },
  ],
  administracao: [
    { id:'ines16', x:596, y:204, d:3, a:'anotando',
      pista:'caderno', fala:'O Edgar pegou o caderno de capa verde e foi pra leitura. O livro dele ficou no balcão.' },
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

function animaPessoaInterior16(a, dt) {
  const info = a.ambiente;
  let k = info.a;
  if (VOZ.atual?.e === a.e) {
    k = a.acaoAtual.includes('sentado') ? 'conversa-sentado' : 'conversando';
    if (!ELENCO_INTERNO16[a.e][k]) k = 'conversando';
  } else if (info.caminho && a.espera <= 0) {
    const [x, y] = info.caminho[a.alvo];
    const dx = x - a.x, dy = y - a.y;
    const d = Math.hypot(dx, dy);
    const passo = 34 * dt;
    if (d <= passo) {
      a.x = x; a.y = y;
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
    if (info.volta && (a.t + (info.fase || 0)) % 10 > 6) k = info.volta;
  }
  if (a.acaoAtual !== k) {
    a.acaoAtual = k;
    a.fase = 0;
  }
  a.fase += dt;
  a.an = quadroAcao16(a.e, k, a.fase, k === 'andando' ? 9 : k === 'treino' ? 6 : 5);
}
