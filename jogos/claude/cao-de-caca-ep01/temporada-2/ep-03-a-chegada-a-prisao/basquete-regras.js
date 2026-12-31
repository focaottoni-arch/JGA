// Um contra um na quadra da prisão: física da bola, regras e adversário. Nada aqui desenha.
// Medidas em pixels do mundo, contadas do chão embaixo do aro: x para a direita, y para longe da tabela, z para cima.
// Na tela a profundidade é achatada (QUADRA16.k), como no resto do cenário.
const QUADRA16 = { cx: 804, cy: 720, k: .62, aroZ: 63, aroR: 10, bolaR: 4.6, tabY: -13, lx: 148, y0: 2, y1: 256, arco: 128, arcoY: 9.7, alvo: 7 };
const telaQuadra16 = (x, y) => [QUADRA16.cx + x, QUADRA16.cy + y * QUADRA16.k];
const valeDois16 = (x, y) => Math.hypot(x, y - QUADRA16.arcoY) > QUADRA16.arco;

// Um conjunto por dificuldade do jogo (S.op.dif): fácil, normal e difícil.
const NIVEL_X1 = [
  { v: .86, mira: .17, reage: 3, recuo: 30, bloqueia: .28, tempoBloqueio: .5, rouba: .16, cadaRoubo: 3.1, cai: .78, janela: 1.32, roubo17: .56, enterra: .12, pensa: 1.25 },
  { v: .97, mira: .115, reage: 4.6, recuo: 25, bloqueia: .5, tempoBloqueio: .38, rouba: .25, cadaRoubo: 2.2, cai: .55, janela: 1, roubo17: .43, enterra: .3, pensa: .85 },
  { v: 1.01, mira: .095, reage: 5.6, recuo: 23, bloqueia: .56, tempoBloqueio: .34, rouba: .29, cadaRoubo: 1.8, cai: .45, janela: .88, roubo17: .37, enterra: .42, pensa: .65 },
];
// Cada derrota cansa um pouco o adversário, até a quinta. O nível continua sendo o do jogo.
const nivelX1 = (dif, derrotas) => { const n = NIVEL_X1[dif], k = Math.min(5, derrotas); return { ...n, v: n.v - k * .012, mira: n.mira + k * .008, bloqueia: n.bloqueia * (1 - k * .06), rouba: n.rouba * (1 - k * .06) }; };
const ARMA_X1 = .92, IDEAL_X1 = .74, GRAV_X1 = 430;

function novaPartida16(salvo = {}, dif = 1) {
  const jog = q => ({ q, x: 0, y: 0, z: 0, vz: 0, vx: 0, vy: 0, ux: 0, uy: -1, ac: 'livre', t: 0, folego: 100, mao: 1, preso: 0, prot: 0, barra: 0 });
  const Q = {
    dif, n: nivelX1(dif, salvo.derrotas || 0), derrotas: salvo.derrotas || 0, a: jog('a'), b: jog('b'), placar: { a: salvo.a || 0, b: salvo.b || 0 }, posse: salvo.posse || 'a', dono: null,
    bola: { x: 0, y: 60, z: 4.6, vx: 0, vy: 0, vz: 0, giro: 0 }, fase: '', t: 0, tempo: 0, ev: [], ia: { t: 0, plano: '', roubo: 1, vx: 0, vy: 0 },
  };
  Q.a.x = -20; Q.a.y = 190; Q.b.x = 20; Q.b.y = 130;
  poeSaida16(Q, Q.posse);
  return Q;
}

const outro16 = q => (q === 'a' ? 'b' : 'a');
function poeSaida16(Q, posse) {
  Q.posse = posse;
  Q.dono = null;
  Q.fase = 'saida';
  Q.t = 0;
  for (const q of 'ab') Object.assign(Q[q], { ac: 'livre', t: 0, z: 0, vz: 0, preso: 0, prot: 0, barra: 0 });
  Q.ia.plano = '';
  Q.ev.push(['saida', posse]);
}

