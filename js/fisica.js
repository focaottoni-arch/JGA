// Física pura (sem desenho nem som): roda a 60 passos por segundo.
// Unidades: pixels e passos. y cresce para baixo.
const W = 320, H = 180, T = 16;

const F = {
  max: 2.05, acel: .28, atrito: .32, acelAr: .2, atritoAr: .1,
  pulo: 5.2, g: .24, queda: .385, qmax: 5.6, corte: .45,   // pulo cheio ~3,4 blocos
  coiote: 6, buffer: 8,
  alcance: 100, dash: 4.4, tdash: 11, mola: 7.3,
};

function tile(N, x, y) {
  if (x < 0 || x >= N.w) return 1;
  if (y < 0 || y >= N.h) return 0;
  return N.m[y * N.w + x];
}
const solido = c => c === 1 || c === 5;

function bate(N, x, y, w, h) {
  const x1 = Math.floor((x + w - .001) / T), y1 = Math.floor((y + h - .001) / T);
  for (let j = Math.floor(y / T); j <= y1; j++)
    for (let i = Math.floor(x / T); i <= x1; i++) if (solido(tile(N, i, j))) return true;
  return false;
}

function posPlat(a, t) {
  const s = Math.sin((t + a.fase) * Math.PI * 2 / a.per);
  return { x: a.x + a.ax * s, y: a.y + a.ay * s };
}

function novoJogador(x, y) {
  return { x, y, w: 10, h: 12, vx: 0, vy: 0, d: 1, chao: false, parede: false, plat: -1, desce: 0,
    buf: 0, coi: 0, ar: 0, pd: 1, td: 0, cd: 0, trava: 0, pulando: false, g: -1, L: 0, L0: 0,
    hab1: false, hab2: false, alcance: F.alcance, ev: [] };
}

// Move um corpo por eixo, com colisão, plataforma de mão única e correção de quina.
function mover(p, N, dx, dy, t) {
  p.parede = false;
  p.x += dx;
  if (dx && bate(N, p.x, p.y, p.w, p.h)) {
    p.x = dx > 0 ? Math.floor((p.x + p.w - .001) / T) * T - p.w : (Math.floor(p.x / T) + 1) * T;
    p.parede = true;
  }
  const antes = p.y + p.h;
  p.y += dy; p.chao = false; p.plat = -1;
  if (dy < 0) {
    if (bate(N, p.x, p.y, p.w, p.h)) {
      for (let n = 1; n <= 4; n++) for (const s of [-1, 1])
        if (!bate(N, p.x + s * n, p.y, p.w, p.h)) { p.x += s * n; return; }
      p.y = (Math.floor(p.y / T) + 1) * T; p.vy = 0;
    }
    return;
  }
  const fundo = p.y + p.h;
  if (bate(N, p.x, p.y, p.w, p.h)) {
    p.y = Math.floor((fundo - .001) / T) * T - p.h; p.chao = true; p.vy = 0; return;
  }
  if (p.desce > 0) return;
  const r = Math.floor((fundo - .001) / T), topo = r * T;
  if (antes <= topo + .01)
    for (let i = Math.floor(p.x / T); i <= Math.floor((p.x + p.w - .001) / T); i++)
      if (tile(N, i, r) === 2) { p.y = topo - p.h; p.chao = true; p.vy = 0; return; }
  if (t !== undefined) for (let i = 0; i < N.plats.length; i++) {
    const b = posPlat(N.plats[i], t);
    if (p.x + p.w > b.x && p.x < b.x + 32 && antes <= b.y + 3 && fundo >= b.y) {
      p.y = b.y - p.h; p.chao = true; p.vy = 0; p.plat = i; return;
    }
  }
}

function visao(N, x0, y0, x1, y1) {
  const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) / 6);
  for (let i = 1; i < n; i++) if (solido(tile(N, Math.floor((x0 + (x1 - x0) * i / n) / T), Math.floor((y0 + (y1 - y0) * i / n) / T)))) return false;
  return true;
}

// Gancho mais convidativo: perto, acima, de preferência à frente.
function alvo(p, N) {
  let m = -1, nota = 1e9; const cx = p.x + 5, cy = p.y + 4;
  for (let i = 0; i < N.ganchos.length; i++) {
    const h = N.ganchos[i], dx = h.x - cx, dy = h.y - cy, d = Math.hypot(dx, dy);
    if (d > p.alcance || dy > 0 || d < 12) continue;
    const s = d + (dx * p.d < -6 ? 70 : 0);
    if (s < nota && visao(N, cx, cy, h.x, h.y)) { nota = s; m = i; }
  }
  return m;
}

function soltar(p) {
  p.g = -1; p.pd = 1; p.ar = p.hab2 ? 1 : 0;
  p.vx = Math.max(-4.6, Math.min(4.6, p.vx * 1.15));
  if (p.vy < 1) p.vy = Math.max(-5.6, p.vy - 1.4);
}

