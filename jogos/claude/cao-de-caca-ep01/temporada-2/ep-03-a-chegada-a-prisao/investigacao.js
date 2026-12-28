// Investigação: cinco pistas obrigatórias, em qualquer ordem. O Edgar só aparece com as cinco.
const PISTAS16 = [
  { id: 'caderno', nome: 'O caderno verde', lugar: 'Refeitório', texto: 'Ivo viu o Edgar sair apressado com um caderno verde debaixo do braço. Ele não larga o caderno.' },
  { id: 'mesa', nome: 'A mesa do fundo', lugar: 'Biblioteca', texto: 'Caneca morna, pano de limpar lente e o lugar de um caderno marcado na poeira. Alguém usa a mesa toda noite.' },
  { id: 'bilhete', nome: 'O bilhete rasgado', lugar: 'Biblioteca', texto: '“deixei o caderno verde na mesa do fundo”. Estava em pedaços na estante de devoluções.' },
  { id: 'documentos', nome: 'A ficha 0417', lugar: 'Controle e revista', texto: 'Ficha com o carimbo da biblioteca: usa óculos e tem um caderno de capa verde autorizado.' },
  { id: 'quadra', nome: 'A dica do presidiário', lugar: 'Quadra do pátio', texto: 'Quando o pátio esvazia, ele vai para a ala leste, onde ainda há uma luz acesa no fundo da sala.' },
];
const ETAPAS16 = ['Investigação iniciada.', 'Primeira informação descoberta.', 'A investigação está avançando.', 'As informações começam a se conectar.', 'Falta uma última evidência.', 'Localização do Dr. Edgar revelada.'];
const pistaDe16 = id => PISTAS16.find(p => p.id === id);

function progressoEdgar16() {
  const dados = S.eps[16];
  const busca = dados.busca ||= { local: 'patio', x: CHEGADA16.patio[0], y: CHEGADA16.patio[1], d: 1, v: 4, pistas: {}, achou: false };
  if (busca.v !== 4) {   // Outra planta: retoma no setor equivalente. As pistas já anotadas continuam valendo.
    const [x, y, d] = CHEGADA16[busca.local] || CHEGADA16.patio;
    const pistas = {};
    for (const { id } of PISTAS16) if (busca.pistas?.[id]) pistas[id] = true;
    Object.assign(busca, { x, y, d, v: 4, pistas, achou: false });
  }
  return busca;
}

const qtdPistas16 = busca => PISTAS16.filter(p => busca.pistas[p.id] === true).length;
const investigacaoCompleta16 = busca => qtdPistas16(busca) === PISTAS16.length;
const edgarNaBiblioteca16 = () => !!REVER || (!!S.eps[16]?.busca?.deduziu && investigacaoCompleta16(S.eps[16].busca));

// Registra uma pista uma vez só. Devolve se ela era nova.
function anotaPista16(busca, id) {
  if (!pistaDe16(id) || busca.pistas[id]) return false;
  busca.pistas[id] = true;
  salva();
  return true;
}

const NOVA_PISTA16 = { id: '', t: 0 };
function* confirmaPista16(amb, busca, id) {
  if (!anotaPista16(busca, id)) return;
  const p = pistaDe16(id), n = qtdPistas16(busca);
  som('pistaNova16');
  let t = 0, bip = 0;
  cena.frente = dt => {
    t += dt;
    const k = suave16(cl(t * 3.4, 0, 1)) * (1 - suave16(cl((t - 2.5) * 4, 0, 1))), w = 330, x = VW / 2 - w / 2, y = 52 - (1 - k) * 40;
    cx.globalAlpha = k;
    caixa(x, y, w, 58, '#263834');
    ret16(x + 3, y + 1, (w - 6) * cl(t / .5, 0, 1), 2, '#c9b87e');
    // o alfinete prende a ficha
    const q = 1 + (1 - cl((t - .2) * 6, 0, 1)) * 2.2;
    ret16(x + 25 - 6 * q, y + 28 - 6 * q, 12 * q, 12 * q, '#8c2f38');
    ret16(x + 25 - 4 * q, y + 28 - 5 * q, 5 * q, 4 * q, '#d8707a');
    txt('PISTA ANOTADA', x + 48, y + 15, { t: 15, c: '#b7c9a7' });
    txt(p.nome, x + 48, y + 33, { t: 23, c: '#f2ecd2', w: 200 });
    txt(ETAPAS16[n], x + 48, y + 49, { t: 14, c: '#aebdb4', w: 210 });
    const virou = t > .8;
    if (virou && !bip) { bip = 1; som('ok'); }
    txt((virou ? n : n - 1) + '/5', x + w - 34, y + 30, { t: virou && t < 1.05 ? 40 : 33, a: 'center', c: virou ? '#ffe3a0' : '#b7c9a7' });
    cx.globalAlpha = 1;
  };
  yield esperaInterior16(amb, 2.75);
  cena.frente = null;
}

