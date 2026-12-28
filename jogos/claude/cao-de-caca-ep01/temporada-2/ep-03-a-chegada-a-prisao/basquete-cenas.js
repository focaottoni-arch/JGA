// O encontro na quadra, a lembrança do treino na CCA, a cesta decisiva e o que vem depois.
const FUNDOS_CCA = ['treino-futebol16', 'treino-piscina16', 'treino-tenis16', 'treino-quadra16', 'aro-treino16', '17-treino16', 'instrutor-treino16', 'agentes-treino16', 'bola16'];

function painelCCA16(nome, desloca = 0, zoom = 2) {
  const im = IMG[nome], w = 480 * zoom, h = 180 * zoom, x = Math.round((VW - w) / 2 - desloca * zoom), y = VH - h;
  cx.imageSmoothingEnabled = false;
  cx.drawImage(im, x, y, w, h);
  return (px, py) => [x + px * zoom, y + py * zoom];
}
// Lembrança: tom frio, bordas escuras e uma listra leve de fita.
function lembranca16(t, k = 1) {
  cx.fillStyle = 'rgba(28,38,66,.2)';
  cx.fillRect(0, 0, VW, VH);
  const g = cx.createRadialGradient(VW / 2, VH / 2, VH * .35, VW / 2, VH / 2, VW * .62);
  g.addColorStop(0, 'rgba(8,8,18,0)');
  g.addColorStop(1, 'rgba(8,8,18,.82)');
  cx.fillStyle = g;
  cx.fillRect(0, 0, VW, VH);
  cx.fillStyle = 'rgba(200,215,235,.05)';
  for (let y = (t * 26) % 6; y < VH; y += 6) cx.fillRect(0, y, VW, 1);
  if (k < 1) { cx.fillStyle = `rgba(226,234,240,${(1 - k).toFixed(3)})`; cx.fillRect(0, 0, VW, VH); }
}
const agente16 = (e, d, pose, p, zoom = 2, o = {}) => { ret16(p[0] - 10 * zoom, p[1] - zoom, 20 * zoom, 2 * zoom, 'rgba(8,6,14,.4)'); sprite16(cx, e, d, pose, p[0], p[1] - (o.z || 0) * zoom, { zoom, ...o }); };
function bolaDe16(e, d, acao, k, p, zoom, z = 0, giro = 0) {
  const m = bolaNaMao16(e, acao, d, k);
  if (m) pintaBola16(cx, p[0] + m[0] * zoom, p[1] - (m[1] + z) * zoom, giro, zoom * .44);
}
const daFrente16 = (e, d, acao, k) => bolaNaMao16(e, acao, d, k)?.[2];

// Narração do 17 por cima da cena, com a imagem andando embaixo.
function narra16(texto, pinta, minimo = 0) {
  const q = fala('u16', texto, 'parado:0');
  let t = 0;
  return { ini() { q.ini(); cena.tela = () => pinta(t); }, p(dt) { t += dt; return q.p(dt) && t >= minimo; }, fim() { q.fim(); } };
}
const sonha16 = (dur, pinta, faz) => { let t = 0; return { ini() { cena.tela = () => pinta(Math.min(t, dur), cl(t / dur, 0, 1)); }, p(dt) { t += dt; faz?.(t, dt); return t >= dur; }, fim() { t = dur; } }; };

function pintaEsportes16(i, t) {   // futebol, natação e tênis, um depois do outro
  if (i === 0) {
    const a = painelCCA16('treino-futebol16', Math.sin(t * .2) * 12), k = (t * .8) % 1;
    for (const [x, y, f] of [[250, 140, 0], [330, 118, 3], [150, 112, 5]]) agente16('ag16', 3, quadroAcao16('ag16', 'correndo', t + f, 11), a(x - (t * 26 + f * 20) % 70, y));
    const q = Math.min(7, Math.floor(k * 8)), p = a(132, 160);
    agente16('ag16', 3, 'futebol:' + q, p, 2.4);
    const v = cl((k - .5) / .5, 0, 1), [bx, by] = a(118 - v * 80, 158 - v * 62 - Math.sin(v * Math.PI) * 22);
    cx.fillStyle = '#1c1c26'; cx.fillRect(bx - 5, by - 5, 10, 10); cx.fillStyle = '#e6e4da'; cx.fillRect(bx - 4, by - 4, 8, 8); cx.fillStyle = '#3a3a48'; cx.fillRect(bx - 1, by - 2, 3, 3);
  } else if (i === 1) {
    const a = painelCCA16('treino-piscina16', Math.sin(t * .25) * 10);
    for (const [x, y, f, v] of [[60, 98, 0, 34], [10, 126, 3, 40], [90, 156, 5, 30]]) {
      const [px, py] = a(x + ((t * v + f * 40) % 420), y);
      cx.save(); cx.beginPath(); cx.rect(0, 0, VW, py + 3); cx.clip();
      sprite16(cx, 'ag16', 2, quadroAcao16('ag16', 'nadando', t + f, 10), px, py + 12, { zoom: 2 });
      cx.restore();
      for (let j = 0; j < 6; j++) ret16(px - 44 + j * 14 + Math.sin(t * 9 + j) * 3, py + (j % 3) * 3, 11, 2, '#a7cbd6');
    }
  } else {
    const a = painelCCA16('treino-tenis16'), k = (t * .75) % 2, v = k < 1 ? k : 2 - k;
    const p1 = a(100, 160), p2 = a(388, 150), q = f => 'tenis:' + Math.min(7, Math.floor(cl(f, 0, .99) * 8));
    agente16('ag16', 2, q((k + .45) % 2), p1, 2.4);
    agente16('ag16', 3, q((k + 1.45) % 2), p2, 2.4);
    for (const [p, s] of [[p1, 1], [p2, -1]]) { ret16(p[0] + s * 30, p[1] - 74, 4, 20, '#2b2230'); cx.strokeStyle = '#c9b27a'; cx.lineWidth = 3; cx.beginPath(); cx.ellipse(p[0] + s * 32, p[1] - 86, 10, 14, 0, 0, 7); cx.stroke(); }
    const [bx, by] = a(122 + v * 246, 128 - Math.sin(v * Math.PI) * 44);
    ret16(bx - 3, by - 3, 7, 7, '#c8d060');
  }
  lembranca16(t);
}

