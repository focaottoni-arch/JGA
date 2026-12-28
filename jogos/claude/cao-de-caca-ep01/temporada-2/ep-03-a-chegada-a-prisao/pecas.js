// Palco, luz e sprites da primeira parte do EP 03.
NOMES.l16 = '17';
NOMES.n16 = 'GUARDA';
TIPO.n16 = { hp: 102, v: 59, d: 10, pre: .58, al: 44, soco: 1, naoLetal: 1 };

// As folhas guardam só a parte cheia de cada célula de 84 x 80 (recortes.js). Desenha um pedaço da célula, em medidas da célula.
function celula16(g, arquivo, coluna, linha, sx, sy, sw, sh, dx, dy, dw, dh) {
  const [rx, ry, rw, rh] = RECORTE16[arquivo] || [0, 0, 84, 80];
  const x0 = Math.max(sx, rx), y0 = Math.max(sy, ry), x1 = Math.min(sx + sw, rx + rw), y1 = Math.min(sy + sh, ry + rh);
  if (x1 <= x0 || y1 <= y0) return;
  const kx = dw / sw, ky = dh / sh;
  g.drawImage(IMG[arquivo], coluna * rw + x0 - rx, linha * rh + y0 - ry, x1 - x0, y1 - y0, dx + (x0 - sx) * kx, dy + (y0 - sy) * ky, (x1 - x0) * kx, (y1 - y0) * ky);
}

function sprite16(g, nome, direcao, pose, x, y,
    { zoom = 1, espelho = false, cor: corSprite, k = 1, al = 1 } = {}) {
  const acoes = SPRITES16[nome];
  const [acao, coluna = 0] = pose.split(':');
  const [arquivo, total, linha = 0] = acoes[acao] || acoes.parado;
  const c = cl(+coluna || 0, 0, total - 1);
  if (corSprite) {
    tq.globalCompositeOperation = 'source-over';
    tq.globalAlpha = 1;
    tq.clearRect(0, 0, 84, 80);
    celula16(tq, arquivo, c, linha + direcao, 0, 0, 84, 80, 0, 0, 84, 80);
    tq.globalCompositeOperation = 'source-atop';
    tq.globalAlpha = k;
    tq.fillStyle = corSprite;
    tq.fillRect(0, 0, 84, 80);
  }
  g.save();
  if (espelho) {
    g.translate(x, 0);
    g.scale(-1, 1);
    x = 0;
  }
  g.imageSmoothingEnabled = false;
  g.globalAlpha *= al;
  const px = Math.round(x - 42 * zoom), py = Math.round(y - 70 * zoom);
  if (corSprite) g.drawImage(tb, 0, 0, 84, 80, px, py, 84 * zoom, 80 * zoom);
  else celula16(g, arquivo, c, linha + direcao, 0, 0, 84, 80, px, py, 84 * zoom, 80 * zoom);
  g.restore();
}

function retrato16(e, pose, x, y, t) {
  caixa(x, y, t, t, '#3d4857');
  const acoes = SPRITES16[e];
  const [arquivo, , linha = 0] = (pose === 'hu' && acoes.reacao) || acoes.parado;
  celula16(cx, arquivo, 0, linha, 27, 24, 30, 28, x + 4, y + 4, t - 8, t - 8);
}

const quadroAcao16 = (nome, acao, t, fps = 8) => acao + ':' +
  (Math.floor(Math.max(0, t) * fps) % SPRITES16[nome][acao][1]);

function poseJogador16(j) {
  const t = j.an || 0;
  if (j.st === 'livre') {
    return j.mov > 72 ? quadroAcao16('l16', 'correndo', t, 13) :
      j.mov > 8 ? quadroAcao16('l16', 'andando', t, 10) : quadroAcao16('l16', 'parado', t, 5);
  }
  if (j.st === 'golpe') {
    const chuta = j.g === 's4' || j.g.startsWith('c');
    const f = GOLPES[j.g].f.reduce((d, p) => d + p[1], 0);
    const indice = Math.min(chuta ? 6 : 4, Math.floor(j.t / f * (chuta ? 7 : 5)));
    return (chuta ? 'chute:' : 'vigia:') + indice;
  }
  if (j.st === 'defesa') return 'defesa:' + Math.min(2, Math.floor(j.t * 18));
  if (j.st === 'esquiva') return 'esquiva:' + Math.min(6, Math.floor(j.t * 18));
  if (j.st === 'foco') return quadroAcao16('l16', 'vigia', j.t, 15);
  if (j.st === 'chao' || j.st === 'caiu') return 'reacao:4';
  return 'reacao:' + Math.min(5, Math.floor(j.t * 17) + 1);
}

