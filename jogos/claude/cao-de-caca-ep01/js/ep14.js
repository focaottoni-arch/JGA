// Temporada 2 · EP 01 — Introdução. A abertura para na direção arcade.
const ALVOS14 = [
  { id: 'troca', x: 106, y: 185, s: 'TROCAR', d: 1, dur: 1.22 },
  { id: 'direita', x: 242, y: 180, s: 'PEGAR', d: 1, dur: .54 },
  { id: 'esquerda', x: 306, y: 180, s: 'PEGAR', d: 1, dur: .54 },
  { id: 'katana', x: 373, y: 180, s: 'PEGAR', d: 1, dur: .77 },
  { id: 'porta', x: 603, y: 180, s: 'SAIR', d: 1, dur: .66 },
];
for (const [i, e] of ['l14casa', 'l14fantasma'].entries()) {
  F4[e] = { n: 'bustos14', r: 'bustos14r', b: 8 * i, fb: 39 * i, tr: 8 * i + 5, g: {}, d: 1 };
}

function bloco14(g, cor, x, y, w, h) {
  g.fillStyle = cor;
  g.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h));
}
function forma14(g, cor, pontos) {
  g.fillStyle = cor;
  g.beginPath();
  for (const [x, y] of pontos) g.lineTo(Math.round(x), Math.round(y));
  g.closePath();
  g.fill();
}

function pistola14(g, x, y, escala, vira = 1) {
  g.save(); g.translate(x, y); g.scale(vira * escala, escala);
  forma14(g, '#17151d', [[-18,-9],[15,-9],[18,-5],[17,1],[3,3],[-1,15],[-13,15],[-12,3],[-18,1]]);
  bloco14(g, '#9b7131', -17, -7, 32, 8);
  bloco14(g, '#dbc07c', -16, -7, 31, 3);
  bloco14(g, '#f3d595', -14, -7, 22, 1);
  forma14(g, '#514038', [[-12,1],[0,1],[-4,13],[-12,13]]);
  bloco14(g, '#85623f', -10, 3, 5, 7);
  bloco14(g, '#e2be70', 13, -6, 4, 5);
  g.restore();
}

function katana14(g, x, y, escala) {
  g.save(); g.translate(x, y); g.scale(escala, escala);
  forma14(g, '#101018', [[-58,5],[-34,-3],[41,-7],[57,-12],[54,-4],[42,1],[-29,6],[-56,10]]);
  forma14(g, '#92939a', [[-31,0],[40,-5],[55,-9],[50,-4],[38,0],[-31,5]]);
  forma14(g, '#d9dce0', [[-29,0],[42,-5],[53,-8],[37,-3],[-29,2]]);
  forma14(g, '#3f393f', [[-56,5],[-32,0],[-31,5],[-55,9]]);
  for (let i = 0; i < 5; i++) bloco14(g, '#716967', -53 + 4 * i, 5 - i * .8, 2, 3);
  bloco14(g, '#746655', -34, -3, 4, 11);
  g.restore();
}

function itensParede14(g, tirou) {
  if (!tirou.direita) pistola14(g, 63, 54, 1.12);
  if (!tirou.esquerda) pistola14(g, 188, 53, 1.12, -1);
  if (!tirou.katana) katana14(g, 131, 132, 1.9);
}

function ilumina14(g, x, y, raio, cor, a) {
  const luz = g.createRadialGradient(x, y, 0, x, y, raio);
  luz.addColorStop(0, 'rgba(' + cor + ',' + a + ')');
  luz.addColorStop(1, 'rgba(' + cor + ',0)');
  g.fillStyle = luz; g.fillRect(x - raio, y - raio, raio * 2, raio * 2);
}