// Quanto a marcação atrapalha quem arremessa: 0 livre, 1 em cima.
function marcacao16(Q, p) {
  const m = Q[outro16(p.q)], d = Math.hypot(m.x - p.x, m.y - p.y);
  if (d > 48 || m.preso > 0) return 0;
  const n = Math.hypot(p.x, p.y) || 1, frente = ((m.x - p.x) * -p.x + (m.y - p.y) * -p.y) / (n * (d || 1));
  const braco = m.ac === 'bloqueio' ? 1.15 : m.marca ? 1 : .62;
  return cl((48 - d) / 30, 0, 1) * (frente > -.2 ? 1 : .35) * braco;
}

// Faixa verde do medidor, em fração da barra.
function janela16(Q, p) {
  const d = Math.hypot(p.x, p.y), base = d < 72 ? .2 : d < 118 ? .155 : .115;
  const ajuda = p.q === 'a' ? Q.n.janela * (1 + Math.min(.4, Q.derrotas * .08)) : 1;
  return base * ajuda * (1 - .5 * Math.min(1, marcacao16(Q, p)));
}

function lanca16(Q, p, erro, lado, T, z0) {   // erro: curto (-) ou longo (+), em pixels, a partir do centro do aro
  const b = Q.bola, d = Math.hypot(p.x, p.y) || 1, ux = -p.x / d, uy = -p.y / d;
  b.x = p.x + ux * 5; b.y = p.y + uy * 5; b.z = z0;
  const tx = ux * erro - uy * lado, ty = uy * erro + ux * lado;
  b.vx = (tx - b.x) / T; b.vy = (ty - b.y) / T;
  b.vz = (QUADRA16.aroZ + 1 - b.z + .5 * GRAV_X1 * T * T) / T;
  Object.assign(b, { voo: 0, de: p.q, vale: valeDois16(p.x, p.y) ? 2 : 1, rede: 0, contou: 0, bateu: 0 });
  Q.dono = null;
  Q.fase = 'voo';
  Q.t = 0;
}

// Um passo da bola solta. Devolve o que aconteceu para virar som e efeito.
function passoBola16(b, dt) {
  const q = QUADRA16, ant = b.z;
  let r = '';
  b.vz -= GRAV_X1 * dt;
  b.x += b.vx * dt; b.y += b.vy * dt; b.z += b.vz * dt;
  b.giro += Math.hypot(b.vx, b.vy) * dt * .12;
  if (b.rede > 0) {   // desce presa na rede
    b.rede -= dt;
    b.x *= .8; b.y *= .8; b.vx *= .8; b.vy *= .8; b.vz = Math.max(b.vz, -95);
  } else {
    const h = Math.hypot(b.x, b.y);
    if (ant > q.aroZ && b.z <= q.aroZ && h < q.aroR - 3.2 && b.vz < 0) { b.rede = .17; r = 'cesta'; }
    else if (h > .01) {   // aro
      const px = b.x / h * q.aroR, py = b.y / h * q.aroR, dx = b.x - px, dy = b.y - py, dz = b.z - q.aroZ, d = Math.hypot(dx, dy, dz), l = q.bolaR + .7;
      if (d < l && d > .01) {
        const nx = dx / d, ny = dy / d, nz = dz / d, v = b.vx * nx + b.vy * ny + b.vz * nz;
        b.x = px + nx * l; b.y = py + ny * l; b.z = q.aroZ + nz * l;
        if (v < 0) { b.vx -= 1.5 * v * nx; b.vy -= 1.5 * v * ny; b.vz -= 1.5 * v * nz; if (v < -18) { r = 'aro'; b.bateu = 1; } }
      }
    }
    if (b.vy < 0 && b.y < q.tabY + q.bolaR && b.y > q.tabY - 8 && Math.abs(b.x) < 25 && b.z > 60 && b.z < 98) { b.y = q.tabY + q.bolaR; b.vy *= -.58; r = r || 'tabela'; b.bateu = 1; }
  }
  if (b.z < q.bolaR) { b.z = q.bolaR; if (b.vz < -30) r = r || 'chao'; b.vz = Math.abs(b.vz) > 26 ? -b.vz * .7 : 0; b.vx *= .84; b.vy *= .84; b.quicou = 1; }
  if (Math.abs(b.x) > q.lx + 14) { b.x = Math.sign(b.x) * (q.lx + 14); b.vx *= -.55; }
  if (b.y > q.y1 + 10) { b.y = q.y1 + 10; b.vy *= -.55; }
  if (b.y < -22) { b.y = -22; b.vy *= -.55; }
  return r;
}

