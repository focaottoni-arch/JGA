// O interior é um prédio só (mapas-interior.js): anda-se de uma sala para a outra passando pelas portas.
const ACOES_AMBIENTE16 = {
  entrada: { som: 'marNoAlto16', passo: 6, oceano: 1 },
  galeria: { som: 'corredorInterno16', passo: 7 },
  celas: { som: 'corredorInterno16', passo: 9 },
  refeitorio: { som: 'bandejaInterna16', passo: 4.6 },
  biblioteca: { som: 'paginaInterna16', passo: 5.8 },
  academia: { som: 'academiaInterna16', passo: 4.3 },
  terraco: { som: 'marNoAlto16', passo: 5.7, oceano: 1 },
  patio: { som: 'marNoAlto16', passo: 5.7, oceano: 1 },
  administracao: { som: 'arquivoInterno16', passo: 6.4 },
};
// x, y e direção de quem retoma um save antigo em cada setor.
const CHEGADA16 = {
  galeria: [450, 478, 1], celas: [402, 238, 1], biblioteca: [816, 238, 1], administracao: [608, 238, 1],
  refeitorio: [328, 458, 3], patio: [632, 465, 2], terraco: [890, 458, 2], academia: [430, 636, 0], entrada: [690, 636, 0],
};
const MAR_EM_VOLTA16 = [[0, 592, 96, 268], [96, 816, 388, 44], [484, 784, 364, 76], [848, 698, 388, 162], [1097, 0, 139, 260]];
const TRANSPARENTES16 = new Set(['arvore', 'posto', 'varal']);

const ORDEM_SETORES16 = ['patio', ...Object.keys(PREDIO16.salas).filter(k => k !== 'patio')];
const salaEm16 = (x, y) => ORDEM_SETORES16.find(k => {
  const [a, b, c, d] = PREDIO16.salas[k].r;
  return x >= a && x < c && y >= b && y < d;
});

function peca16(g, i, quadro, x, y, al = 1) {
  const p = PREDIO16.pecas[i], im = IMG.moveis16;
  if (!im) return;
  const [sx, sy, w, h, dx, dy] = p[quadro % p.length];
  if (x + dx > MW / cena.cam.z + 4 || x + dx + w < -4) return;
  const X = Math.round(x + dx), Y = Math.round(y + dy), copa = al < 1 ? Math.round(h * .56) : 0;
  if (copa) {   // só a parte de cima fica transparente
    g.globalAlpha = al;
    g.drawImage(im, sx, sy, w, copa, X, Y, w, copa);
    g.globalAlpha = 1;
  }
  g.drawImage(im, sx, sy + copa, w, h - copa, X, Y + copa, w, h - copa);
}

function pintaMar16(g, ox, t) {
  const im = IMG.moveis16, oy = cena.cam.oy, vw = MW / cena.cam.z, vh = MH / cena.cam.z;
  if (!im) return;
  const q = PREDIO16.pecas[PREDIO16.mar], [sx, sy, w, h] = q[Math.floor(t * 4) % q.length];
  for (const [x, y, lw, lh] of MAR_EM_VOLTA16) {
    for (let Y = y; Y < y + lh; Y += h) {
      if (Y > oy + vh || Y + h < oy) continue;
      for (let X = x; X < x + lw; X += w) {
        if (X > ox + vw || X + w < ox) continue;
        const a = Math.min(w, x + lw - X), b = Math.min(h, y + lh - Y);
        g.drawImage(im, sx, sy, a, b, X - ox, Y, a, b);
      }
    }
  }
}