function acoesInterior16(amb, busca) {
  const j = L.j, acoes = [];
  for (const a of amb.gente) {
    if (a.sala !== amb.chave || a.oculto) continue;
    const { fala: texto, evento, dica } = a.ambiente;
    if (a.e === 'edgar16') acoes.push({ x: a.x - 43, y: a.y + 22, tipo: 'edgar', ator: a, titulo: 'Dr. Edgar', s: 'VER', alcance: 28 });
    else if (evento || texto) acoes.push({ x: a.x, y: a.y, tipo: evento && !(evento === 'ivo' && busca.pistas.caderno) ? evento : 'pessoa', ator: a, texto, dica, titulo: NOMES[a.e], s: 'FALAR', alcance: a.ambiente.alcance || 40, fundo: a.ambiente.figurante });
  }
  const feita = id => busca.pistas[id];
  if (amb.chave === 'biblioteca') {
    acoes.push({ x: 1284, y: 640, tipo: feita('bilhete') ? 'livro' : 'bilhete', s: 'VER', titulo: 'Estante de devoluções', alcance: 32,
      texto: 'Um atlas de marés, três revistas e o bilhete que eu montei: “deixei o caderno verde na mesa do fundo”.' });
    if (!edgarNaBiblioteca16()) acoes.push({ x: 1360, y: 712, tipo: feita('mesa') ? 'livro' : 'mesa', s: 'EXAMINAR', titulo: 'Mesa da luminária', alcance: 34,
      texto: 'A caneca, o pano e a marca na poeira. Ele ainda volta para cá.' });
  }
  if (amb.chave === 'controle') acoes.push({ x: 624, y: 482, tipo: feita('documentos') ? 'livro' : 'documentos', s: 'PROCURAR', titulo: 'Fichário de circulação', alcance: 32,
    texto: 'A ficha 0417 voltou para a gaveta. Carimbo da biblioteca, óculos, caderno verde.' });
  if (amb.chave === 'galeria' || amb.chave === 'isolamento') acoes.push({ x: 804, y: 1282, tipo: 'livro', s: 'VER', titulo: 'Porta do isolamento', alcance: 26, texto: 'Alta segurança. Trancada por dentro.' });
  return acoes.map(a => ({ ...a, d: Math.hypot(j.x - a.x, j.y - a.y) })).sort((a, b) => a.d + (a.fundo ? 14 : 0) - b.d - (b.fundo ? 14 : 0));   // entre um figurante e uma pista, a pista vence
}

function painelInterior16(amb, busca, acoes, abre16) {
  const x = 12, w = Math.min(190, VW / 2 - 82), n = qtdPistas16(busca);
  const p = area(x, 2, w, 44, abre16, 'investigacao16');
  caixa(x, 6, w, 36, '#202b31', { a: .95, press: p ? 2 : 0 });
  txt(PREDIO16.salas[amb.chave].nome.toUpperCase(), x + 9, 17, { t: 19, w: w - 18, c: '#e1e8d8' });
  txt(busca.deduziu ? 'Edgar na biblioteca' : 'Dr. Edgar', x + 9, 32, { t: 15, c: '#b9cfc2' });
  for (let i = 0; i < 5; i++) {   // uma marca por pista
    ret16(x + w - 74 + i * 13, 27, 10, 9, '#10181e');
    ret16(x + w - 73 + i * 13, 28, 8, 7, i < n ? '#d9b765' : '#36454c');
  }
  const a = acoes.find(q => q.d <= q.alcance);
  if (a) {
    const quem = a.ator || a;
    const [px, py] = naTela(quem.x, quem.y - 51);
    if (px > 60 && px < VW - 60 && py > 53 && py < VH - 48) txt(a.titulo, px, py, { t: 17, a: 'center', w: 160, c: '#f2d9a1' });
  }
}