// O instrutor corre, salta e crava. k de 0 a 1.
function pintaInstrutor16(k, t, quem = 'inst16', desloca = 40) {
  const a = painelCCA16('treino-quadra16', desloca), chao = 146;
  let acao, q, x, z = 0;
  if (k < .16) { acao = 'drible'; q = (t * 12) % 8; x = 150; }
  else if (k < .5) { const c = (k - .16) / .34; acao = 'corrida'; q = (t * 13) % 8; x = 150 + 186 * c; }
  else if (k < .74) { const c = (k - .5) / .24; acao = 'enterrada'; q = Math.min(4.9, c * 5); x = 336 + 60 * c; z = 24 * Math.sin(c * Math.PI / 2); }
  else if (k < .9) { acao = 'enterrada'; q = 5 + Math.min(2.9, (k - .74) / .16 * 3); x = 397; z = 20; }
  else { const c = (k - .9) / .1; acao = 'enterrada'; q = 8; x = 396; z = 20 * Math.max(0, 1 - c * 2.4); }
  const p = a(x, chao), rede = k < .74 ? 0 : 1 + Math.floor((k - .74) * 26) % 3, aro = a(399, chao - 66);
  const naMao = k < .74;
  if (naMao && !daFrente16(quem, 2, acao, q)) bolaDe16(quem, 2, acao, q, p, 2, z, t * 8);
  agente16(quem, 2, acao + ':' + Math.floor(q), p, 2, { z });
  if (naMao && daFrente16(quem, 2, acao, q)) bolaDe16(quem, 2, acao, q, p, 2, z, t * 8);
  if (!naMao) { const c = cl((k - .74) / .2, 0, 1); pintaBola16(cx, ...a(412, chao - 58 + c * 54), t * 6, .9); }
  cx.drawImage(IMG['aro-treino16'], rede * 26, 0, 26, 26, aro[0], aro[1], 52, 52);
}