function quarto14(tirou = {}, estado = {}) {
  cenario('sala14', 350, 246, 1);
  cena.piso = (g, ox, dt) => {
    const [px, py, pw, ph] = PAREDE14;
    g.save(); g.translate(px - ox, py); g.scale(pw / 538, ph / 192);
    g.drawImage(IMG.painel14, 0, 0); itensParede14(g, tirou); g.restore();
    const armario = 63 - ox, folha = 37 - 29 * (estado.armario || 0);
    if (estado.armario > .2 && !tirou.troca) {
      forma14(g, '#302f33', [[armario+38,62],[armario+30,68],[armario+24,91],
        [armario+32,94],[armario+35,81],[armario+35,108],[armario+55,108],
        [armario+55,81],[armario+58,94],[armario+66,91],[armario+60,68],[armario+52,62]]);
      bloco14(g, '#4c494c', armario + 44, 64, 1, 42);
      bloco14(g, '#635960', armario + 41, 56, 7, 2);
    }
    bloco14(g, '#51404a', armario + 6, 44, folha, 83);
    bloco14(g, '#51404a', armario + 78 - folha, 44, folha, 83);
    bloco14(g, '#746070', armario + folha + 1, 81, 2, 12);
    bloco14(g, '#746070', armario + 81 - folha, 81, 2, 12);
    if (estado.abriu) {
      bloco14(g, '#211b25', 575 - ox, 45, 13, 84);
      forma14(g, 'rgba(116,140,177,.22)', [[580-ox,130],[619-ox,130],[661-ox,239],[544-ox,237]]);
    } else {
      bloco14(g, '#36323d', 576 - ox, 45, 53, 85);
      bloco14(g, '#514652', 580 - ox, 46, 2, 82);
      bloco14(g, '#8f7767', 618 - ox, 94, 5, 2);
    }
    ilumina14(g, px + 125 - ox, 122, 153, '238,169,110', .16);
    ilumina14(g, 535 - ox, 90, 123, '95,135,192', .15 + Math.sin(tempo * 1.3) * .013);
  };
}

function detalhe14(sx, sy, sw, sh) {
  let t = 0;
  return dt => {
    t += dt;
    const k = Math.min(VW / sw, VH / sh) * (1.04 + Math.min(3, t) * .033);
    bloco14(cx, '#100e16', 0, 0, VW, VH);
    cx.save();
    cx.translate(VW / 2, VH / 2);
    cx.scale(k, k);
    cx.translate(-sx - sw / 2, -sy - sh / 2);
    cx.beginPath(); cx.rect(sx - 9, sy - 9, sw + 18, sh + 18); cx.clip();
    cx.drawImage(IMG.painel14, 0, 0);
    itensParede14(cx, {});
    ilumina14(cx, sx + sw * .45, sy + sh * .36, sw * .76, '233,177,124', .13);
    cx.restore();
    veu6();
  };
}

function* parede14() {
  Som.musica(null);
  quarto14();
  const a = ator('l14casa', 342, 203, 1, { an: 'olha', sem: 1 });
  corta(346, 159, .96);
  cam(344, 154, 1.10, .53);
  yield abre(.85);
  yield 2.25;
  cena.tela = detalhe14(10, 17, 220, 155);
  yield 2.35;
  cena.tela = detalhe14(260, 24, 247, 142);
  yield 2.15;
  const rosto = pessoa('l14casa', { v: .5, vira: .5, olho: 'lado', sobr: 'calma' });
  cena.tela = plano('sala14', [[rosto, .56, 3.60, 3.96, 155]], { quente: true, dur: 3.5, fq: .63, po: 0 });
  yield 1.35;
  rosto.olho = 'meio';
  rosto.sobr = 'franze';
  yield 1.55;
  cena.tela = null;
  a.an = 'pensa';
  corta(348, 152, 1.8);
  yield .80;
  yield some2(.39);
  TJ = null;
}

