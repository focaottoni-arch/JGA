// O interior é um prédio só (mapas-interior.js): anda-se de uma sala para a outra passando pelas portas.
const ACOES_AMBIENTE16 = {
  docas: { som: 'marNoAlto16', passo: 5.2, oceano: 1 },
  passarela: { som: 'marNoAlto16', passo: 5.2, oceano: 1 },
  controle: { som: 'arquivoInterno16', passo: 6.4 },
  celas: { som: 'corredorInterno16', passo: 9 },
  celasb: { som: 'corredorInterno16', passo: 8 },
  celasc: { som: 'corredorInterno16', passo: 10 },
  celasd: { som: 'corredorInterno16', passo: 9 },
  refeitorio: { som: 'bandejaInterna16', passo: 4.6 },
  cozinha: { som: 'bandejaInterna16', passo: 3.8 },
  academia: { som: 'academiaInterna16', passo: 4.3 },
  galeria: { som: 'corredorInterno16', passo: 7 },
  patio: { som: 'marNoAlto16', passo: 5.7, oceano: 1 },
  biblioteca: { som: 'paginaInterna16', passo: 5.8 },
  enfermaria: { som: 'corredorInterno16', passo: 8 },
  laboratorio: { som: 'arquivoInterno16', passo: 7 },
  vigilancia: { som: 'arquivoInterno16', passo: 5 },
  isolamento: { som: 'corredorInterno16', passo: 11 },
  esgoto: { som: 'marNoAlto16', passo: 5, oceano: 1 },
};
// x, y e direção de quem retoma um save antigo em cada setor. Os nomes no fim são das plantas anteriores.
const CHEGADA16 = {
  docas: [804, 150, 0], controle: [804, 440, 0], celas: [527, 470, 0], celasb: [1081, 470, 0], galeria: [804, 620, 0], patio: [804, 930, 1],
  refeitorio: [440, 676, 3], cozinha: [440, 934, 3], academia: [440, 1174, 3],
  biblioteca: [1166, 666, 2], enfermaria: [1166, 876, 2], laboratorio: [1166, 1060, 2], vigilancia: [1166, 1248, 2], celasc: [527, 1450, 0], celasd: [1081, 1450, 0],
};
Object.assign(CHEGADA16, { administracao: CHEGADA16.controle, terraco: CHEGADA16.patio, entrada: CHEGADA16.docas });
// O mar se mexe fora do quebra-mar. Perto da muralha a espuma já está pintada no fundo.
const MAR_EM_VOLTA16 = [[0, 0, 1608, 86], [0, 86, 612, 118], [996, 86, 612, 118], [0, 204, 66, 1536], [1540, 204, 68, 1536], [66, 1668, 1474, 72]];
const TRANSPARENTES16 = new Set(['arvore', 'posto', 'varal', 'tabela', 'poste-quadra', 'poste', 'torre']);

const ORDEM_SETORES16 = ['patio', ...Object.keys(PREDIO16.salas).filter(k => k !== 'patio')];
const salaEm16 = (x, y) => ORDEM_SETORES16.find(k => {
  const [a, b, c, d] = PREDIO16.salas[k].r;
  return x >= a && x < c && y >= b && y < d;
});

function peca16(g, i, quadro, x, y, al = 1) {
  const p = PREDIO16.pecas[i], im = IMG.moveis16;
  if (!im) return;
  const [sx, sy, w, h, dx, dy] = p[quadro % p.length], oy = cena.cam.oy || 0;
  if (y + dy > oy + MH / cena.cam.z + 4 || y + dy + h < oy - 4) return;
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

// O pátio e o corredor em volta dividem a mesma luz; as docas e a passarela também.
const claro16 = (k, atual) => k === atual || (k === 'galeria' && atual === 'patio') || !!PREDIO16.salas[k].ceu;

function montaInterior16(x, y, d = 1, jogador = false) {
  cenario('predio16', x, y - 8, 1);
  const amb = { chave: salaEm16(x, y) || 'galeria', t: 0, proximo: 1.1, gente: [], foco: { x, y }, escuro: {}, imgs: '', espera: 0 };
  for (const k in PREDIO16.salas) amb.escuro[k] = claro16(k, amb.chave) ? 0 : 1;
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
      if (k === 'patio') continue;   // já está dentro do corredor
      const v = amb.escuro[k];
      if (v < .02) continue;
      const [a, b, c, e] = PREDIO16.salas[k].r;
      g.fillStyle = `rgba(9,11,28,${(.66 * v).toFixed(3)})`;
      g.fillRect(a - 1 - ox, b - 65, c - a + 2, e - b + 66);
    }
    pintaAr16(g, ox, amb);
  };
  for (const [sala, itens] of Object.entries(PESSOAS_INTERIOR16)) for (const item of itens) {
    if (item.se && !item.se()) continue;   // o Edgar só está na biblioteca depois das cinco pistas
    amb.gente.push(pessoaInterior16(item, sala));
  }

  if (jogador) devolveJogador16(amb, x, y, d);
  arrumaInterior16(amb, 0);
  Som.mar(ACOES_AMBIENTE16[amb.chave].oceano ? .28 : .022);
  Som.brisa(ACOES_AMBIENTE16[amb.chave].oceano ? .37 : .05);
  return amb;
}