function vaiCair16(b0) {
  const b = { ...b0 };
  for (let i = 0; i < 300; i++) { if (passoBola16(b, 1 / 120) === 'cesta') return true; if (b.quicou) return false; }
  return false;
}

function comecaFinta16(Q, p, dx, dy) {
  if (p.folego < 12) { Q.ev.push(['semFolego', p.q]); return; }
  const d = Math.hypot(p.x, p.y) || 1, hx = -p.x / d, hy = -p.y / d, f = dx * hx + dy * hy, l = dx * -hy + dy * hx, n = Math.hypot(dx, dy);
  p.finta = n < .3 || f < -.55 ? 'pernas' : f > .72 ? 'giro' : 'crossover';
  const v = n < .3 ? 0 : p.finta === 'giro' ? 122 : p.finta === 'pernas' ? 96 : 112;
  p.fx = n < .3 ? 0 : dx / n * v; p.fy = n < .3 ? 0 : dy / n * v;
  p.ac = 'finta'; p.t = 0; p.prot = .46; p.folego -= 12; p.maoAntes = p.mao;
  if (p.finta !== 'giro') p.mao = -p.mao;
  Q.ev.push(['finta', p.q, p.finta]);
  const m = Q[outro16(p.q)];
  if (p.q === 'a' && Math.hypot(m.x - p.x, m.y - p.y) < 44 && Math.random() < Q.n.cai) { m.preso = Math.max(m.preso, .3 + Math.random() * .3); Q.ev.push(['quebrou', m.q]); }
}

function soltaBola16(Q, p) {
  const j = janela16(Q, p), dif = p.barra - IDEAL_X1, fora = Math.max(0, Math.abs(dif) - j / 2), d = Math.hypot(p.x, p.y);
  const m = marcacao16(Q, p), sinal = Math.sign(dif) || 1;
  const erro = fora ? sinal * Math.min(26, 3 + fora * 150) : 0;
  p.ac = 'solta'; p.t = 0;
  Q.ev.push(['solta', p.q, fora ? (m > .6 ? 'MARCADO' : dif < 0 ? 'CEDO' : 'TARDE') : 'NO TEMPO', fora]);
  lanca16(Q, p, erro, fora ? (Math.random() - .5) * 5 : 0, .62 + d / 330, 53);
  confereFinal16(Q, p);
}

// A cesta que decide vira cena. Só vale para o 17 e só quando a bola cairia mesmo.
function confereFinal16(Q, p) {
  if (p.q !== 'a' || Q.placar.a + Q.bola.vale < QUADRA16.alvo || Q.semCena) return;
  if (vaiCair16(Q.bola)) { Q.fase = 'final'; Q.ev.push(['final']); }
}

function comecaBandeja16(Q, p) {
  Object.assign(p, { ac: 'bandeja', t: 0, x0: p.x, y0: p.y, x1: (p.x < 0 ? -1 : 1) * Math.min(13, Math.abs(p.x)), y1: 13, soltou: 0 });
  Q.ev.push(['salto', p.q]);
}
function comecaEnterrada16(Q, p) {
  p.folego = Math.max(0, p.folego - 26);
  if (p.q === 'a' && Q.placar.a + 1 >= QUADRA16.alvo && !Q.semCena) { Q.bola.vale = 1; Q.fase = 'final'; Q.ev.push(['final']); return; }
  Object.assign(p, { ac: 'enterrada', t: 0, x0: p.x, y0: p.y, soltou: 0 });
  Q.ev.push(['salto', p.q]);
}
const podeEnterrar16 = p => p.ac === 'livre' && Math.hypot(p.x, p.y) < 82 && p.y > 14 && p.folego >= 26;