function* lembrancaCCA16() {
  let t0 = 0;
  const N1 = ['A CCA não nos ensinava apenas a lutar. Cada missão exigia um disfarce diferente.',
    'Precisávamos saber interpretar qualquer papel, dominar diferentes habilidades e nos adaptar a qualquer ambiente.'];
  cena.tela = () => { pintaEsportes16(0, 0); lembranca16(0, 0); };
  yield sonha16(.6, (t, k) => { pintaEsportes16(0, t); lembranca16(t, k); });
  yield narra16(N1[0], t => pintaEsportes16(0, t + .6), 2.6);
  yield sonha16(.18, (t, k) => { pintaEsportes16(1, t); lembranca16(t, k); });
  yield narra16(N1[1], t => pintaEsportes16(t < 2.8 ? 1 : 2, t), 5.2);
  // quadra de treinamento
  const agentes = (a, t) => { for (const [x, d] of [[60, 2], [92, 2], [40, 2]]) agente16('ag16', d, quadroAcao16('ag16', 'parado', t + x, 4), a(x, 118 + x % 7), 1.7); };
  const instrutor = quem => (t, k) => { pintaInstrutor16(k, t, quem); lembranca16(t, cl(t * 3, 0, 1)); };
  let pancada = 0, passo = -1;
  yield sonha16(3.5, instrutor('inst16'), t => { const i = Math.floor(t * 3.4); if (i !== passo && t < 1.8) { passo = i; som('quica16', .8); } if (t > 2.6 && !pancada) { pancada = 1; som('enterrada16'); } });
  yield narraDe16('inst16', 'Um bom agente precisa estar preparado para qualquer situação.', t => {
    const a = painelCCA16('treino-quadra16', 40); agentes(a, t);
    const p = a(250, 150), k = (t * 11) % 8; agente16('inst16', 0, 'drible:' + Math.floor(k), p, 2.3); bolaDe16('inst16', 0, 'drible', k, p, 2.3, 0, t * 6);
    cx.drawImage(IMG['aro-treino16'], 0, 0, 26, 26, ...a(399, 80), 52, 52); lembranca16(t);
  });
  // o 17 tenta, erra o tempo do salto uma vez e acerta o arremesso
  passo = -1;
  let rede = 0;
  const treino = t => {
    const a = painelCCA16('treino-quadra16', 40), p = a(268, 150);
    if (t < 1.1) { const k = (t * 12) % 8; agente16('t16', 2, 'drible:' + Math.floor(k), p, 2.2); bolaDe16('t16', 2, 'drible', k, p, 2.2, 0, t * 6); }
    else { const k = Math.min(7.9, (t - 1.1) * 9); agente16('t16', 2, 'arremesso:' + Math.floor(k), p, 2.2, { z: k > 3 && k < 7 ? 5 : 0 }); if (k < 5) bolaDe16('t16', 2, 'arremesso', k, p, 2.2, k > 3 ? 5 : 0, 0); }
    const v = cl((t - 1.66) / .9, 0, 1);
    if (t > 1.66 && v < 1) { const b = a(284 + 128 * v, 94 - 14 * v - Math.sin(v * Math.PI) * 52); pintaBola16(cx, b[0], b[1], t * 9, .95); }
    else if (v >= 1) { const c = cl((t - 2.56) / .5, 0, 1); pintaBola16(cx, ...a(412, 82 + 60 * c * c), t * 6, .95); }
    cx.drawImage(IMG['aro-treino16'], (v >= 1 && t < 3.1 ? 1 + Math.floor(t * 8) % 3 : 0) * 26, 0, 26, 26, ...a(399, 80), 52, 52);
    lembranca16(t);
  };
  yield sonha16(3.2, treino, t => { const i = Math.floor(t * 1.7); if (t < 1.1 && i !== passo) { passo = i; som('quica16', .8); } if (t > 2.56 && !rede) { rede = 1; som('rede16'); } });
  yield narra16('Nunca imaginei que aquele treinamento seria útil dentro de uma prisão.', t => { painelCCA16('treino-quadra16', 40); const a = (x, y) => [Math.round((VW - 960) / 2 - 80) + x * 2, y * 2]; agente16('t16', 2, 'drible:0', a(268, 150), 2.2); cx.drawImage(IMG['aro-treino16'], 0, 0, 26, 26, ...a(399, 80), 52, 52); lembranca16(t); });
  yield sonha16(.45, (t, k) => { painelCCA16('treino-quadra16', 40); lembranca16(t, 1 - k); });
  cena.tela = null;
}
function narraDe16(e, texto, pinta) {
  const q = fala(e, texto, 'parado:0');
  let t = 0;
  return { ini() { q.ini(); cena.tela = () => pinta(t); }, p(dt) { t += dt; return q.p(dt); }, fim() { q.fim(); } };
}

const carregaCena16 = (amb, l) => { amb.extras = l; amb.imgs = ''; amb.espera = 0; };

// Põe os dois frente a frente no canto da quadra.
function* aproxima16(amb, preso) {
  const j = L?.j;
  const eu = ator('u16', j ? j.x : 838, j ? j.y : 850, j ? j.dir : 1, { an: 'parado:0' });
  L = null;
  amb.foco = amb.anda = eu;
  preso.preso = preso.bolaNoBraco = 1;
  const lado = eu.x < preso.x ? -1 : 1, x = preso.x + lado * 38, y = preso.y + 2;
  cam((x + preso.x) / 2, y - 14, 1, 2.6);
  if (Math.hypot(eu.x - x, eu.y - y) > 6) yield junto(passos16(eu, x, y, Math.max(.35, Math.hypot(eu.x - x, eu.y - y) / 74)), esperaInterior16(amb, .3));
  eu.d = lado < 0 ? 2 : 3;
  preso.d = lado < 0 ? 3 : 2;
  cena.mais.push(bolaNoBraco16(preso));
  return eu;
}