function cafe14(q, t, gole) {
  const p = poseGente(q), x = p.hx + 94 + q.v * -3, y = p.hy + 53;
  cx.save();
  cx.lineCap = 'round';
  cx.strokeStyle = '#825a56'; cx.lineWidth = 2.4;
  for (const d of [-1, 1]) {
    const a = x + d * 10;
    cx.beginPath(); cx.moveTo(a - 5, y + 6); cx.lineTo(a, y + 8); cx.lineTo(a + 4, y + 7); cx.stroke();
  }
  cx.strokeStyle = '#352a2c'; cx.lineWidth = 2.6;
  cx.beginPath(); cx.moveTo(x - 12, y - 23); cx.lineTo(x - 7, y - 31); cx.lineTo(x - 10, y - 34); cx.stroke();
  cx.beginPath(); cx.moveTo(x + 11, y - 25); cx.lineTo(x + 16, y - 23); cx.lineTo(x + 19, y - 26); cx.stroke();
  cx.restore();
  forma14(cx, '#242937', [[x-40,y+54],[x-30,y+49],[x-35,y+55],[x-22,y+59],[x-30,y+61]]);
  forma14(cx, '#252a36', [[x+28,y+36],[x+35,y+42],[x+24,y+47],[x+30,y+51],[x+20,y+51]]);
  const mx = x + 23 - gole * 20, my = y + 64 - gole * 38;
  forma14(cx, '#191b25', [[x+37,y+43],[x+48,y+57],[x+36,y+79],[mx+4,my+10],[mx-1,my+4],[x+32,y+63]]);
  forma14(cx, '#414852', [[x+38,y+48],[x+43,y+55],[x+34,y+72],[mx+6,my+9],[mx+1,my+5],[x+34,y+62]]);
  bloco14(cx, '#bf9779', mx + 5, my + 1, 9, 9);
  bloco14(cx, '#473f47', mx - 12, my - 4, 23, 20);
  bloco14(cx, '#9b979a', mx - 11, my - 4, 20, 16);
  bloco14(cx, '#dfd2c9', mx - 10, my - 4, 18, 3);
  bloco14(cx, '#322127', mx - 8, my - 3, 15, 2);
  bloco14(cx, '#bab1ad', mx + 8, my + 1, 6, 5);
  for (let i = 0; i < 3; i++) {
    const k = (t * .50 + i / 3) % 1;
    bloco14(cx, 'rgba(201,188,178,' + ((1 - k) * .32) + ')',
      mx - 6 + i * 4 + Math.sin(t * 2 + i) * 1.6, my - 7 - k * 18, 2, 4);
  }
}

function* detetive14() {
  cenario(null);
  Som.musica(null);
  const q = pessoa('det', { olho: 'meio', sobr: 'franze', vira: .5, v: .5, sobe: -.9 });
  let t = 0, gole = 0;
  q.por = () => cafe14(q, t, gole);
  const geral = plano('fundorec', [[q, .51, 2.15, 2.62, 124]], { dur: 6.6, luz: .25, po: 0 });
  cena.tela = dt => { t += dt; geral(dt); };
  yield abre(.62);
  yield .75;
  yield move(1.22, k => { gole = k; q.sobe = -.86 + k * .39; });
  q.olho = 'fecha';
  yield .42;
  yield move(1.42, k => { gole = 1 - k; q.sobe = -.47 - k * .49; });
  q.olho = 'meio';
  yield 1.12;
  const perto = plano('fundorec', [[q, .51, 3.25, 3.47, 135]], { dur: 3.2, luz: .26, po: 0 });
  cena.tela = dt => { t += dt; perto(dt); };
  yield .85;
  yield naTV(q, '17...', { olho: 'meio', sobr: 'franze', vol: .55 });
  yield 1.1;
  yield some2(.38);
  TJ = null;
}

function painelPreparo14(feito, ocupado) {
  const margem = 16, larg = Math.min(VW - 32, 385), itens = ['Traje', 'Pistolas', 'Katana'];
  const estados = [feito.troca ? 'OK' : '—', Number(!!feito.direita) + Number(!!feito.esquerda) + '/2',
    feito.katana ? 'OK' : '—'];
  caixa(margem, 13, larg, 49, '#26242d', { a: .92 });
  txt('PREPARAÇÃO', margem + 10, 25, { t: 17, c: '#e1c0aa' });
  for (const [i, item] of itens.entries()) {
    txt(item + '  ' + estados[i], margem + 10 + (larg - 20) * i / 3, 46, { t: 16, c: '#e4dcdf' });
  }
  if (ocupado) return;
  const texto = !feito.troca ? 'Interaja com o guarda-roupa' :
    !feito.direita || !feito.esquerda ? 'Recolha as duas pistolas na parede' :
    !feito.katana ? 'Recolha a katana na parede' : 'Vá até a porta';
  txt(texto, VW / 2, VH - 16, { t: 17, a: 'center', c: '#e1c0aa' });
}

