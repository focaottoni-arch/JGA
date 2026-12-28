const PASSAGENS16 = {
  entrada: 'Passarela do mar', galeria: 'Galeria central', celas: 'Bloco de celas',
  refeitorio: 'Refeitório', biblioteca: 'Biblioteca', academia: 'Academia',
  patio: 'Pátio', administracao: 'Administração',
};
const ACOES_AMBIENTE16 = {
  entrada: { som: 'marNoAlto16', passo: 6, oceano: 1 },
  galeria: { som: 'corredorInterno16', passo: 7 },
  celas: { som: 'corredorInterno16', passo: 9 },
  refeitorio: { som: 'bandejaInterna16', passo: 4.6 },
  biblioteca: { som: 'paginaInterna16', passo: 5.8 },
  academia: { som: 'academiaInterna16', passo: 4.3 },
  patio: { som: 'marNoAlto16', passo: 5.7, oceano: 1 },
  administracao: { som: 'arquivoInterno16', passo: 6.4 },
};
const faseAmbiente16 = ids => ids.map(id => {
  const [arquivo] = ELENCO_INTERNO16[id].parado;
  return arquivo;
});

function figuraInterior16(g, nome, x, y, t) {
  const [sx, sy] = OBJETOS_INTERNOS16[nome];
  let desloca = 0;
  if (nome === 'saco') desloca = Math.round(Math.sin(t * 1.17) * 2);
  if (nome === 'arvore') desloca = Math.round(Math.sin(t * 1.35 + x * .013));
  g.drawImage(IMG['objetos-interno16'], sx, sy, 112, 96,
    Math.round(x - 56 + desloca), Math.round(y - 82), 112, 96);
  if (nome === 'monitor') {
    g.fillStyle = t % 1.3 > .65 ? '#bbd6c7' : '#6e9698';
    g.fillRect(Math.round(x + 3), Math.round(y - 32), 3, 1);
  } else if (nome === 'ventilador') {
    g.fillStyle = '#8ab3ad';
    for (let i = 0; i < 3; i++) {
      const a = 2.094 * i + t * 9;
      g.fillRect(Math.round(x - 1 + 7 * Math.cos(a)), Math.round(y - 33 + 7 * Math.sin(a)), 2, 2);
    }
  } else if (nome === 'chaleira') {
    for (let i = 0; i < 3; i++) {
      const v = (t * .5 + i * .35) % 1;
      g.fillStyle = `rgba(225,212,178,${.18 * (1 - v)})`;
      g.fillRect(Math.round(x - 5 + 4 * Math.sin(t + i)), Math.round(y - 30 - v * 20), 3, 2);
    }
  }
}

function montaInterior16(chave, x, y, d = 1, jogador = false, surpresa = false) {
  const setor = SETORES16[chave];
  const rotinas = PESSOAS_INTERIOR16[chave] || [];
  const ids = [...new Set([...rotinas.map(a => a.id), 'u16', ...(surpresa ? ['edgar16'] : [])])];
  cenario(setor.img, x, y - 8, .91);
  pedeImg([setor.img, 'objetos-interno16', 'relogio16', ...faseAmbiente16(ids)]);
  Som.mar(ACOES_AMBIENTE16[chave].oceano ? .28 : .022);
  Som.brisa(ACOES_AMBIENTE16[chave].oceano ? .37 : .05);
  const amb = { chave, setor, t: 0, proximo: 1.1, gente: [] };
  const escala = () => cena.cam.z;
  cena.mais = setor.obj.map(([n, px, py, prof]) => [py + prof, (g, ox) => {
    if (px - ox < -85 || px - ox > MW / escala() + 85) return;
    figuraInterior16(g, n, px - ox, py, amb.t);
  }]);
  cena.extra = (g, ox) => {
    // Cada luminária tem cor e posição próprias em vez de um filtro global.
    g.save();
    g.globalCompositeOperation = 'screen';
    for (const [x0,y0,rgb] of setor.lamp) {
      const x = x0 - ox, y = y0 + 33;
      if (x < -112 || x > MW / escala() + 112) continue;
      const r = 104, a = .15 + Math.sin(amb.t * 1.5 + x0) * .022;
      const luz = g.createRadialGradient(x, y - 12, 2, x, y, r);
      luz.addColorStop(0, `rgba(${rgb.join(',')},${a + .05})`);
      luz.addColorStop(.45, `rgba(${rgb.join(',')},${a})`);
      luz.addColorStop(1, `rgba(${rgb.join(',')},0)`);
      g.fillStyle = luz;
      g.fillRect(x - r, y - r, r * 2, r * 2);
    }
    g.restore();
  };
  cena.piso = (g, ox) => {
    g.fillStyle = 'rgba(15,22,24,.30)';
    for (const [n, x, y, prof] of setor.obj) {
      if (prof || x < ox - 80 || x > ox + MW / escala() + 80) continue;
      const [, , dx, dy, w] = OBJETOS_INTERNOS16[n];
      const px = Math.round(x - ox + dx), py = Math.round(y + dy);
      g.beginPath();
      g.ellipse(px, py, w * .49, Math.min(7, w * .105), 0, 0, Math.PI * 2);
      g.fill();
    }
    if (!ACOES_AMBIENTE16[chave].oceano) return;
    for (let i = 0; i < 33; i++) {
      const k = ((i * 97 - amb.t * (11 + i % 9)) % setor.w + setor.w) % setor.w;
      const y = 22 + (i * 31 % 26);
      g.fillStyle = i % 5 ? '#3f6476' : '#6b8c98';
      g.fillRect(Math.round(k - ox), y, 5 + i % 8, 1);
    }
  };
  for (const item of rotinas) amb.gente.push(pessoaInterior16(item));
  if (surpresa) amb.gente.push(pessoaInterior16({ id:'edgar16', x: 389, y: 229, d: 1, a: 'comendo' }));

  if (jogador) {
    HEROI = 'u16';
    J(x, y, d);
    if (bate(L, x, y)) {
      for (const [dx,dy] of [[0,20],[0,-20],[26,0],[-26,0],[0,39],[0,-39],[42,0],[-42,0]]) {
        if (bate(L,x+dx,y+dy)) continue;
        L.j.x = x + dx;
        L.j.y = y + dy;
        break;
      }
    }
    cena.calma = .8;
    L.cam12 = c => {
      c.ax = L.j.x + (L.j.mov ? L.j.ux * 11 : 0);
      c.ay = L.j.y + 3 + (L.j.mov ? L.j.uy * 8 : 0);
      c.az = .91;
    };
  }
  return amb;
}

function animaInterior16(amb, dt) {
  amb.t += dt;
  if (amb.t >= amb.proximo) {
    const {som: efeito, passo} = ACOES_AMBIENTE16[amb.chave];
    som(efeito, .67);
    amb.proximo = amb.t + passo;
  }
  for (const pessoa of amb.gente) animaPessoaInterior16(pessoa, dt);
}

function esperaInterior16(amb, segundos) {
  let t = 0;
  return { p(dt) { t += dt; animaInterior16(amb, dt); return t >= segundos; }, fim() {} };
}

function falaInterior16(amb, quem, texto, op) {
  const pedido = fala(quem?.e || null, texto, 'parado:0', op);
  return {
    ini: pedido.ini,
    p(dt) { animaInterior16(amb, dt); return pedido.p(dt); },
    fim: pedido.fim,
    get r() { return pedido.r; },
  };
}