// Encontro completo, só na primeira conversa.
function* encontroNaQuadra16(amb, preso, eu) {
  const P = t => falaInterior16(amb, preso, t), E = t => falaInterior16(amb, eu, t);
  yield P('Ei, você! Reconheço esse rosto. Você não trabalha aqui e também não é um dos presos.');
  yield E('Estou procurando um homem. Doutor Edgar. Conhece?');
  yield P('Edgar? Talvez eu saiba onde ele está.');
  yield E('Então me diga.');
  yield P('Calma, parceiro. Vamos fazer uma troca. Está vendo aquela quadra?');
  yield P('Um contra um, até sete pontos. Se você ganhar, eu te conto o que sei.');
  // o 17 observa a quadra
  cam(804, 770, 1, 1.5);
  eu.d = 1;
  carregaCena16(amb, [...FOLHAS_X1, ...FUNDOS_CCA]);
  yield esperaInterior16(amb, 2.3);
  cam((eu.x + preso.x) / 2, eu.y - 14, 1, 2.4);
  yield esperaInterior16(amb, .7);
  eu.d = eu.x < preso.x ? 2 : 3;
  yield E('Sete pontos? Tudo bem.');
  // o passe leva à lembrança: a bola vem até encher a tela
  preso.oculto = 1;
  preso.bolaNoBraco = 0;
  const pr = ator('preso16', preso.x, preso.y, preso.d, { an: 'passe:0' });
  const bola = { x: 0, y: 0, z: 26, ver: 0 };
  const item = [preso.y + 2, (g, ox) => { if (bola.ver) pintaBola16(g, bola.x - ox, bola.y - bola.z, tempo * 14); }];
  cena.mais.push(item);
  let t = 0, foi = 0;
  yield { p(dt) {
    t += dt; animaInterior16(amb, dt);
    pr.an = 'passe:' + Math.min(6, Math.floor(t * 9));
    const m = t < .42 ? bolaNaMao16('preso16', 'passe', pr.d, Math.min(3, t * 9)) : null, k = cl((t - .42) / .3, 0, 1), s = Math.sign(eu.x - pr.x);
    bola.ver = 1;
    if (m) Object.assign(bola, { x: pr.x + m[0], y: pr.y, z: m[1] }); else Object.assign(bola, { x: pr.x + s * (12 + (Math.abs(eu.x - pr.x) - 22) * k), y: pr.y, z: 27 + Math.sin(k * Math.PI) * 5 });
    if (t > .42 && !foi) { foi = 1; som('passeBola16'); }
    if (t > .6) { eu.e = 'q16'; eu.an = 'segura:0'; }
    return t > .74;
  }, fim() {} };
  const [bx, by] = naTela(eu.x, eu.y - 26);
  yield sonha16(.5, (q, k) => { const z = .5 + k * k * 42; pintaBola16(cx, bx + (VW / 2 - bx) * k, by + (VH / 2 - by) * k, q * 9, z); });
  cena.mais = cena.mais.filter(i => i !== item);
  cena.at = cena.at.filter(a => a !== pr);
  preso.oculto = 0;
  yield* lembrancaCCA16();
  eu.e = 'q16'; eu.an = 'segura:0';
  yield abre(.3);
  yield P('E aí? Está pronto?');
  yield falaInterior16(amb, { e: 'u16' }, 'Vamos começar.');
  eu.e = 'u16'; eu.an = 'parado:0';
}

// ---- cenas decisivas ----
// Rastro do 17 no ar: cópias azuladas que somem aos poucos e deixam a câmera lenta legível.
function rastro16(p17) {
  const l = []; let falta = 0;
  const item = [0, (g, ox) => { for (const r of l) sprite16(g, 'q16', r.d, r.an, r.x - ox, r.y - r.z, { cor: '#8fb8d4', al: .34 * r.v }); }];
  cena.mais.push(item);
  return {
    passo(dt, solta) { falta -= dt; for (const r of l) r.v -= dt * 1.5; while (l[0]?.v <= 0) l.shift(); if (solta && falta <= 0) { falta = .13; l.push({ x: p17.x, y: p17.y, z: p17.z, d: p17.d, an: p17.an, v: 1 }); } item[0] = p17.y - .6; },
    fim() { cena.mais = cena.mais.filter(i => i !== item); },
  };
}
// Faixa com o placar mudando.
function faixaPlacar16(Q, antes, tempoDe) {
  let bateu = 0;
  return () => {
    const t = tempoDe(), k = cl((t - .1) * 4, 0, 1), y = VH - 52, virou = t > .6;
    cx.fillStyle = 'rgba(10,12,20,.84)'; cx.fillRect(0, y - 26, VW, 54); ret16(0, y - 28, VW * k, 3, '#c08a4c');
    if (virou && !bateu) { bateu = 1; som('placar16'); }
    txt('17', VW / 2 - 118, y, { t: 34, a: 'center', c: '#d7e6ea' }); txt(virou ? Q.placar.a : antes, VW / 2 - 54, y, { t: 56, a: 'center', c: '#fff4d2' });
    txt('×', VW / 2, y, { t: 26, a: 'center', c: '#8c98a0' }); txt(Q.placar.b, VW / 2 + 54, y, { t: 56, a: 'center', c: '#fff4d2' }); txt('PRESIDIÁRIO', VW / 2 + 92, y, { t: 26, c: '#e0b48c' });
  };
}
const FOLHAS_DECISIVA = ['treino-quadra16', 'instrutor-treino16', 'aro-treino16'];