function tomaBola16(Q, q, como) {
  Q.ev.push([como, q]);
  poeSaida16(Q, q);
}

function passoJogador16(Q, p, c, dt) {
  const m = Q[outro16(p.q)], com = Q.dono === p.q, q = QUADRA16;
  p.t += dt;
  p.prot = Math.max(0, p.prot - dt);
  p.preso = Math.max(0, p.preso - dt);
  let vx = 0, vy = 0;
  p.marca = !com && !!c.marcar && p.ac === 'livre';
  if (p.ac === 'livre' && p.preso <= 0) {
    const n = Math.hypot(c.dx, c.dy), corre = c.correr && n > .3 && p.folego > 1 && !p.cansou;
    let v = corre ? 106 : p.marca ? 82 : 66;
    if (com) v *= .95;
    if (p.q === 'b') v *= Q.n.v;
    vx = c.dx * v; vy = c.dy * v;
    p.corre = corre;
    p.folego = cl(p.folego + (corre ? -27 : p.marca ? 6 : 17) * dt, 0, 100);
    if (p.folego <= 1) p.cansou = 1; else if (p.folego > 22) p.cansou = 0;
    if (com) {
      const d = Math.hypot(p.x, p.y);
      if (c.enterrada && podeEnterrar16(p)) return comecaEnterrada16(Q, p);
      if (c.drible) comecaFinta16(Q, p, c.dx, c.dy);
      else if (c.arremessar) {
        if (d < 58 && p.y > 8 && (n > .3 || d < 38)) comecaBandeja16(Q, p);
        else { p.ac = 'arma'; p.t = 0; p.barra = 0; Q.ev.push(['arma', p.q]); }
      }
    } else if (Q.fase === 'vivo' || Q.fase === 'voo') {
      if (c.bloquear) { p.ac = 'bloqueio'; p.t = 0; p.vz = 134; p.pulou = 0; Q.ev.push(['salto', p.q]); }
      else if (c.roubar && Q.dono === m.q) { p.ac = 'roubo'; p.t = 0; p.tentou = 0; Q.ev.push(['bote', p.q]); }
    }
  } else if (p.ac === 'finta') {
    vx = p.fx; vy = p.fy;
    if (p.t > .44) { p.ac = 'livre'; p.t = 0; }
  } else if (p.ac === 'arma') {
    p.barra += dt / ARMA_X1;
    if (!com) { p.ac = 'livre'; }
    else if ((!c.arremesso && p.barra > .16) || p.barra >= 1.1) soltaBola16(Q, p);
  } else if (p.ac === 'solta') {
    if (p.t > .5) { p.ac = 'livre'; p.t = 0; }
  } else if (p.ac === 'bandeja') {
    const k = cl(p.t / .56, 0, 1);
    p.x = p.x0 + (p.x1 - p.x0) * k; p.y = p.y0 + (p.y1 - p.y0) * k;
    p.z = p.t < .2 ? 0 : p.t < .74 ? 17 * Math.sin(Math.PI * (p.t - .2) / .54) : 0;
    if (!p.soltou && p.t > .49) {
      p.soltou = 1;
      const mc = marcacao16(Q, p), certo = Math.random() < cl(.95 - mc * (p.q === 'a' ? [.28, .4, .52][Q.dif] : .5) - (p.q === 'b' ? [.22, .1, .02][Q.dif] : 0), .15, 1);
      Q.ev.push(['solta', p.q, certo ? '' : 'MARCADO', certo ? 0 : .1]);
      lanca16(Q, p, certo ? 0 : 9 + Math.random() * 4, certo ? 0 : (Math.random() - .5) * 9, .46, 58 + p.z * .6);
      confereFinal16(Q, p);
    }
    if (p.t > .84) { p.ac = 'livre'; p.t = 0; p.z = 0; }
    return;
  } else if (p.ac === 'enterrada') {
    const k = cl((p.t - .16) / .4, 0, 1);
    p.x = p.x0 * (1 - k); p.y = p.y0 + (11 - p.y0) * k;
    p.z = p.t < .16 ? 0 : p.t < .56 ? 21 * Math.sin(Math.PI / 2 * k) : p.t < .92 ? 20 : Math.max(0, 20 - 175 * (p.t - .92) ** 2 * 6);
    if (!p.soltou && p.t > .56) {
      p.soltou = 1;
      const toco = m.ac === 'bloqueio' && m.z > 8 && Math.hypot(m.x - p.x, m.y - p.y) < 27 && Math.random() < (p.q === 'a' ? [.25, .4, .55][Q.dif] : .5);
      Object.assign(Q.bola, { x: 0, y: toco ? 14 : 0, z: q.aroZ + (toco ? 8 : -1), vx: 0, vy: 0, vz: -150, voo: 1, de: p.q, vale: 1, rede: toco ? 0 : .17, contou: 0, bateu: 1, quicou: 0 });
      Q.dono = null; Q.t = 0; Q.fase = 'voo';
      if (toco) { Object.assign(Q.bola, { vx: (Math.random() - .5) * 150, vy: 110, vz: 60 }); Q.ev.push(['toco', m.q]); }
      else { Q.ev.push(['enterrada', p.q]); fazCesta16(Q); }
    }
    if (p.t > 1.12) { p.ac = 'livre'; p.t = 0; p.z = 0; }
    return;
  } else if (p.ac === 'roubo') {
    vx = p.ux * 58 * (p.t < .2 ? 1 : 0); vy = p.uy * 58 * (p.t < .2 ? 1 : 0);
    if (!p.tentou && p.t > .14) {
      p.tentou = 1;
      const d = Math.hypot(m.x - p.x, m.y - p.y);
      if (Q.dono === m.q && d < 30 && m.prot <= 0 && ['livre', 'arma'].includes(m.ac)) {
        const base = p.q === 'a' ? Q.n.roubo17 : Q.n.rouba, sorte = base * (m.corre ? 1.12 : m.ac === 'arma' ? .5 : 1);
        if (Math.random() < sorte) return tomaBola16(Q, p.q, 'roubo');
      }
      p.preso = Math.max(p.preso, .62);
    }
    if (p.t > .42) { p.ac = 'livre'; p.t = 0; }
  } else if (p.ac === 'bloqueio') {
    if (p.t > .1) { p.vz -= GRAV_X1 * dt; p.z = Math.max(0, p.z + p.vz * dt); }
    if (p.t > .1 && p.t < .4) { vx = (c.dx || 0) * 34; vy = (c.dy || 0) * 34; }
    if (p.t > .3 && p.z <= 0) { p.ac = 'livre'; p.t = 0; p.preso = .16; }
  }
  p.x = cl(p.x + vx * dt, -q.lx, q.lx);
  p.y = cl(p.y + vy * dt, q.y0, q.y1);
  p.vx = vx; p.vy = vy;
  // para onde olha
  let ox, oy;
  if (com) [ox, oy] = p.ac === 'livre' && Math.hypot(vx, vy) > 14 ? [vx, vy] : p.ac === 'finta' && p.fx ? [p.fx, p.fy] : [-p.x, -p.y];
  else if (['solta', 'arma'].includes(p.ac)) [ox, oy] = [-p.x, -p.y];
  else if (p.corre && Math.hypot(vx, vy) > 40) [ox, oy] = [vx, vy];
  else [ox, oy] = [Q.dono ? m.x - p.x : Q.bola.x - p.x, Q.dono ? m.y - p.y : Q.bola.y - p.y];
  const n = Math.hypot(ox, oy);
  if (n > 2) { p.ux = ox / n; p.uy = oy / n; }
}