function montaInterior16(x, y, d = 1, jogador = false) {
  cenario('predio16', x, y - 8, 1);
  const amb = { chave: salaEm16(x, y) || 'galeria', t: 0, proximo: 1.1, gente: [], foco: { x, y }, escuro: {}, imgs: '', espera: 0 };
  for (const k in PREDIO16.salas) amb.escuro[k] = k === amb.chave || (k === 'galeria' && amb.chave === 'patio') ? 0 : 1;
  amb.portas = PREDIO16.portas.map(p => ({ ...p, k: 0, aberta: false, chapa: [...p.s] }));
  const quadro = m => Math.floor(amb.t * m[4] + m[5]);
  const some = new Map();
  cena.mais = PREDIO16.moveis.map(m => [m[2] + m[3], (g, ox) => {
    let al = 1;
    if (TRANSPARENTES16.has(m[6])) {   // copa e varal ficam transparentes quando alguém passa atrás
      const [, , w, h, dx, dy] = PREDIO16.pecas[m[0]][0], f = L?.j || amb.foco;
      const atras = f.y < m[2] - 6 && f.y > m[2] + dy + 4 && f.x > m[1] + dx - 4 && f.x < m[1] + dx + w + 4 && f.y - 46 < m[2] + dy + h * .62;
      al = some.get(m) ?? 1;
      al += ((atras ? .42 : 1) - al) * .14;
      if (al > .99) al = 1;
      some.set(m, al);
    }
    peca16(g, m[0], quadro(m), m[1] - ox, m[2], al);
  }]);
  for (const p of amb.portas) {
    const folha = [p.y, (g, ox) => peca16(g, p.q, Math.round(p.k), p.x - ox, p.y)];
    p.folha = folha;
    cena.mais.push(folha);
    if (p.v != null) cena.mais.push([p.y + 1, (g, ox) => peca16(g, p.v, 0, p.x - ox, p.y)]);
  }
  cena.piso = (g, ox) => pintaMar16(g, ox, amb.t);
  cena.extra = (g, ox) => {
    // As outras salas ficam na penumbra e acendem quando a porta é atravessada.
    for (const k in PREDIO16.salas) {
      // O pátio e o corredor em volta compartilham luz e circulação.
      if (k === 'patio') continue;
      const v = amb.escuro[k];
      if (v < .02) continue;
      const [a, b, c, e] = PREDIO16.salas[k].r;
      g.fillStyle = `rgba(9,11,28,${(.66 * v).toFixed(3)})`;
      g.fillRect(a - 1 - ox, b - 65, c - a + 2, e - b + 66);
    }
    pintaAr16(g, ox, amb);
  };
  for (const [sala, itens] of Object.entries(PESSOAS_INTERIOR16)) for (const item of itens) amb.gente.push(pessoaInterior16(item, sala));

  if (jogador) {
    HEROI = 'u16';
    J(x, y, d);
    for (const p of amb.portas) L.sol.push(p.chapa);
    if (bate(L, x, y)) {
      busca: for (let r = 8; r < 120; r += 8) for (let i = 0; i < 16; i++) {
        const X = x + Math.cos(i * Math.PI / 8) * r, Y = y + Math.sin(i * Math.PI / 8) * r;
        if (!salaEm16(X, Y) || bate(L, X, Y)) continue;
        L.j.x = X; L.j.y = Y;
        break busca;
      }
    }
    cena.calma = .8;
    L.cam12 = c => {
      c.ax = L.j.x + (L.j.mov ? L.j.ux * 14 : 0);
      c.ay = L.j.y + 3 + (L.j.mov ? L.j.uy * 10 : 0);
      c.az = 1;
    };
  }
  arrumaInterior16(amb, 0);
  Som.mar(ACOES_AMBIENTE16[amb.chave].oceano ? .28 : .022);
  Som.brisa(ACOES_AMBIENTE16[amb.chave].oceano ? .37 : .05);
  return amb;
}