function* preparo14() {
  const feito = {}, estado = { armario: 0, abriu: false };
  quarto14(feito, estado);
  const j = J(343, 215, 1);
  L.cam12 = c => {
    c.ax = j.x;
    c.ay = j.y - 36;
    c.az = .96;
  };
  let acao = null, ativa = null;
  j.desenha = (g, ox) => {
    sombra(g, j.x - ox, j.y, 10);
    const quadro = j.mov > 8 ? passoP(j.an, 8) : 'id';
    boneco(g, feito.troca ? 'l14fantasma' : 'l14casa', j.dir, ativa || quadro, j.x - ox, j.y);
    return true;
  };
  cena.frente = () => painelPreparo14(feito, acao);
  ROT.semPular = 1;
  yield abre(.4);
  MODO = 'anda';
  yield jogando(dt => {
    if (acao) {
      const a = acao.alvo, k = Math.min(1, (acao.t += dt) / a.dur);
      j.x = acao.x; j.y = acao.y; j.dir = a.d;
      j.mov = 0;
      ativa = a.id + Math.min(4, Math.floor(k * 5));
      if (a.id === 'troca') estado.armario = Math.max(0, 1 - Math.abs(k * 2 - 1));
      if (k >= .57 && !feito[a.id]) {
        feito[a.id] = true;
        if (a.id === 'porta') estado.abriu = true;
        som(a.id === 'troca' ? 'tecido' : a.id === 'porta' ? 'porta' : 'metal', .82);
      }
      if (k < 1) return false;
      ativa = acao = null;
      if (a.id === 'porta') return true;
    }
    const alvos = ALVOS14.filter((a, i) => !feito[a.id] &&
      (i === 0 || (feito.troca && (i < 4 || feito.direita && feito.esquerda && feito.katana))));
    const perto = alvos.find(a => Math.hypot(j.x - a.x, j.y - a.y) < 31);
    const guia = perto || alvos[0];
    cena.seta = guia && { x: guia.x, y: guia.y - 36 };
    cena.acao = perto ? { s: perto.s, f: () => {
      acao = { alvo: perto, x: j.x, y: j.y, t: 0 };
      cena.acao = cena.seta = null;
    } } : null;
    if (!perto) C.ok = 0;
    return false;
  });
  MODO = 'cut';
  cena.frente = null;
  const sai = jAtor();
  sai.e = 'l14fantasma';
  yield vai(sai, 602, 137, 68);
  yield some2(.36);
}

function noiteRua14(g, w, h) {
  bloco14(g, '#121827', 0, 0, w, h);
  for (let i = 0; i < 26; i++) {
    const x = i * w / 24, altura = 10 + (i * 43 % 37);
    bloco14(g, i % 2 ? '#192031' : '#1e2638', x, 69 - altura, w / 22, altura);
    for (let j = 0; j < 4; j++) if ((i + j * 3) % 5 < 2) {
      bloco14(g, '#61616a', x + 3, 63 - j * 5, 2, 2);
    }
  }
}

function cabine14() {
  let t = 0;
  const q = pessoa('l14fantasma', { olho: 'firme', v: .5, vira: .5 });
  return dt => {
    t += dt;
    noiteRua14(cx, VW, VH);
    for (let i = 0; i < 12; i++) {
      const x = (i * 89 + t * (65 + i % 3 * 18)) % (VW + 82) - 41;
      bloco14(cx, i % 2 ? '#403c48' : '#595052', x, 76 + i % 3 * 12, 39, 3);
    }
    forma14(cx, '#090a12', [[0,0],[VW,0],[VW,43],[VW*.82,38],[VW*.85,242],[VW,272],
      [VW,360],[0,360],[0,252],[VW*.16,219],[VW*.21,36],[0,62]]);
    bloco14(cx, '#242834', VW * .75, 104, VW * .20, 103);
    animaGente(q, dt);
    cx.save();
    cx.translate(VW * .40, 450);
    cx.scale(2.68, 2.68);
    corpoGente(q);
    cx.restore();
    forma14(cx, '#20242f', [[0,283],[VW*.28,269],[VW*.63,277],[VW,231],[VW,360],[0,360]]);
    forma14(cx, '#343947', [[VW*.27,296],[VW*.45,280],[VW*.59,291],[VW*.65,307],[VW*.31,310]]);
    cx.strokeStyle = '#080912'; cx.lineWidth = 13; cx.beginPath();
    cx.ellipse(VW * .43, 290, 59, 37, -.14, 0, Math.PI * 2); cx.stroke();
    bloco14(cx, '#303030', VW * .43 - 55, 268, 16, 13);
    bloco14(cx, '#303030', VW * .43 + 41, 268, 16, 13);
    ilumina14(cx, VW * .61, 187, 134, '106,129,166', .21);
    veu6();
  };
}