function fazCesta16(Q) {
  const b = Q.bola;
  if (b.contou) return;
  b.contou = 1;
  Q.placar[b.de] += b.vale;
  Q.ev.push(['cesta', b.de, b.vale]);
  Q.fase = 'cesta';
  Q.t = 0;
}

// Adversário: devolve os mesmos comandos que o jogador tem. Ele também depende do medidor.
function comandoIA16(Q, dt) {
  const { a, b, n, ia } = Q, c = { dx: 0, dy: 0 };
  const vai = (x, y, f = 1, perto = 4) => { const dx = x - b.x, dy = y - b.y, d = Math.hypot(dx, dy); if (d > perto) { c.dx = dx / d * f; c.dy = dy / d * f; } return d; };
  ia.t -= dt;
  if (Q.fase === 'voo' || !Q.dono) {   // corre para onde a bola vai cair
    const t = Math.max(0, (Q.bola.vz + Math.sqrt(Math.max(0, Q.bola.vz ** 2 + 2 * GRAV_X1 * Math.max(0, Q.bola.z - 30)))) / GRAV_X1);
    const d = vai(Q.bola.bateu ? Q.bola.x + Q.bola.vx * t : Math.sign(b.x || 1) * 16, Q.bola.bateu ? Q.bola.y + Q.bola.vy * t : 34, 1, 6);
    c.correr = d > 22;
    // tenta o toco logo depois que a bola sai
    if (Q.bola.de === 'a' && Q.bola.voo < .12 && ia.toco > 0 && (ia.toco -= dt) <= 0) c.bloquear = 1;
    else if (Q.bola.bateu && d < 13 && Q.bola.z < 74 && Q.bola.z > 44 && Q.bola.vz < 0 && Math.random() < dt * (3 + Q.dif * 3)) c.bloquear = 1;
    return c;
  }
  if (Q.dono === 'b') {
    const d = Math.hypot(b.x, b.y), da = Math.hypot(a.x - b.x, a.y - b.y);
    if (!ia.plano) {
      const s = Math.random(), lado = Math.random() < .5 ? -1 : 1;
      ia.plano = s < .46 ? 'entra' : s < .8 ? 'media' : 'longe';
      ia.t = n.pensa + Math.random() * .7;
      ia.fim = 6.5;
      const ang = lado * (.25 + Math.random() * .85), r = ia.plano === 'longe' ? 142 : 88 + Math.random() * 22;
      ia.x = Math.sin(ang) * r; ia.y = Math.cos(ang) * r + 10; ia.lado = lado;
    }
    ia.fim -= dt;
    if (b.ac === 'arma') { c.arremesso = b.barra < ia.solta; return c; }
    if (ia.t > 0) {   // estuda o marcador, quicando de um lado para o outro
      c.dx = Math.sin(Q.tempo * 2.3) * .55; c.dy = b.y > 214 ? -.3 : 0;
      return c;
    }
    const arma = () => { const g = () => Math.random() + Math.random() + Math.random() - 1.5; ia.solta = IDEAL_X1 + g() * 2 * n.mira; c.arremessar = c.arremesso = 1; };
    if (ia.plano === 'entra') {
      const lado = a.y < b.y && da < 40 ? Math.sign(b.x - a.x || ia.lado) : 0;
      vai(lado ? cl(b.x + lado * 40, -120, 120) : 0, lado ? b.y - 34 : 12, 1, 6);
      c.correr = b.folego > 30 || d < 80;
      if (da < 34 && b.prot <= 0 && Math.random() < dt * (1.4 + Q.dif * .9)) c.drible = 1;
      if (podeEnterrar16(b) && marcacao16(Q, b) < .5 && Math.random() < dt * 6 * n.enterra) c.enterrada = 1;
      else if (d < 52) arma();
      else if (ia.fim < 0) { ia.plano = 'media'; ia.x = b.x; ia.y = b.y; }
    } else {
      const falta = vai(ia.x, ia.y, .9, 7);
      c.correr = falta > 60 && da < 60;
      if (da < 30 && b.prot <= 0 && Math.random() < dt * (.9 + Q.dif * .7)) c.drible = 1;
      if ((falta < 9 && (marcacao16(Q, b) < .55 || ia.fim < 3.4)) || ia.fim < 0) arma();
    }
    return c;
  }
  // Marcação: fica entre a bola e o aro, com o atraso de reação do nível.
  const d = Math.hypot(a.x, a.y) || 1, folga = Math.min(d - 8, a.ac === 'arma' ? 15 : n.recuo + (a.corre ? 8 : 0));
  const k = 1 - Math.exp(-n.reage * dt);
  ia.vx += (a.x - a.x / d * folga - ia.vx) * k; ia.vy += (a.y - a.y / d * folga - ia.vy) * k;
  const falta = vai(ia.vx, ia.vy, 1, 3);
  if (falta < 14) { c.dx *= falta / 14; c.dy *= falta / 14; }
  c.correr = falta > 26 && b.folego > 12;
  c.marcar = !c.correr;
  const da = Math.hypot(a.x - b.x, a.y - b.y);
  if (a.ac === 'arma' || a.ac === 'bandeja' || a.ac === 'enterrada') {
    if (!ia.viu) { ia.viu = 1; ia.toco = Math.random() < n.bloqueia ? n.tempoBloqueio * (a.ac === 'arma' ? .8 + Math.random() * 1.1 : .35 + Math.random() * .5) : 0; }
    if (ia.toco > 0 && da < 46 && (ia.toco -= dt) <= 0) c.bloquear = 1;
  } else ia.viu = ia.toco = 0;
  if ((ia.roubo -= dt) < 0) { ia.roubo = n.cadaRoubo * (.7 + Math.random() * .6); if (da < 27 && a.ac === 'livre' && a.prot <= 0) c.roubar = 1; }
  return c;
}