function pintaAr16(g, ox, amb) {
  const [a, b, c, e] = PREDIO16.salas[amb.chave].r, t = amb.t;
  if (amb.chave === 'patio') {   // vaga-lumes
    for (let i = 0; i < 9; i++) {
      const v = Math.sin(t * 1.7 + i * 2.1);
      if (v < 0) continue;
      const x = a + (i * 83 + 40 + Math.sin(t * .4 + i) * 22) % (c - a), y = b + (i * 61 + 30 + Math.cos(t * .5 + i * 2) * 14) % (e - b);
      g.fillStyle = v > .6 ? '#f4eea0' : '#93a35a';
      g.fillRect(Math.round(x - ox), Math.round(y - 14), v > .6 ? 2 : 1, 1);
    }
  } else if (amb.chave !== 'entrada') {   // poeira na luz
    for (let i = 0; i < 12; i++) {
      const v = (t * .06 + i / 12) % 1;
      g.fillStyle = `rgba(255,240,205,${(.34 * Math.sin(v * Math.PI)).toFixed(3)})`;
      g.fillRect(Math.round(a + (i * 97) % (c - a) + Math.sin(t * .5 + i) * 9 - ox), Math.round(b + (i * 47) % (e - b) - 34 + v * 30), 1, 1);
    }
  }
}

// Sala atual, penumbra, portas, quem está perto e as folhas de imagem que precisam ficar abertas.
function arrumaInterior16(amb, dt) {
  const f = L?.j || amb.foco, sala = salaEm16(f.x, f.y);
  if (sala && sala !== amb.chave) {
    amb.chave = sala;
    amb.proximo = amb.t + 1.2;
    Som.mar(ACOES_AMBIENTE16[sala].oceano ? .28 : .022);
    Som.brisa(ACOES_AMBIENTE16[sala].oceano ? .37 : .05);
  }
  for (const k in amb.escuro) {
    const alvo = k === amb.chave || (k === 'galeria' && amb.chave === 'patio') ? 0 : 1, v = amb.escuro[k];
    amb.escuro[k] = v + cl(alvo - v, -dt * 3.2, dt * 3.2);
  }
  const quem = L?.j || amb.anda;
  for (const p of amb.portas) {
    const [a, b, c, d] = p.z;
    const perto = quem && (p.lado ? quem.x > a - 34 && quem.x < c + 34 && quem.y > b - 12 && quem.y < d + 12
      : quem.x > a - 10 && quem.x < c + 10 && quem.y > b - 30 && quem.y < d + 34);
    if (!!perto !== p.aberta) { p.aberta = !!perto; som('portaInterna16', perto ? 1 : .6); }
    p.k = cl(p.k + (p.aberta ? 1 : -1) * dt * 20, 0, 6);
    const livre = p.k > 3;
    p.chapa.splice(0, 4, ...(livre ? [-9, -9, -9, -9] : p.s));
    p.folha[0] = p.lado && p.k < 3 ? d : p.y;
  }
  const c = cena.cam, vw = MW / c.z / 2 + 70, vh = MH / c.z / 2 + 90;
  const visto = a => Math.abs(a.x - c.x) < vw && Math.abs(a.y - c.y) < vh;
  cena.at = cena.at.filter(a => !a.ambiente).concat(amb.gente.filter(visto));
  if ((amb.espera -= dt) > 0) return;
  amb.espera = .4;
  const nomes = ['u16', ...amb.gente.filter(a => Math.abs(a.x - c.x) < vw + 150 && Math.abs(a.y - c.y) < vh + 110).map(a => a.e)];
  const lista = [...new Set(['predio16', 'moveis16', 'relogio16', ...nomes.map(id => ELENCO_INTERNO16[id].parado[0])])], junta = lista.join();
  if (junta !== amb.imgs) { amb.imgs = junta; pedeImg(lista); }
}

function animaInterior16(amb, dt, menos) {
  amb.t += dt;
  arrumaInterior16(amb, dt);
  if (amb.t >= amb.proximo) {
    const { som: efeito, passo } = ACOES_AMBIENTE16[amb.chave];
    som(efeito, .67);
    amb.proximo = amb.t + passo;
  }
  for (const pessoa of amb.gente) if (pessoa !== menos) animaPessoaInterior16(pessoa, dt);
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