// Painel completo, aberto pelo toque no canto da tela.
function* painelInvestigacao16(amb, busca) {
  MODO = 'cut';
  L.j.mov = 0;
  let fecha = 0, aberta = PISTAS16.findIndex(p => busca.pistas[p.id]);
  const n = qtdPistas16(busca), w = Math.min(620, VW - 40), x = (VW - w) / 2;
  som('paginaInterna16');
  cena.frente = () => {
    cx.fillStyle = 'rgba(8,10,16,.72)';
    cx.fillRect(0, 0, VW, VH);
    caixa(x, 46, w, 278, '#222b30');
    txt('INVESTIGAÇÃO — DR. EDGAR', x + 18, 66, { t: 25, c: '#f2e6c4' });
    txt('Pistas encontradas: ' + n + '/5', x + 18, 88, { t: 18, c: '#d9b765' });
    txt(ETAPAS16[n], x + 172, 88, { t: 17, c: '#aebdb4', w: w - 200 });
    PISTAS16.forEach((p, i) => {
      const tem = busca.pistas[p.id], y = 102 + i * 31, lw = Math.min(236, w * .42);
      const ap = area(x + 14, y, lw, 28, () => { if (tem) { aberta = i; som('paginaInterna16'); } else som('nao'); }, 'pista' + i);
      caixa(x + 14, y, lw, 28, tem ? (aberta === i ? '#4c5a44' : '#36444a') : '#1b2226', { press: ap ? 2 : 0 });
      ret16(x + 23, y + 9, 9, 9, tem ? '#d9b765' : '#3b474d');
      txt(tem ? p.nome : 'Pista não encontrada', x + 41, y + 14, { t: 18, c: tem ? '#f4efdc' : '#6f7d83', w: lw - 36 });
    });
    const dx = x + Math.min(236, w * .42) + 28, dw = w - (dx - x) - 18, p = PISTAS16[aberta];
    caixa(dx, 102, dw, 152, '#171e22');
    if (p && busca.pistas[p.id]) {
      txt(p.nome, dx + 14, 120, { t: 22, c: '#f2e6c4', w: dw - 24 });
      txt(p.lugar, dx + 14, 139, { t: 15, c: '#c9a765' });
      linhas(p.texto, dw - 28, 18).forEach((l, i) => txt(l, dx + 14, 160 + i * 20, { t: 18, c: '#d4dcd4' }));
    } else {
      linhas(n ? 'Escolha uma pista da lista.' : 'Nenhuma pista ainda. Fale com quem conhece o Edgar e repare nos lugares por onde ele passa.', dw - 28, 18).forEach((l, i) => txt(l, dx + 14, 130 + i * 20, { t: 18, c: '#9fb0b0' }));
    }
    txt(busca.deduziu ? 'Objetivo: encontre o Dr. Edgar na biblioteca.' : 'Objetivo: reúna as cinco pistas para descobrir onde o Dr. Edgar está.', x + 18, 274, { t: 17, c: '#cfe0d4', w: w - 36 });
    bot(VW / 2 - 80, 286, 160, 32, 'VOLTAR', () => { fecha = 1; }, { c: '#9c2c40', t: 20, id: 'fechaInvestigacao' });
  };
  yield { p(dt) { animaInterior16(amb, dt); return fecha; }, fim() {} };
  cena.frente = null;
}