// Com cinco pontos, a jogada que decide vira duas cenas. Esta é a primeira: finta, giro, passa por baixo do aro e vira a bola no ar (5 para 6).
function* bandejaDecisiva16(amb, P, Q) {
  MODO = 'cut'; cena.frente = null; NOTA.t = 0; ROT.cinema16 = 1;
  const { p17, preso } = P, X = 804;
  Object.assign(p17, { x: X - 74, y: 836, z: 0, d: 2 });
  Object.assign(preso, { x: X - 28, y: 832, z: 0, d: 3, an: 'guarda:0' });
  corta(p17.x + 16, p17.y - 10, 1.3); brilho = .5; cam(p17.x + 16, p17.y - 12, 2, 1.8);
  const R = rastro16(p17); let t = 0, alt = 9;
  const vai = (dur, f, deixa = 0, lento = 1) => { t = 0; return { p(dt) { t += dt; animaInterior16(amb, dt * lento); P.anima(dt); f(cl(t / dur, 0, 1), dt); R.passo(dt, deixa); return t >= dur; }, fim() {} }; };
  const bola = (acao, q, giro) => { P.com(p17, acao, q, giro); if (alt > 5.6 && P.bola.z <= 5.6) som('quica16'); alt = P.bola.z; };
  const n = a => SPRITES16.q16[a][1] - .01;
  // provoca, com a bola baixa
  yield vai(1, k => { bola('drible', (t * 11) % 8, t * 6); preso.an = quadroAcao16('preso16', 'guarda', t, 6); });
  som('tenis16');
  yield vai(.56, k => { bola('pernas', k * n('pernas'), t * 6); p17.x = X - 74 - 5 * suave16(k); preso.an = 'desloca:' + Math.floor(t * 9) % 6; preso.x = X - 28 - 9 * k; });
  som('tenis16', 1.15);
  const xa = p17.x;
  yield vai(.42, k => { bola('crossover', k * n('crossover'), t * 6); p17.x = xa + 7 * k; p17.y = 836 + 5 * k; preso.y = 832 + 8 * k; preso.x = X - 37 - 6 * k; preso.an = 'desloca:' + Math.floor(t * 11) % 6; });
  // ele dá o bote e o 17 gira por trás
  const xb = p17.x, yb = p17.y, pb = [preso.x, preso.y];
  som('tapa16', .7);
  yield vai(.62, k => {
    const q = suave16(k); bola('giro', k * n('giro'), t * 8);
    p17.x = xb + 48 * q; p17.y = yb - 48 * q - 9 * Math.sin(k * Math.PI);
    preso.an = 'roubo:' + Math.min(6, Math.floor(k * 7)); preso.x = pb[0] - 14 * q; preso.y = pb[1] + 5 * q;
    cam(p17.x, p17.y - 14, 2, 4);
  }, 1);
  poeira(preso.x, preso.y, 6); p17.d = 1;
  const xc = p17.x, yc = p17.y;
  yield vai(.5, k => { bola('corrida', (t * 15) % 8, t * 8); p17.x = xc + (X - 34 - xc) * k; p17.y = yc + (752 - yc) * k; preso.an = 'derrota:' + Math.min(6, Math.floor(k * 7)); cam(p17.x + 10, p17.y - 22, 2, 5); });
  // salta de um lado do aro e sai do outro, em câmera lenta
  som('salto16'); som('memoria16', .8); poeira(p17.x, p17.y, 7);
  const voa = k => { p17.x = X - 34 + 74 * k; p17.y = 752 - 20 * Math.sin(k * Math.PI * .5); p17.z = 27 * Math.sin(Math.min(1, k * 1.12) * Math.PI * .62) / Math.sin(Math.PI * .5); };
  p17.d = 2;
  cam(X + 2, 706, 2.25, 2.2);
  yield vai(1.25, k => { voa(k * .56); P.com(p17, 'bandeja', 1 + Math.min(3.4, k * 4.2), k * 4); }, 1, .35);
  brilho = .22; som('arremesso16', .8);
  // vira o corpo no ar e troca a bola de lado
  yield vai(.8, k => { voa(.56 + k * .26); p17.d = k < .4 ? 1 : 3; P.com(p17, 'bandeja', k < .4 ? 3 : 3 + (k - .4) / .6 * 1.8, 4 + k * 5); }, 1, .35);
  const b0 = { x: P.bola.x, y: P.bola.y, z: P.bola.z }; let bateu = 0, caiu = 0;
  som('arremesso16');
  yield vai(1.3, k => {
    voa(.82 + .18 * Math.min(1, t / .5)); p17.z = Math.max(0, p17.z - 120 * Math.max(0, t - .3) ** 2);
    p17.an = 'bandeja:' + Math.min(7, 5 + Math.floor(t * 5));
    if (p17.z <= 0 && !caiu) { caiu = 1; som('passoNoAlto16', 1.2); poeira(p17.x, p17.y, 5); }
    const v = cl(t / .42, 0, 1), c = cl((t - .42) / .26, 0, 1), q = Math.max(0, t - .68), B = [X + 10, 713, 82];   // mão, tabela, aro
    if (v < 1) Object.assign(P.bola, { x: b0.x + (B[0] - b0.x) * v, y: b0.y + (B[1] - b0.y) * v, z: b0.z + (B[2] - b0.z) * v + 9 * Math.sin(v * Math.PI), giro: t * 14 });
    else if (c < 1) Object.assign(P.bola, { x: B[0] + (X - B[0]) * c, y: B[1] + (720 - B[1]) * c, z: B[2] + (63 - B[2]) * c + 3 * Math.sin(c * Math.PI), giro: t * 14 });
    else {   // cai pela rede, quica e vem para a mão dele
      const h = 63 - 70 * q - 330 * q * q, qc = cl((q - .33) / .27, 0, 1);
      Object.assign(P.bola, { x: X + (p17.x - X) * qc, y: 720 + (p17.y + 1 - 720) * qc, z: qc > 0 ? 4.6 + 18 * Math.sin(qc * Math.PI * .56) : Math.max(4.6, h), giro: t * 9 });
      if (qc > 0 && bateu < 3) { bateu = 3; som('quica16'); }
    }
    P.item[0] = c < 1 ? 745 : P.bola.z > 34 ? 712 : 746; P.sombra[0] = 700;
    if (v >= 1 && !bateu) { bateu = 1; som('tabela16'); }
    if (c >= 1 && bateu < 2) { bateu = 2; som('rede16'); P.balanca(0); brilho = .16; }
  }, 0, .6);
  Q.placar.a = 6; Q.bola.vale = 1;
  Object.assign(preso, { x: X - 34, y: 786, d: 1 });
  cam(X + 6, 752, 1.6, 2.6);
  R.fim();
  yield { ini() { t = 0; cena.frente = faixaPlacar16(Q, 5, () => t); }, p(dt) {
    t += dt; animaInterior16(amb, dt); P.anima(dt); p17.d = 0; p17.an = 'segura:' + Math.floor(t * 5) % 6; if (t > .12) P.com(p17, 'segura', (t * 5) % 6, 0);
    preso.an = 'cabeca:' + Math.min(6, Math.floor(t * 8)); return t > 1.9;
  }, fim() { cena.frente = null; } };
  cena.frente = null; brilho = .7;
}