function passoPartida16(Q, c, dt) {
  const { a, b } = Q, q = QUADRA16;
  Q.t += dt; Q.tempo += dt;
  if (Q.fase === 'final' || Q.fase === 'fim') return;
  if (Q.fase === 'saida') {   // os dois voltam para os lugares e o defensor entrega a bola
    const o = Q[Q.posse], m = Q[outro16(Q.posse)];
    let falta = 0;
    for (const [p, x, y] of [[o, 0, 196], [m, 0, 150]]) {
      const dx = x - p.x, dy = y - p.y, d = Math.hypot(dx, dy), v = 128 * dt;
      falta = Math.max(falta, d);
      p.t += dt; p.folego = Math.min(100, p.folego + 30 * dt); p.corre = d > 30;
      if (d <= v) { p.x = x; p.y = y; p.vx = p.vy = 0; p.ux = 0; p.uy = p === o ? -1 : 1; } else { p.x += dx / d * v; p.y += dy / d * v; p.vx = dx / d * 128; p.vy = dy / d * 128; p.ux = dx / d; p.uy = dy / d; }
    }
    if (falta > 1) { Q.t = Math.min(Q.t, .3); Object.assign(Q.bola, { x: m.x + m.ux * 6, y: m.y + m.uy * 6 + 1, z: 25, vx: 0, vy: 0, vz: 0 }); return; }
    if (Q.t < .62) { m.ac = 'passe'; Object.assign(Q.bola, { x: m.x, y: m.y + 7, z: 26 }); return; }
    const k = cl((Q.t - .62) / .3, 0, 1);
    Object.assign(Q.bola, { x: 0, y: 157 + 32 * k, z: 27 + Math.sin(k * Math.PI) * 6 });
    if (k >= 1) { m.ac = 'livre'; m.t = 0; Q.dono = Q.posse; Q.fase = 'vivo'; Q.t = 0; Q.ia.vx = b.x; Q.ia.vy = b.y; Q.ia.plano = ''; Q.ev.push(['vivo', Q.posse]); }
    return;
  }
  if (Q.fase === 'cesta') {
    if (Q.dono === null) { const r = passoBola16(Q.bola, dt); if (r === 'chao') Q.ev.push(['chao']); }
    for (const p of [a, b]) {
      if (p.ac === 'enterrada') passoJogador16(Q, p, { dx: 0, dy: 0 }, dt);
      else { p.t += dt; p.z = Math.max(0, p.z - 130 * dt); p.vx = p.vy = 0; const novo = p.q === Q.bola.de ? 'festa' : 'triste'; if (Q.t > .35 && p.ac !== novo) { p.ac = novo; p.t = 0; p.ux = 0; p.uy = 1; } }
    }
    if (Q.t > (Q.placar[Q.bola.de] >= q.alvo ? 1.9 : 1.55)) {
      if (Q.placar[Q.bola.de] >= q.alvo) { Q.fase = 'fim'; Q.ev.push(['fim', Q.bola.de]); } else poeSaida16(Q, outro16(Q.bola.de));
    }
    return;
  }
  const cb = comandoIA16(Q, dt);
  passoJogador16(Q, a, c, dt);
  if (Q.fase === 'vivo' || Q.fase === 'voo') passoJogador16(Q, b, cb, dt);
  if (Q.fase === 'saida' || Q.fase === 'final') return;
  // corpos não se atravessam
  const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || .01;
  if (d < 17 && a.z < 6 && b.z < 6) {
    const f = (17 - d) / 2, com = Q.dono, pa = com === 'a' ? 1.3 : com === 'b' ? .7 : 1;
    a.x -= dx / d * f * pa; a.y -= dy / d * f * pa; b.x += dx / d * f * (2 - pa); b.y += dy / d * f * (2 - pa);
    for (const p of [a, b]) { p.x = cl(p.x, -q.lx, q.lx); p.y = cl(p.y, q.y0, q.y1); }
  }
  if (Q.fase === 'voo') {
    const bo = Q.bola;
    bo.voo += dt;
    for (let i = 0; i < 2 && Q.fase === 'voo'; i++) {
      const r = passoBola16(bo, dt / 2);
      if (r === 'cesta') fazCesta16(Q); else if (r) Q.ev.push([r]);
    }
    if (Q.fase !== 'voo') return;
    const m = Q[outro16(bo.de)];
    if (!bo.tocada && bo.voo < .34 && !bo.bateu && m.ac === 'bloqueio' && m.z > 5 && Math.hypot(m.x - bo.x, m.y - bo.y) < 19 && Math.abs(bo.z - 47 - m.z) < 13) {
      const s = Math.random() * 1.4 - .7; Object.assign(bo, { vx: bo.vx * -.3 + s * 120, vy: Math.abs(bo.vy) * .5 + 60, vz: 40, tocada: 1, bateu: 1 }); Q.ev.push(['toco', m.q]);
    }
    if (bo.bateu || bo.quicou) {
      let melhor = null, dm = 1e9;
      for (const p of [a, b]) { const e = Math.hypot(p.x - bo.x, p.y - bo.y); if (e < 16 && bo.z < 46 + p.z && bo.voo > .2 && !['solta', 'enterrada', 'bandeja'].includes(p.ac) && p.preso <= 0 && e < dm) { dm = e; melhor = p; } }
      if (melhor) {
        if (melhor.q === bo.de) { Q.dono = melhor.q; Q.fase = 'vivo'; Object.assign(melhor, { ac: 'livre', t: 0, z: 0 }); Q.ia.plano = ''; Q.ev.push(['rebote', melhor.q]); }
        else tomaBola16(Q, melhor.q, 'rebote');
        bo.quicou = bo.tocada = 0;
      }
    }
    if (bo.voo > 7) poeSaida16(Q, outro16(bo.de));
  } else bola16Limpa(Q.bola);
}
const bola16Limpa = b => { b.quicou = b.tocada = b.bateu = 0; };