// 5/5: as cinco informações se ligam e apontam para o mesmo lugar.
function* deduz16(amb, busca) {
  MODO = 'cut';
  if (L) L.j.mov = 0;
  const pos = [[-.33, -.27], [.33, -.27], [-.37, .1], [.37, .1], [0, -.36]];
  const LIGA = ['Um caderno que ele não larga.', 'Uma mesa que alguém usa toda noite.', 'Um bilhete para quem sabia onde procurar.', 'Uma ficha com o carimbo da biblioteca.', 'Uma luz acesa na ala leste.'];
  const cartao = (i, k, t, vivo) => {
    const p = PISTAS16[i], [a, b] = pos[i], w = 156, h = 48, x = VW / 2 + a * VW * .92 - w / 2, y = VH * .46 + b * VH * .9 - h / 2 + (1 - k) * 26;
    cx.globalAlpha = k;
    ret16(x + 3, y + 4, w, h, 'rgba(0,0,0,.5)');
    ret16(x, y, w, h, vivo ? '#d8cba4' : '#8f8a78');
    ret16(x, y, w, 2, vivo ? '#f4ead0' : '#aaa592');
    ret16(x + w / 2 - 4, y - 5, 8, 8, '#a5303c');
    txt(p.nome, x + w / 2, y + 18, { t: 19, a: 'center', c: '#2a2230', o: null, w: w - 12 });
    txt(p.lugar.toUpperCase(), x + w / 2, y + 36, { t: 13, a: 'center', c: '#6a5548', o: null, w: w - 12 });
    cx.globalAlpha = 1;
    return [x + w / 2, y + h / 2];
  };
  const quadroD = (feitos, liga, t) => {
    ret16(0, 0, VW, VH, '#12131c');
    for (let i = 0; i < 26; i++) ret16((i * 137) % VW, (i * 71 + t * 7) % VH, 2, 1, '#262a3a');
    const cx0 = VW / 2, cy0 = VH * .52;
    for (let i = 0; i < feitos; i++) {
      const k = i < feitos - 1 ? 1 : liga, [a, b] = pos[i], x = VW / 2 + a * VW * .92, y = VH * .46 + b * VH * .9;
      cx.strokeStyle = '#a5303c'; cx.lineWidth = 2; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + (cx0 - x) * k, y + (cy0 - y) * k); cx.stroke();
    }
    for (let i = 0; i < 5; i++) cartao(i, 1, t, i < feitos);
    sprite16(cx, 'u16', 0, quadroAcao16('u16', 'parado', t, 4), cx0, cy0 + 66, { zoom: 2 });
  };
  yield some2(.3);
  let t0 = 0;
  yield junto(abre(.5), sonha16(.7, t => quadroD(0, 0, t)));
  for (let i = 0; i < 5; i++) {
    som('paginaInterna16');
    yield narra16(LIGA[i], t => quadroD(i + 1, suave16(cl(t * 2.4, 0, 1)), t0 + t), .5);
    t0 += 1;
  }
  som('memoria16');
  yield narra16('Agora tudo faz sentido.', t => {
    quadroD(5, 1, t0 + t);
    const r = 60 + suave16(cl(t * 1.4, 0, 1)) * 60, g = cx.createRadialGradient(VW / 2, VH * .5, 6, VW / 2, VH * .5, r * 1.6);
    g.addColorStop(0, 'rgba(255,214,130,.38)'); g.addColorStop(1, 'rgba(255,214,130,0)');
    cx.fillStyle = g; cx.fillRect(0, 0, VW, VH);
    txt('BIBLIOTECA', VW / 2, VH * .5 - 92, { t: 30, a: 'center', c: '#ffe3a0' });
  }, .8);
  yield some2(.3);
  cena.tela = null;
  if (!REVER) { busca.deduziu = true; salva(); }
  if (!amb.gente.some(a => a.e === 'edgar16')) amb.gente.push(pessoaInterior16(PESSOAS_INTERIOR16.biblioteca.find(p => p.id === 'edgar16'), 'biblioteca'));
  yield abre(.4);
  if (REVER) return;
  let t = 0;
  cena.frente = dt => { t += dt; const k = Math.min(1, t * 4, (2.6 - t) * 4); cx.globalAlpha = cl(k, 0, 1); caixa(VW / 2 - 170, 54, 340, 46, '#263834'); txt('NOVO OBJETIVO', VW / 2, 67, { t: 15, a: 'center', c: '#b7c9a7' }); txt('Encontre o Dr. Edgar na biblioteca', VW / 2, 85, { t: 21, a: 'center', c: '#f2ecd2' }); cx.globalAlpha = 1; };
  yield esperaInterior16(amb, 2.6);
  cena.frente = null;
}

function buscaFrame16(amb, busca, manda) {
  return dt => {
    contornaQuina16(dt);
    animaInterior16(amb, dt);
    const mudou = busca.local !== amb.chave;
    busca.local = amb.chave; busca.x = L.j.x; busca.y = L.j.y; busca.d = L.j.dir;
    if (mudou) salva();
    if (atalhoRelogio16 && !VOZ.atual) {
      atalhoRelogio16 = false;
      manda({ tipo: 'pulso' });
      return true;
    }
    const acoes = acoesInterior16(amb, busca);
    const a = acoes.find(p => p.d <= p.alcance);
    cena.acao = a ? { s: a.s, f() { manda(a); } } : null;
    cena.frente = () => painelInterior16(amb, busca, acoes, () => manda({ tipo: 'painel' }));
  };
}

function* mostraPulsoDeNovo16(amb) {
  MODO = 'cut';
  const j = L.j;
  j.mov = 0;
  j.poseInterior16 = 'pulso:2';
  yield esperaInterior16(amb, .22);
  cena.tela = () => pintaPulso16();
  yield esperaInterior16(amb, 1.38);
  cena.tela = null;
  j.poseInterior16 = null;
}

function* encontraEdgar16(amb, a) {
  L.j.mov = 0;
  const j = L.j;
  const dx = a.x - j.x, dy = a.y - j.y;
  olha(j, dx, dy);
  a.d = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 3 : 2) : dy > 0 ? 1 : 0;
  cam((j.x + a.x) / 2, (j.y + a.y) / 2 - 8, 2, 3.2);
  // Mantém os capítulos anteriores na mesma posição e conduz a pausa pela
  // expressão do Edgar. O encontro acaba antes de qualquer fala entre os dois.
  let t = 0;
  yield {
    p(dt) {
      t += dt;
      animaInterior16(amb, dt, a);
      let acao = 'lendo', inicio = 0, fps = 5;
      if (t >= 1.92) { acao = 'serio'; inicio = 1.92; fps = 4; }
      else if (t >= .77) { acao = 'oculos'; inicio = .77; }
      a.an = acao + ':' + Math.min(ELENCO_INTERNO16.edgar16[acao][1]-1, Math.floor((t-inicio)*fps));
      return t >= 3.15;
    },
    fim() {},
  };
  yield some2(.72);
}