// A cesta decisiva: aproxima, dribla, avança, salta e crava. No ar, as duas enterradas se alternam em câmera lenta: a do instrutor e a do 17.
function* enterradaFinal16(amb, P, Q) {
  MODO = 'cut';
  cena.frente = null;
  NOTA.t = 0;
  ROT.cinema16 = 1;
  const { p17, preso } = P;
  Object.assign(p17, { x: 804 + cl(Q.a.x, -60, 60), y: 720 + 196 * .62, z: 0, d: 1 });
  Object.assign(preso, { x: p17.x + (Q.a.x > 0 ? -7 : 7), y: p17.y - 26, z: 0, d: 0, an: 'guarda:0' });
  corta(p17.x, p17.y - 4, 1.25);
  brilho = .5;
  cam(p17.x, p17.y - 6, 1.75, 1.7);
  let t = 0, alt = 9;
  const vai = f => { t = 0; return { p(dt) { t += dt; animaInterior16(amb, dt); P.anima(dt); return f(t, dt); }, fim() {} }; };
  const quica = (acao, fps) => { const k = (t * fps) % SPRITES16.q16[acao][1]; P.com(p17, acao, k, t * 6); if (alt > 5.6 && P.bola.z <= 5.6) som('quica16'); alt = P.bola.z; };
  // dribla olhando para ele
  yield vai(() => { quica('drible', 12); preso.an = quadroAcao16('preso16', 'guarda', t, 6); return t > 1.15; });
  som('tenis16');
  const lado = preso.x > p17.x ? -1 : 1, x0 = p17.x, y0 = p17.y;
  yield vai(() => {   // cruza a bola e passa por ele
    const k = cl(t / .5, 0, 1);
    P.com(p17, 'crossover', Math.min(6, k * 7), t * 6);
    p17.x = x0 + lado * 17 * suave16(k);
    preso.x = x0 - lado * 9 * k; preso.an = 'desloca:' + Math.floor(t * 9) % 6;
    return t > .5;
  });
  poeira(preso.x, preso.y, 4);
  const x1 = p17.x;
  yield vai(() => {   // avança
    const k = cl(t / .72, 0, 1);
    quica('corridaE', 14);
    p17.x = x1 + (804 - x1) * k * .7; p17.y = y0 - 62 * k;
    preso.d = 1; preso.an = 'corre:' + Math.floor(t * 12) % 8; preso.y = Math.max(p17.y + 13, preso.y - 34 * .016);
    cam(804, p17.y - 14, 1.75, 5);
    return t > .72;
  });
  const x2 = p17.x, y2 = p17.y;
  som('salto16');
  poeira(p17.x, p17.y, 6);
  const R = rastro16(p17);
  const salto = (a, b, dur, zoom) => vai((q, dt) => {
    const k = a + (b - a) * cl(t / dur, 0, 1);
    p17.x = x2 + (804 - x2) * k; p17.y = y2 + (727 - y2) * k; p17.z = 24 * Math.sin(k * Math.PI / 2);
    P.com(p17, 'enterrada', Math.min(4.9, k * 5), k * 4);
    preso.an = 'guarda:' + Math.floor(t * 2) % 6;
    R.passo(dt, 1);
    cam(804, 706, zoom, 2);
    return t >= dur;
  });
  // A mesma jogada na lembrança. Aproxima do aro enquanto o instrutor sobe.
  const instrutor = (a, b, dur, z0, z1, aoBater) => {
    let foi = 0;
    return sonha16(dur, (q, k) => {
      const m = a + (b - a) * k, z = z0 + (z1 - z0) * suave16(k), px = (VW - 960) / 2 - 80 + 770, py = VH - 200;
      if (aoBater && m >= .74 && !foi) { foi = 1; aoBater(); }
      cx.save(); cx.translate(VW / 2 + (px - VW / 2) * (2 - z), VH / 2 + (py - VH / 2) * (2 - z)); cx.scale(z, z); cx.translate(-px, -py);
      pintaInstrutor16(m, q + 1); cx.restore(); lembranca16(q, cl(q * 6, 0, 1));
    });
  };
  const volta = () => { brilho = .7; cena.tela = null; };
  yield salto(0, .34, .85, 2);
  brilho = .8; som('memoria16');
  yield instrutor(.4, .62, 1.6, 1.12, 1.3);
  volta(); som('salto16', .6);
  yield salto(.34, .74, 1.15, 2.15);
  brilho = .7;
  yield instrutor(.62, .9, 1.9, 1.3, 1.46, () => { som('enterrada16', .8); });
  volta();
  yield salto(.74, 1, .85, 2.3);
  R.fim();
  // crava
  som('enterrada16');
  treme(8, .5);
  brilho = .45;
  P.balanca(1);
  const antes = Q.placar.a;
  if (!Q.placar.fechou) { Q.placar.fechou = 1; Q.placar.a = Math.max(QUADRA16.alvo, Q.placar.a + (Q.bola.vale || 1)); }
  const ys = 722;
  let quicou = 0;
  const solta = s => {   // cai pela rede, quica e rola para o lado
    const q = s - .1 - .41, h = q < 0 ? 60 - 330 * Math.max(0, s - .1) ** 2 : 4.6 + 26 * Math.exp(-q * 1.7) * Math.abs(Math.sin(q * 6.2));
    if (q > 0 && !quicou) { quicou = 1; som('quica16'); }
    Object.assign(P.bola, { x: 804 + 46 * (1 - Math.exp(-Math.max(0, q) * 1.5)), y: ys + 10 * Math.min(1, Math.max(0, q)), z: Math.max(4.6, h), giro: s * 7 });
    P.item[0] = h > 34 && q < 0 ? 712 : 736;
    P.sombra[0] = 700;
  };
  yield vai(() => {   // pendurado no aro, devagar
    p17.an = 'enterrada:' + (5 + Math.min(2, Math.floor(t * 2.4)));
    p17.z = 21 + Math.sin(t * 5) * .8;
    solta(t * .62);
    preso.an = 'guarda:0';
    cam(804, 712, 2.05, 1.4);
    return t >= 1.55;
  });
  yield vai(() => { solta(t + .96); p17.z = Math.max(0, 21 - 420 * t * t); p17.an = p17.z > 0 ? 'enterrada:7' : 'enterrada:8'; if (p17.z <= 0 && !p17.caiu) { p17.caiu = 1; som('passoNoAlto16', 1.3); poeira(p17.x, p17.y, 6); } return t > .62; });
  // o placar confirma
  Object.assign(preso, { x: 842, y: 768 });
  cam(818, 748, 1.5, 2.4);
  yield { ini() { t = 0; cena.frente = faixaPlacar16(Q, antes, () => t); }, p(dt) {
    t += dt; animaInterior16(amb, dt); P.anima(dt); solta(t + 1.58); p17.d = 0; p17.an = quadroAcao16('q16', 'comemora', t, 7);
    preso.an = 'cabeca:' + Math.min(6, Math.floor((t - .6) * 9)); preso.d = 1; return t > 2.7;
  }, fim() { cena.frente = null; } };
  cena.frente = null;
  ROT.cinema16 = 0;
}