// Entrada: x -1|0|1, baixo, pulo/fio (segurando), pP/fP/dP (apertou agora)
function passo(p, N, i, t) {
  const ev = p.ev; ev.length = 0;
  if (p.plat >= 0) {
    const a = posPlat(N.plats[p.plat], t - 1), b = posPlat(N.plats[p.plat], t), q = p.plat;
    p.x += b.x - a.x; if (bate(N, p.x, p.y, p.w, p.h)) p.x -= b.x - a.x;
    p.y += b.y - a.y; p.plat = q;
  }
  if (i.pP) p.buf = F.buffer; else if (p.buf > 0) p.buf--;
  if (p.chao) { p.coi = F.coiote; p.ar = p.hab2 ? 1 : 0; p.pd = 1; } else if (p.coi > 0) p.coi--;
  if (p.trava > 0) p.trava--; if (p.cd > 0) p.cd--; if (p.desce > 0) p.desce--;
  const ix = p.trava ? 0 : i.x, noChao = p.chao;
  if (ix && p.td <= 0) p.d = ix;

  if (i.dP && p.hab1 && p.pd && !p.cd && p.td <= 0) {
    p.td = F.tdash; p.pd = 0; p.cd = 24; p.g = -1; p.pulando = false; ev.push('dash');
  }
  if (i.fP && p.td <= 0 && p.g < 0) {
    const a = alvo(p, N);
    if (a >= 0) {
      const h = N.ganchos[a];
      p.g = a; p.L = p.L0 = Math.hypot(h.x - p.x - 5, h.y - p.y - 4); p.pulando = false; ev.push('gancho');
    } else ev.push('fio');
  }

  if (p.g >= 0) {
    if (p.buf > 0) {
      soltar(p); p.vy = Math.min(p.vy, -4.5); p.buf = 0; p.pulando = true; ev.push('pulo');
    } else if (!i.fio) { soltar(p); ev.push('solta'); }
    else {
      const h = N.ganchos[p.g], cx = p.x + 5, cy = p.y + 4, alvoL = Math.max(34, p.L0 * .74);
      if (p.L > alvoL) p.L = Math.max(alvoL, p.L - 1.3);
      p.vx = (p.vx + ix * .11) * .996; p.vy += F.g;
      let nx = cx + p.vx, ny = cy + p.vy; const d = Math.hypot(nx - h.x, ny - h.y);
      if (d > p.L) { nx = h.x + (nx - h.x) * p.L / d; ny = h.y + (ny - h.y) * p.L / d; }
      p.vx = nx - cx; p.vy = ny - cy;
      const v = Math.hypot(p.vx, p.vy); if (v > 5.4) { p.vx *= 5.4 / v; p.vy *= 5.4 / v; }
      mover(p, N, p.vx, p.vy, t); if (p.parede) p.vx *= -.35;
      return;
    }
  }

  if (p.td > 0) {
    p.td--; p.vx = p.d * F.dash; p.vy = 0;
    if (p.buf > 0 && p.coi > 0) { p.td = 0; p.vx = p.d * 3.5; }
    else { mover(p, N, p.vx, 0, t); if (p.parede) { p.td = 0; p.vx = 0; } if (!p.td) p.vx = p.d * 2.4; return; }
  }

  const gelo = N.gelo && noChao && p.plat < 0, lim = F.max;
  if (ix) {
    const a = noChao ? (gelo ? .085 : F.acel) : F.acelAr;
    if (p.vx * ix > lim) p.vx -= ix * (noChao ? .12 : .025);
    else p.vx = ix > 0 ? Math.min(lim, p.vx + a) : Math.max(-lim, p.vx - a);
  } else {
    const a = p.trava ? .03 : noChao ? (gelo ? .03 : F.atrito) : F.atritoAr;
    p.vx = Math.abs(p.vx) <= a ? 0 : p.vx - Math.sign(p.vx) * a;
  }

  if (p.buf > 0) {
    const pe = Math.floor((p.y + p.h + 2) / T);
    const mao = noChao && i.baixo && p.plat < 0 && !solido(tile(N, Math.floor(p.x / T), pe)) && !solido(tile(N, Math.floor((p.x + p.w - .01) / T), pe));
    if (mao) { p.desce = 10; p.buf = 0; p.coi = 0; }
    else if (p.coi > 0) { p.vy = -F.pulo; p.buf = p.coi = 0; p.pulando = true; ev.push('pulo'); }
    else if (p.ar > 0) { p.vy = -4.7; p.ar--; p.buf = 0; p.pulando = true; ev.push('pulo2'); }
  }
  if (p.pulando && p.vy < 0 && !i.pulo) { p.vy *= F.corte; p.pulando = false; }
  if (p.vy >= 0) p.pulando = false;
  let g = p.vy > 0 ? F.queda : F.g;
  if (i.pulo && Math.abs(p.vy) < .7) g *= .5;
  p.vy = Math.min(F.qmax, p.vy + g);
  const q = p.vy;
  mover(p, N, p.vx, p.vy, t);
  if (p.parede) p.vx = 0;
  if (p.chao && !noChao) ev.push(q > 3.4 ? 'pousoForte' : 'pouso');
  for (const m of N.molas) if (q > 0 && p.x + p.w > m.x + 1 && p.x < m.x + 15 && p.y + p.h > m.y + 5 && p.y < m.y + 14) {
    p.vy = -F.mola; p.y = m.y + 5 - p.h; p.chao = false; p.pulando = false; p.pd = 1; p.ar = p.hab2 ? 1 : 0; m.t = 14; ev.push('mola');
  }
}

// 0 = tudo bem, 1 = espeto, 2 = caiu / líquido
function perigo(p, N) {
  if (p.y > N.h * T + 8) return 2;
  for (let j = Math.floor(p.y / T); j <= Math.floor((p.y + p.h) / T); j++)
    for (let i = Math.floor(p.x / T); i <= Math.floor((p.x + p.w) / T); i++) {
      const c = i < 0 || i >= N.w ? 0 : tile(N, i, j), x = i * T, y = j * T;
      if (c === 6 && p.y + p.h > y + 6) return 2;
      if (c === 3 && p.x + p.w > x + 3 && p.x < x + 13 && p.y + p.h > y + 7 && p.y < y + 16) return 1;
    }
  return 0;
}