function carroRua14(x, y, k, cor, inclina, jogador) {
  const [carro, luz] = cor;
  cx.save(); cx.translate(Math.round(x), Math.round(y)); cx.rotate(inclina);
  cx.scale(k, k);
  bloco14(cx, '#101019', -27, -33, 54, 46);
  bloco14(cx, '#11121a', -27, -34, 7, 16);
  bloco14(cx, '#11121a', 20, -34, 7, 16);
  forma14(cx, carro, [[-25,-11],[-19,-46],[-12,-57],[12,-57],[19,-46],[25,-11],
    [25,7],[17,12],[-17,12],[-25,7]]);
  forma14(cx, luz, [[-18,-41],[-12,-55],[12,-55],[17,-41],[15,-37],[-14,-37]]);
  forma14(cx, '#161d2b', [[-15,-41],[-11,-51],[11,-51],[15,-41],[12,-37],[-12,-37]]);
  forma14(cx, '#252c39', [[-15,-31],[15,-31],[17,-14],[-17,-14]]);
  bloco14(cx, luz, -23, -12, 46, 3);
  bloco14(cx, '#1a1e29', -22, 2, 44, 6);
  bloco14(cx, '#b9354c', -22, -6, 10, 4);
  bloco14(cx, '#b9354c', 12, -6, 10, 4);
  bloco14(cx, '#ff7983', -20, -6, 5, 1);
  bloco14(cx, '#ff7983', 15, -6, 5, 1);
  bloco14(cx, jogador ? '#c2b6a1' : '#787b80', -5, 4, 10, 3);
  cx.restore();
}