// Volta do plano da quadra para a exploração. Recria o jogador andando.
function voltaAoPatio16(amb, x, y, d) {
  ALTURA_MUNDO = 0;
  medir();
  amb.fixo = 0;
  carregaCena16(amb, []);
  devolveJogador16(amb, x, y, d);
}

// Tudo o que acontece quando o 17 fala com o presidiário da bola.
function* quadraDaPrisao16(amb, busca, preso) {
  const q = busca.quadra ||= { a: 0, b: 0, posse: 'a', derrotas: 0 };
  MODO = 'cut';
  let eu = yield* aproxima16(amb, preso);
  const P = t => falaInterior16(amb, preso, t), E = t => falaInterior16(amb, { e: 'u16' }, t);
  carregaCena16(amb, FOLHAS_X1);
  if (q.ganhou) {
    const r = yield falaInterior16(amb, preso, 'E a minha revanche?', ['Vamos jogar', 'Agora não']);
    if (r !== 0) { voltaAoPatio16(amb, eu.x, eu.y, eu.d); cena.at = cena.at.filter(a => a !== eu); return false; }
    Object.assign(q, { a: 0, b: 0, posse: 'b' });
  } else if (!q.visto) {
    yield* encontroNaQuadra16(amb, preso, eu);
    q.visto = 1;
    salva();
  } else {
    yield P('E aí? Está pronto?');
    yield E('Vamos começar.');
  }
  cena.at = cena.at.filter(a => a !== eu);
  while (true) {
    preso.oculto = 1;
    cena.at = cena.at.filter(a => a !== preso);
    yield some2(.22);
    const jogo = partida16(amb, q);
    if (q.ganhou) jogo.Q.semCena = 1;
    preto = 0;
    pretoV = 0;
    const r = yield jogo;
    MODO = 'cut';
    const { P: palco, Q } = jogo, { p17, preso: pr } = palco;
    pr.e = 'preso16';
    if (r === 'final') {
      FOLHAS_DECISIVA.forEach(abreImg);
      if (Q.placar.a < QUADRA16.alvo - 1) yield* bandejaDecisiva16(amb, palco, Q);
      yield* enterradaFinal16(amb, palco, Q);
    }
    cena.frente = null;
    ALTURA_MUNDO = 0;
    medir();
    // os dois de frente um para o outro, no meio da quadra
    palco.fecha();
    const { x: px, y: py } = preso.ambiente;
    preso.oculto = 0;
    Object.assign(preso, { x: px, y: py, d: 3, acaoAtual: 'parado', an: 'parado:0', parado: 1, bolaNoBraco: 1 });
    eu = ator('u16', px - 42, py, 2, { an: 'parado:0' });
    amb.foco = eu;
    corta(px - 21, py - 10, 1);
    const venceu = r === 'final' || r === 'a';
    q.partidas = (q.partidas || 0) + 1;
    if (venceu && !q.ganhou) {
      yield P('Tá de brincadeira... Onde você aprendeu a jogar desse jeito?');
      yield E('Em um treinamento, há muito tempo.');
      yield P('Você definitivamente não é um cara comum.');
      yield E('Agora, sobre Edgar...');
      yield P('Certo, certo. Uma aposta é uma aposta. Ouvi algumas coisas sobre esse doutor. Acho que sei onde você pode encontrá-lo.');
      yield P('Quando o pátio esvazia, ele vai para a ala leste. Procure a sala que ainda tem uma luz acesa no fundo.');
      yield E('Obrigado pela informação.');
      yield P('Se voltar por aqui, quero uma revanche.');
      q.ganhou = 1;
    } else if (venceu) yield P('De novo... Tudo bem. A quadra é sua por hoje.');
    else if (q.ganhou) yield P('Agora sim. Estamos quites.');
    else { q.derrotas = (q.derrotas || 0) + 1; yield P('Parece que vai precisar treinar mais um pouco.'); }
    Object.assign(q, { a: 0, b: 0, posse: 'a' });
    salva();
    if (!q.ganhou) {
      const o = yield falaInterior16(amb, preso, 'Quer tentar de novo?', ['Revanche', 'Depois eu volto']);
      if (o === 0) { cena.at = cena.at.filter(a => a !== eu); continue; }
    }
    // o 17 vai embora andando
    yield junto(passos16(eu, px - 78, py + 46, 1), esperaInterior16(amb, 1));
    const { x, y, d } = eu;
    cena.at = cena.at.filter(a => a !== eu);
    Object.assign(preso, { x: preso.ambiente.x, y: preso.ambiente.y, d: 0, parado: 0, preso: 0, bolaNoBraco: 0 });
    voltaAoPatio16(amb, x, y, 0);
    return venceu;
  }
}