function poseGuarda16(e) {
  if (e.st === 'prepara') return 'combate:0';
  if (e.st === 'ataca') return 'combate:' + Math.min(4, 1 + Math.floor(e.t * 13));
  if (e.st === 'nocaute') return 'nocaute:' + Math.min(6, Math.floor(e.t * 12));
  if (e.st === 'caido') return quadroAcao16('n16', 'inconsciente', e.t, 3);
  if (['dor', 'tonto', 'chao', 'voa'].includes(e.st)) return 'reacao:' + Math.min(5, 1 + Math.floor(e.t * 12));
  if (e.mov > 84) return quadroAcao16('n16', 'correndo', e.an, 12);
  if (e.mov > 6) return quadroAcao16('n16', 'andando', e.an, 9);
  return quadroAcao16('n16', 'parado', e.an || 0, 5);
}

function ret16(x, y, w, h, cor) {
  cx.fillStyle = cor;
  cx.fillRect(Math.round(x), Math.round(y), Math.ceil(w), Math.ceil(h));
}

const suave16 = k => k * k * (3 - 2 * k);
function trecho16(duracao, pinta, atualiza) {
  let t = 0;
  return {
    ini() { cena.tela = () => pinta(cl(t / duracao, 0, 1), t); },
    p(dt) { t += dt; if (atualiza) atualiza(t, dt); return t >= duracao; },
    fim() { t = duracao; },
  };
}

const ONDAS16 = Array.from({ length: 126 }, (_, i) => {
  const j = Math.floor(i / 7), k = j / 18;
  return { p: k * k, k, x: ((i * 61) % 137) / 137, l: 4 + ((i * 47) % 18) * (1 + k),
    v: 9 + k * 29, f: i * 1.89 };
});

function ceu16(h, t) {
  for (let i = 0; i < 8; i++) {
    ret16(0, i * h / 8, VW, h / 8 + 1,
      ['#121925', '#151c2b', '#172130', '#1c2837', '#202d3b', '#273646', '#2a3c4c', '#314050'][i]);
  }
  for (let i = 0; i < 23; i++) {
    const x = (i * 133 % 797) * VW / 797;
    ret16(x, 27 + i * 31 % Math.max(15, h - 44), i % 5 ? 1 : 2, 1, '#687281');
  }
  for (let i = 0; i < 9; i++) {
    const x = (i * 193 % 600) * VW / 600 - 80 + Math.sin(t * .28 + i) * 9;
    const y = h * (.49 + i % 4 * .09);
    ret16(x, y, 70 + i * 10, 4, '#293848');
    ret16(x + 22, y - 3, 35 + 9 * i, 4, '#293848');
  }
}

function mar16(h, t, fim = VH, deriva = 0) {
  const altura = Math.max(0, fim - h);
  for (let i = 0; i < 6; i++) {
    ret16(0, h + altura * i / 6, VW, altura / 6 + 1,
      ['#293f52', '#2b4052', '#263b4e', '#23364a', '#1e3044', '#1b2b40'][i]);
  }
  for (const o of ONDAS16) {
    const y = h + o.p * altura + Math.sin(t * 1.8 + o.f) * o.k * 2;
    const faixa = VW + 90;
    const x = ((o.x * faixa - t * o.v - deriva * o.k) % faixa + faixa) % faixa - 45;
    const q = Math.floor((t * 3.8 + o.f) % 4);
    cx.globalAlpha = .64 + o.k * .34;
    cx.drawImage(IMG.ondas16, 0, q * 6, 48, 6, Math.round(x), Math.round(y), o.l * 1.55,
      o.k > .58 ? 6 : 4);
  }
  cx.globalAlpha = 1;
}

function espuma16(x, y, t, largura, al = .85) {
  const i = Math.floor(t * 10) % 4;
  cx.globalAlpha = al;
  cx.drawImage(IMG['espuma-' + i + '16'], Math.round(x), Math.round(y), largura, largura * 12 / 56);
  cx.globalAlpha = 1;
}

function holofote16(x, y, h, t, forca = 1) {
  const d = (Math.sin(t * .52) * .7 + .45) * h;
  const g = cx.createLinearGradient(x, y, x + d, y + h);
  g.addColorStop(0, 'rgba(212,231,218,' + .29 * forca + ')');
  g.addColorStop(1, 'rgba(160,209,219,0)');
  cx.fillStyle = g;
  cx.beginPath();
  cx.moveTo(x - 2, y);
  cx.lineTo(x + d - h * .37, y + h);
  cx.lineTo(x + d + h * .37, y + h);
  cx.lineTo(x + 2, y);
  cx.fill();
  ret16(x - 1, y - 1, 3, 2, '#d8d0a7');
}

