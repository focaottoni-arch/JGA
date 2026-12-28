const OBJETIVO_INTERIOR16 = {
  caderno: 'Caderno de capa verde',
  mesa: 'Mesa sob a luminária da biblioteca',
};

function progressoEdgar16() {
  const dados = S.eps[16];
  return dados.busca ||= { local: 'galeria', x: 100, y: 288, d: 1, pistas: {}, achou: false };
}

function qtdPistas16(busca) {
  return Object.keys(OBJETIVO_INTERIOR16).filter(p => busca.pistas[p]).length;
}

function acoesInterior16(amb, busca) {
  const j = L.j;
  const acoes = Object.entries(amb.setor.portas).map(([alvo, [x,y]]) => ({
    x, y, alvo, tipo:'porta', titulo:PASSAGENS16[alvo], s:'IR', alcance:39,
  }));
  for (const a of amb.gente) {
    const { fala: texto, pista } = a.ambiente;
    if (texto) acoes.push({ x:a.x, y:a.y, tipo:'pessoa', ator:a, texto, pista,
      titulo:NOMES[a.e], s:'FALAR', alcance:38 });
    if (a.e === 'edgar16' && !busca.achou) {
      acoes.push({ x:a.x-43, y:a.y+22, tipo:'edgar', ator:a,
        titulo:qtdPistas16(busca) >= 2 ? 'Dr. Edgar' : 'Leitor no fundo', s:'VER', alcance:24 });
    }
  }
  if (amb.chave === 'biblioteca') acoes.push({
    x:238, y:167, tipo:'livro', s:'LER', titulo:'Estante de devoluções', alcance:38,
    texto:'Um atlas de marés, três revistas e um bilhete: “deixei o caderno verde na mesa do fundo”.',
    pista:'caderno',
  });
  return acoes.map(a => ({...a, d:Math.hypot(j.x-a.x,j.y-a.y)})).sort((a,b) => a.d-b.d);
}

function painelInterior16(amb, busca, acoes) {
  const x=12, w = Math.min(176, VW/2 - 84);
  caixa(x,6,w,36,'#202b31',{a:.95});
  txt(amb.setor.nome.toUpperCase(),x+9,17,{t:19,w:w-18,c:'#e1e8d8'});
  txt(busca.achou ? 'Edgar localizado' : 'Dr. Edgar  ·  Pistas ' + qtdPistas16(busca) + '/2',
    x+9,32,{t:15,w:w-18,c:'#b9cfc2'});
  for (const a of acoes) {
    if (a.tipo !== 'porta' || a.d > 198) continue;
    const [px, py] = naTela(a.x, a.y-33);
    if (px < 40 || px > VW-40 || py < 53 || py > VH-48) continue;
    const w = Math.min(134, larg(a.titulo, 15)+16);
    caixa(px-w/2,py-10,w,20,'#243236',{a:a.d < 80 ? .98 : .74});
    txt(a.titulo,px,py,{t:15,a:'center',w:w-8,c:a.d < a.alcance ? '#e8cb8e' : '#d0dbcc'});
  }
  const a = acoes.find(p => p.d <= p.alcance);
  if (a && a.tipo !== 'porta') {
    const quem = a.ator || a;
    const [px, py] = naTela(quem.x, quem.y-51);
    if (px > 60 && px < VW-60 && py > 53 && py < VH-48)
      txt(a.titulo,px,py,{t:17,a:'center',w:146,c:'#f2d9a1'});
  }
}

function buscaFrame16(amb, busca, manda) {
  return dt => {
    animaInterior16(amb, dt);
    busca.local = amb.chave; busca.x = L.j.x; busca.y = L.j.y; busca.d = L.j.dir;
    if (atalhoRelogio16 && !VOZ.atual) {
      atalhoRelogio16 = false;
      manda({tipo:'pulso'});
      return true;
    }
    const acoes = acoesInterior16(amb, busca);
    const a = acoes.find(p => p.d <= p.alcance);
    cena.acao = a ? { s:a.s, f() { manda(a); } } : null;
    cena.frente = () => painelInterior16(amb, busca, acoes);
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
  cam((j.x + a.x) / 2, (j.y + a.y) / 2 + 1, 1.32, 3.8);
  // Mantém os capítulos anteriores na mesma posição e conduz a pausa pela
  // expressão do Edgar. O encontro acaba antes de qualquer fala entre os dois.
  let t = 0;
  yield {
    p(dt) {
      t += dt;
      for (const other of amb.gente) if (other !== a) animaPessoaInterior16(other, dt);
      amb.t += dt;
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

addEventListener('keydown', e => {
  const v = VOZ.atual;
  if (ROT?.k !== '16.4' || PAUSA || !v?.op || v.n < v.s.length || e.repeat) return;
  const i = ['Digit1', 'Digit2'].indexOf(e.code);
  if (i >= 0 && i < v.op.length) { v.r = i; v.fim = 1; }
});