function rua14(p) {
  const centro = VW * .50, horizonte = 67, comprimento = VH - horizonte + 14;
  const meia = Math.min(270, VW * .40), largura = z => meia * (.095 + z * .905);
  const y = z => horizonte + comprimento * z;
  const corCarros = [['#5b5567','#91828b'],['#69404a','#a06a69'],['#364957','#748997'],
    ['#5d514a','#a18e79'],['#4e5756','#8a9490']];
  noiteRua14(cx, VW, VH);
  // Fachadas em profundidade. A mesma distância movimenta fachada, postes e asfalto.
  for (let i = 0; i < 6; i++) for (const d of [-1, 1]) {
    const z = i * .22 + p.viagem % .22;
    const bloco = i - Math.floor(p.viagem / .22), alto = (bloco * 7 % 5 + 5) % 5;
    const x = centro + d * (largura(z) + 41 * z + 12);
    const w = 26 + 127 * z, h = 28 + (82 + alto * 18) * z;
    const esquerda = d < 0 ? x - w : x, topo = y(z) - h;
    forma14(cx, d > 0 ? '#282b3a' : '#252638', [[esquerda,topo],[esquerda+w,topo+5],
      [esquerda+w,y(z)+13],[esquerda,y(z)]]);
    bloco14(cx, '#363444', esquerda + (d > 0 ? 2 : w - 6), topo + 3, 4, h - 2);
    for (let fila = 0; fila < 4; fila++) for (let col = 0; col < 4; col++) {
      if ((bloco * 7 + fila * 4 + col * 8 + d) % 5 === 0) {
        bloco14(cx, '#82746f', esquerda + (col + .61) * w / 4.5, topo + 7 + fila * h / 5, 3 + z * 6, 2 + z * 4);
      }
    }
  }
  forma14(cx, '#282932', [[centro-largura(0),horizonte],[centro+largura(0),horizonte],
    [centro+largura(1.06),VH],[centro-largura(1.06),VH]]);
  const fase = p.viagem % .13;
  for (let i = 0; i < 9; i++) {
    const z = i * .13 + fase, f = z + .069;
    for (const d of [-1, 1]) {
      const x0 = centro + d * largura(z), x1 = centro + d * largura(f);
      forma14(cx, i % 2 ? '#3b3744' : '#4b4956', [[x0,y(z)],[x1,y(f)],
        [x1+d*(7+f*19),y(f)],[x0+d*(7+z*19),y(z)]]);
      forma14(cx, '#b3a997', [[centro+d*largura(z)/3,y(z)],[centro+d*largura(f)/3,y(f)],
        [centro+d*largura(f)/3+1+f*2,y(f)],[centro+d*largura(z)/3+1+z*2,y(z)]]);
    }
  }
  for (const d of [-1, 1]) for (let i = 0; i < 5; i++) {
    const z = i * .245 + p.viagem % .245, x = centro + d * (largura(z) + 12 + z * 24);
    bloco14(cx, '#4a4855', x, y(z) - 70 * z, 2 + 4 * z, 70 * z);
    bloco14(cx, '#b5a9a2', x - 5 * z, y(z) - 70 * z, 13 * z, 3 * z);
    if (z > .26) ilumina14(cx, x, y(z) - 65 * z, 42 * z, '157,145,177', .10);
  }
  const carros = [...p.carros, { faixa: p.x, z: PISTA14.jogador, jogador: true }]
    .sort((a, b) => a.z - b.z);
  for (const c of carros) {
    const z = c.z, x = centro + c.faixa * largura(z) * 2 / 3, k = .14 + .83 * z;
    const carro = c.jogador ? ['#292a33','#626470'] : corCarros[c.cor];
    carroRua14(x, y(z), k, carro, c.jogador ? (p.faixa - p.x) * .11 : 0, c.jogador);
  }
}

function setaPista14(x, lado, p) {
  const y = VH - 80, id = lado < 0 ? 'esq14' : 'dir14';
  const toque = area(x, y, 82, 62, () => { faixa14(p, lado); som('menu', .72); }, id);
  caixa(x, y, 82, 62, '#353644', { press: toque ? 2 : 0 });
  const m = x + 41, v = y + 31;
  forma14(cx, '#e0d9e4', [[m+lado*12,v],[m-lado*7,v-12],[m-lado*7,v+12]]);
}

function hudDirecao14(p, sai) {
  caixa(14, 12, 161, 51, '#22222f', { a: .91 });
  txt('PONTOS  ' + Math.floor(p.pontos), 25, 29, { t: 22 });
  txt('Ultrapassagens  ' + p.ultrapassagens, 25, 49, { t: 15, c: '#bbb5c2' });
  bot(VW - 102, 14, 88, 38, 'MENU', sai, { t: 18, id: 'menu14' });
  setaPista14(20, -1, p);
  setaPista14(VW - 102, 1, p);
  if (p.aviso) txt('COLISÃO  −90', VW / 2, 26, { t: 22, a: 'center', c: '#ff939c' });
  else if (p.tempo < 4.5) txt('Mude de faixa para desviar dos carros', VW / 2, 74,
    { t: 19, a: 'center', c: '#e0d7d8', w: VW - 34 });
}

function* dirigindo14() {
  cenario(null);
  ROT.semPular = 1;
  cena.tela = cabine14();
  yield abre(.52);
  yield 1.65;
  yield some2(.22);
  const p = novaDirecao14();
  let anterior = 0, sair = false;
  MODO = 'direcao14';
  cena.tela = () => rua14(p);
  yield abre(.29);
  cena.frente = () => hudDirecao14(p, () => { sair = true; });
  yield jogando(dt => {
    const lado = Math.sign(C.dx);
    if (lado && lado !== anterior) faixa14(p, lado);
    anterior = lado;
    if (passoDirecao14(p, dt)) som('pancada', .88);
    return sair;
  });
  paraMenu();
}