// A Unidade 7 vista do mar. h é a linha da água. Em planos próximos ela é maior que a tela e o alto fica fora do quadro.
const VIGIAS_MAR16 = [[207, 60], [463, 60], [79, 38], [603, 38]];
function fortaleza16(x, h, largura, t) {
  const im = IMG['prisao-do-mar16'];
  if (!im) return;
  const e = largura / im.width, y = h - 226 * e;
  cx.imageSmoothingEnabled = false;
  cx.drawImage(im, Math.round(x), Math.round(y), Math.round(im.width * e), Math.round(im.height * e));
  const brilho = cl(e * .8, .26, .7);
  VIGIAS_MAR16.forEach(([lx, ly], i) => { if (y + ly * e > -20) holofote16(x + lx * e, y + ly * e, (150 + 14 * i) * e, t + i * 4, brilho); });
}

function barco16(x, y, escala, t, pose, rastro = 1) {
  const balanco = Math.round(Math.sin(t * 2.3) * 2 * escala);
  if (rastro) {
    espuma16(x - 66 * escala, y + 51 * escala, t, 102 * escala, rastro * .48);
    espuma16(x - 17 * escala, y + 54 * escala, t + .2, 114 * escala, rastro * .72);
  }
  cx.drawImage(IMG.barco16, Math.round(x), Math.round(y + balanco), 164 * escala, 66 * escala);
  if (pose) sprite16(cx, 'l16', 2, pose, x + 68 * escala, y + 35 * escala + balanco,
    { zoom: escala * .75 });
  espuma16(x + 22 * escala, y + 57 * escala + balanco, t, 136 * escala, .54);
}

function paredao16(altura, t, zoom = 2, desloca = 0) {
  const largura = 640 * zoom, x = Math.round((VW - largura) / 2 + desloca);
  const nivel = 298 + altura;
  const bordo = nivel - 1550;
  for (let y = nivel - Math.ceil(nivel / (240 * zoom)) * 240 * zoom;
       y < nivel; y += 240 * zoom) {
    if (y + 240 * zoom < bordo) continue;
    cx.save();
    cx.beginPath();
    cx.rect(0, Math.max(0, bordo), VW, Math.max(0, Math.min(VH, nivel) - Math.max(0, bordo)));
    cx.clip();
    cx.drawImage(IMG.muralha16, x, Math.round(y), largura, 240 * zoom);
    cx.restore();
  }
  for (const [andam, direita] of [[293, false], [635, true], [1004, false], [1270, true]]) {
    const y = nivel - andam;
    if (y < -82 || y > VH + 25) continue;
    ret16(0, y - 3, VW, 9, '#2e3c4b');
    ret16(0, y - 4, VW, 3, '#697580');
    ret16(0, y + 5, VW, 2, '#455461');
    cx.drawImage(IMG['janela-da-muralha16'], Math.round(VW * (direita ? .78 : .22)) - 50, y - 70, 100, 80);
  }
  if (bordo > 0) {
    ret16(0, bordo - 14, VW, 16, '#263240');
    ret16(0, bordo - 14, VW, 3, '#74818a');
    ret16(0, bordo - 5, VW, 2, '#404c5a');
  }
  if (nivel < VH + 30) {
    mar16(nivel + 10, t, VH + 32);
    cx.drawImage(IMG.cais16, x, nivel - 14, largura, 38 * zoom);
    espuma16(VW * .06, nivel + 26, t, VW * .4, .39);
    espuma16(VW * .55, nivel + 24, t + .2, VW * .41, .34);
  }
}

function luzTerraco16(g, ox) {   // facho da torre varrendo o piso, em faixas de pixel
  const x = Math.round(430 + Math.sin(tempo * .45) * 330 - ox), y = Math.round(214 + Math.cos(tempo * .31) * 30);
  g.save();
  g.beginPath();
  g.rect(13 - ox, 121, 834, 190);
  g.clip();
  g.globalCompositeOperation = 'lighter';
  for (const [r, a] of [[78, .05], [62, .05], [44, .06]]) {
    g.fillStyle = `rgba(214,226,235,${a})`;
    for (let i = -r * .42; i < r * .42; i += 2) {
      const w = Math.round(r * Math.sqrt(1 - (i / (r * .42)) ** 2) / 2) * 2;
      g.fillRect(x - w, Math.round(y + i), w * 2, 2);
    }
  }
  g.restore();
}