// Coloca o jogador andando no prédio. Se o ponto estiver ocupado, usa o lugar livre mais perto.
function devolveJogador16(amb, x, y, d) {
  HEROI = 'u16';
  const mais = cena.mais;
  J(x, y, d);
  cena.mais = mais;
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

// Encostou na quina de uma porta: o 17 desliza para o vão em vez de parar no batente.
function contornaQuina16(dt) {
  const j = L.j, reto = Math.abs(C.dy) > Math.abs(C.dx), s = Math.sign(reto ? C.dy : C.dx);
  if (Math.hypot(C.dx, C.dy) < .4 || Math.min(Math.abs(C.dx), Math.abs(C.dy)) > .4) return;
  const livre = q => !(reto ? bate(L, j.x + q, j.y + s * 4) : bate(L, j.x + s * 4, j.y + q));
  if (livre(0)) return;
  for (const q of [3, -3, 6, -6, 9, -9, 12, -12]) if (livre(q)) {
    const passo = Math.sign(q) * Math.min(Math.abs(q), 70 * dt);
    if (reto && !bate(L, j.x + passo, j.y)) j.x += passo;
    if (!reto && !bate(L, j.x, j.y + passo)) j.y += passo;
    return;
  }
}

function facho16(g, ox, x, y, [a, b, c, d]) {
  x = Math.round(x); y = Math.round(y);
  g.save();
  g.beginPath();
  g.rect(a - ox, b, c - a, d - b);
  g.clip();
  g.globalCompositeOperation = 'lighter';
  for (const [r, al] of [[74, .045], [58, .045], [40, .05]]) {
    g.fillStyle = `rgba(214,226,235,${al})`;
    for (let i = -Math.round(r * .42); i < r * .42; i += 2) {
      const w = Math.round(r * Math.sqrt(Math.max(0, 1 - (i / (r * .42)) ** 2)) / 2) * 2;
      g.fillRect(x - w - ox, y + i, w * 2, 2);
    }
  }
  g.restore();
}

function pintaAr16(g, ox, amb) {
  const [a, b, c, e] = PREDIO16.salas[amb.chave].r, t = amb.t;
  if (PREDIO16.salas[amb.chave].ceu || amb.chave === 'patio' || amb.chave === 'galeria') {
    // Os fachos das torres varrem o pátio e as docas.
    facho16(g, ox, 804 + Math.sin(t * .31) * 190, 940 + Math.cos(t * .23) * 210, PREDIO16.salas.patio.r);
    facho16(g, ox, 804 + Math.sin(t * .27 + 2) * 420, 60 + Math.cos(t * .4) * 70, [0, 0, 1608, 214]);
    for (let i = 0; i < 10; i++) {   // sal e garoa fina no vento
      const v = (t * .35 + i / 10) % 1;
      g.fillStyle = `rgba(170,190,210,${(.28 * Math.sin(v * Math.PI)).toFixed(3)})`;
      g.fillRect(Math.round(a + ((i * 71 + v * 60) % (c - a)) - ox), Math.round(b + (i * 67) % (e - b) + v * 26), 2, 1);
    }
  } else {   // poeira na luz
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
    const alvo = claro16(k, amb.chave) ? 0 : 1, v = amb.escuro[k];
    amb.escuro[k] = v + cl(alvo - v, -dt * 3.2, dt * 3.2);
  }
  const quem = L?.j || amb.anda;
  for (const p of amb.portas) {
    const [a, b, c, d] = p.z;
    const perto = quem && (p.lado ? quem.x > a - 34 && quem.x < c + 34 && quem.y > b - 12 && quem.y < d + 12
      : quem.x > a - 10 && quem.x < c + 10 && quem.y > b - 30 && quem.y < d + 34);
    if (p.trava) continue;   // isolamento e esgoto continuam trancados
    if (!!perto !== p.aberta) { p.aberta = !!perto; som('portaInterna16', perto ? 1 : .6); }
    p.k = cl(p.k + (p.aberta ? 1 : -1) * dt * 20, 0, 6);
    const livre = p.k > 3;
    p.chapa.splice(0, 4, ...(livre ? [-9, -9, -9, -9] : p.s));
    p.folha[0] = p.lado && p.k < 3 ? d : p.y;
  }
  const c = cena.cam, vw = MW / c.z / 2 + 70, vh = MH / c.z / 2 + 90;
  const visto = a => Math.abs(a.x - c.x) < vw && Math.abs(a.y - c.y) < vh;
  cena.at = cena.at.filter(a => !a.ambiente).concat(amb.gente.filter(a => !a.oculto && visto(a)));
  if ((amb.espera -= dt) > 0) return;
  amb.espera = .4;
  const nomes = ['u16', ...amb.gente.filter(a => Math.abs(a.x - c.x) < vw + 60 && Math.abs(a.y - c.y) < vh + 40).map(a => a.e)];
  const lista = [...new Set(['predio16', 'moveis16', 'relogio16', ...nomes.map(id => SPRITES16[id].parado[0]), ...(amb.extras || [])])], junta = lista.join();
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
  for (const pessoa of amb.gente) if (pessoa !== menos) animaPessoaInterior16(pessoa, dt, amb);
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
