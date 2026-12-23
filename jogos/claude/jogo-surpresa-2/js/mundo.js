// Geração do mundo (pura, sem desenho). Tudo em blocos de 8 px; y cresce para baixo; 1 bloco = 1 metro.
const T = 8, LW = 120, ZH = 120, NZ = 5, LH = ZH * NZ, DOCA = { x: 142, y: 8 };
function rngDe(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// m: 0 água, 1 rocha, 2 rocha rachada (abre com bomba)
function gerar(seed, abertos = []) {
  const r = rngDe(seed), m = new Uint8Array(LW * LH).fill(1), salas = [], est = [], cofres = [], rr = (a, b) => a + r() * (b - a);
  const cava = (cx, cy, rx, ry, v = 0, so) => { for (let y = Math.floor(cy - ry); y <= cy + ry; y++) for (let x = Math.floor(cx - rx); x <= cx + rx; x++) { if (x < 2 || y < 0 || x >= LW - 2 || y >= LH) continue; if (((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1 && (so === undefined || m[y * LW + x] === so)) m[y * LW + x] = v; } };
  const tunel = (x0, y0, x1, y1, a, v = 0, so) => { const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0)) || 1, f = r() * 9; for (let i = 0; i <= n; i++) { const k = i / n, q = v ? a : a + Math.sin(i * .31 + f) * 1.1, o = v ? 0 : Math.sin(i * .17 + f) * 3 * Math.sin(k * Math.PI); cava(x0 + (x1 - x0) * k + o, y0 + (y1 - y0) * k, q, q, v, so); } };
  const livre = [.55, .5, .5, .47, .48], ent = [34]; for (let z = 1; z <= NZ; z++) ent.push(rr(22, 98));
  for (let z = 0; z < NZ; z++) {
    const y0 = z * ZH; for (let y = y0 + 4; y < y0 + ZH - 4; y++) for (let x = 2; x < LW - 2; x++) m[y * LW + x] = r() < livre[z] ? 0 : 1;
    for (let k = 0; k < 5; k++) { const c = m.slice(y0 * LW, (y0 + ZH) * LW), q = (x, y) => x < 0 || y < 0 || x >= LW || y >= ZH ? 1 : c[y * LW + x]; for (let y = 4; y < ZH - 4; y++) for (let x = 2; x < LW - 2; x++) { let n = 0; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) n += q(x + i, y + j); m[(y0 + y) * LW + x] = n >= 5 ? 1 : 0; } }
    const pts = [[ent[z], y0 + (z ? 0 : 12)]]; for (let i = 1; i < 5; i++) pts.push([rr(18, 102), y0 + (z ? 0 : 6) + i * 23]); pts.push([ent[z + 1], y0 + ZH - 1]);
    for (let i = 0; i < 4; i++) { const x = rr(14, 106), y = y0 + 20 + i * 22 + rr(-5, 5); cava(x, y, 7, 7, 1); cava(x, y, 3.6, 3.2); let b = pts[1], d = 1e9; for (const p of pts) { const q = Math.hypot(p[0] - x, p[1] - y); if (q < d) { d = q; b = p; } } tunel(x, y, b[0], b[1], 2.4, 2, 1); cofres.push({ x, y, z }); }
    const px = pts[4][0], cx = px < 60 ? rr(84, 98) : rr(22, 36), cy = y0 + 88; for (const c of cofres) if (c.z === z && Math.abs(c.x - cx) < 25 && Math.abs(c.y - cy) < 18) c.fora = 1;
    cava(cx, cy, 21, 14, 1); for (let i = 0; i < 5; i++) tunel(...pts[i], ...pts[i + 1], rr(3.6, 5));
    cava(cx, cy, 18, 11); tunel(px, pts[4][1], cx, cy, 4); salas.push({ x: cx * T, y: cy * T, rx: 18 * T, ry: 11 * T });
    if (z) { cava(pts[1][0], pts[1][1], 6, 5); est.push({ x: pts[1][0] * T, y: pts[1][1] * T, z }); }
  }
  for (let y = 0; y < 10; y++) for (let x = 2; x < LW - 2; x++) m[y * LW + x] = 0;
  for (let y = 0; y < 34; y++) for (let x = 0; x < 13 + Math.sin(y * .5) * 1.5 + y * .12; x++) m[y * LW + x] = 1;
  for (let y = 0; y < LH; y++) for (const x of [0, 1, LW - 2, LW - 1]) m[y * LW + x] = 1;
  for (let x = 0; x < LW; x++) for (let y = LH - 4; y < LH; y++) m[y * LW + x] = 1;
  for (const i of abertos) if (m[i] === 2) m[i] = 0;
  // folga: o centro cabe se os 9 blocos em volta estão livres
  const folga = racha => { const f = new Uint8Array(LW * LH); for (let y = 1; y < LH - 1; y++) for (let x = 1; x < LW - 1; x++) { let ok = 1; for (let j = -1; j <= 1 && ok; j++) for (let i = -1; i <= 1; i++) { const c = m[(y + j) * LW + x + i]; if (c === 1 || (c === 2 && !racha)) { ok = 0; break; } } f[y * LW + x] = ok; } return f; };
  const inunda = f => { const v = new Uint8Array(LW * LH), p = [2 * LW + 18]; v[p[0]] = 1; while (p.length) { const i = p.pop(); for (const d of [1, -1, LW, -LW]) if (f[i + d] && !v[i + d]) { v[i + d] = 1; p.push(i + d); } } return v; };
  const alc2 = inunda(folga(1)), viz = new Uint8Array(LW * LH);
  for (let i = LW; i < LW * (LH - 1); i++) if (alc2[i]) for (const d of [0, 1, -1, LW, -LW, LW + 1, LW - 1, 1 - LW, -1 - LW]) viz[i + d] = 1;
  for (let i = 0; i < m.length; i++) if (!m[i] && !viz[i] && i >= LW * 10) m[i] = 1;
  const alc = inunda(folga(0));
  return { seed, m, salas, est, cofres: cofres.filter(c => !c.fora && alc2[Math.floor(c.y) * LW + Math.floor(c.x)]), alc, alc2 };
}
const bloco = (M, x, y) => x < 0 || x >= LW || y >= LH ? 1 : y < 0 ? 0 : M.m[y * LW + x];
const duro = (M, px, py) => bloco(M, Math.floor(px / T), Math.floor(py / T)) > 0;
function caixa(M, x, y, w, h) { // centro + meias-medidas
  for (let j = Math.floor((y - h) / T); j <= Math.floor((y + h - .01) / T); j++) for (let i = Math.floor((x - w) / T); i <= Math.floor((x + w - .01) / T); i++) if (bloco(M, i, j)) return true; return false;
}
function vePonto(M, x0, y0, x1, y1) { const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) / 5); for (let i = 1; i < n; i++) if (duro(M, x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n)) return false; return true; }

const TES = {
  concha: { n: 'Concha', v: 6, z: 0 }, perola: { n: 'Pérola', v: 15, z: 0, raro: 1 }, coral: { n: 'Coral rubro', v: 14, z: 1 }, ambar: { n: 'Âmbar', v: 32, z: 1, raro: 1 },
  moeda: { n: 'Moeda antiga', v: 30, z: 2 }, relogio: { n: 'Relógio de bolso', v: 68, z: 2, raro: 1 }, cristal: { n: 'Cristal azul', v: 60, z: 3 }, opala: { n: 'Opala viva', v: 130, z: 3, raro: 1 },
  osso: { n: 'Osso estelar', v: 110, z: 4 }, negra: { n: 'Estrela negra', v: 230, z: 4, raro: 1 },
};
// O que habita cada mergulho. Garrafas (12) são fixas; o resto muda a cada descida.
const GARZ = [0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4];
function povoar(M, seed, temGar) {
  const r = rngDe(seed), rf = rngDe(M.seed + 77), out = [], cel = []; for (let z = 0; z < NZ; z++) { const l = []; for (let y = Math.max(16, z * ZH + 5); y < (z + 1) * ZH - 5; y++) for (let x = 3; x < LW - 3; x++) if (M.alc[y * LW + x]) l.push([x, y]); cel.push(l); }
  const pos = (z, rn, longe = 0) => { const s = M.salas[z]; for (let k = 0; k < 80; k++) { const c = cel[z][rn() * cel[z].length | 0]; const X = c[0] * T + 4, Y = c[1] * T + 4; if (Math.abs(X - s.x) < s.rx + 16 && Math.abs(Y - s.y) < s.ry + 16) continue; if (longe && (M.est.some(e => Math.hypot(e.x - X, e.y - Y) < 90) || Math.hypot(X - DOCA.x, Y - DOCA.y) < 130)) continue; if (longe && out.some(o => o.e && Math.hypot(o.x - X, o.y - Y) < 42)) continue; return { x: X, y: Y }; } return { x: cel[z][0][0] * T + 4, y: cel[z][0][1] * T + 4 }; };
  const gar = []; GARZ.forEach((z, i) => { const cs = M.cofres.filter(c => c.z === z), n = GARZ.slice(0, i).filter(a => a === z).length; const p = n && cs[n - 1] ? { x: cs[n - 1].x * T, y: cs[n - 1].y * T } : pos(z, rf); gar.push(p); if (!temGar.includes(i)) out.push({ k: 'garrafa', n: i, ...p }); });
  for (let z = 0; z < NZ; z++) { const t = Object.keys(TES).filter(k => TES[k].z === z); for (let i = 0; i < 26; i++) out.push({ k: 'tes', t: t[r() < .22 ? 1 : 0], ...pos(z, r, 1) }); for (const c of M.cofres) if (c.z === z) for (let i = 0; i < 3; i++) out.push({ k: 'tes', t: t[1], x: c.x * T + (i - 1) * 13, y: c.y * T + (i === 1 ? 9 : 3) }); for (let i = 0; i < 9; i++) out.push({ k: 'bolha', ...pos(z, r) }); }
  ESP.forEach((e, i) => { if (e.g) return; for (let n = 0; n < e.qt; n++) { const p = pos(e.z, r, 1); for (let c = 0; c < (e.gr || 1); c++) out.push({ k: 'ser', e: 1, i, x: p.x + (c ? r() * 20 - 10 : 0), y: p.y + (c ? r() * 14 - 7 : 0), hx: p.x, hy: p.y }); } });
  return out;
}

// Espécies: qt = quantas aparecem, gr = grupo, m = comportamento, host = machuca, luz = brilho próprio
const ESP = [
  { id: 'sardinha', n: 'Sardinha-prata', z: 0, m: 'cardume', qt: 4, gr: 6, v: .9, p: 15, d: 'Anda em bando porque sozinha ela esquece para onde ia.' },
  { id: 'donzela', n: 'Donzela-laranja', z: 0, m: 'calmo', qt: 6, v: .5, p: 15, d: 'Mora sempre na mesma pedra. Paga aluguel em bolhas.' },
  { id: 'agua', n: 'Água-viva', z: 0, m: 'deriva', qt: 7, hp: 2, host: 1, v: .4, p: 20, luz: 14, d: 'Não tem cérebro e mesmo assim chegou aos 500 milhões de anos.' },
  { id: 'ourico', n: 'Ouriço', z: 0, m: 'fixo', qt: 8, hp: 3, host: 1, v: 0, p: 20, d: 'Não quer briga. Só quer que ninguém chegue perto.' },
  { id: 'cavalo', n: 'Cavalo-marinho', z: 1, m: 'calmo', qt: 6, v: .3, p: 35, d: 'O pai é quem carrega os filhotes. E nunca reclama.' },
  { id: 'tartaruga', n: 'Tartaruga velha', z: 1, m: 'calmo', qt: 3, v: .45, p: 45, d: 'Tem uma marca de tinta no casco: um pequeno farol desenhado.' },
  { id: 'barracuda', n: 'Barracuda', z: 1, m: 'caca', qt: 6, hp: 3, host: 1, v: 1.25, p: 40, d: 'Escuta o sonar de longe e vem conferir. Com os dentes.' },
  { id: 'moreia', n: 'Moreia', z: 1, m: 'toca', qt: 7, hp: 4, host: 1, v: 0, p: 40, d: 'Se o buraco parece vazio, não está.' },
  { id: 'fantasma', n: 'Peixe-fantasma', z: 2, m: 'cardume', qt: 4, gr: 4, v: .6, p: 60, luz: 8, d: 'Transparente. Dá para ver o que ele almoçou.' },
  { id: 'tubarao', n: 'Tubarão-martelo', z: 2, m: 'caca', qt: 5, hp: 7, host: 1, v: 1.5, p: 75, d: 'Enxerga nos dois lados ao mesmo tempo. Menos o próprio nariz.' },
  { id: 'mina', n: 'Mina esquecida', z: 2, m: 'mina', qt: 6, hp: 1, host: 1, v: 0, p: 60, d: 'Não é um bicho. Mas alguém a deixou aqui, e ela ainda espera.' },
  { id: 'enguia', n: 'Enguia elétrica', z: 2, m: 'choque', qt: 6, hp: 5, host: 1, v: .55, p: 70, luz: 10, d: 'Solta uma descarga a cada poucos segundos. Conte o ritmo.' },
  { id: 'lanterninha', n: 'Peixe-lanterninha', z: 3, m: 'cardume', qt: 5, gr: 5, v: .7, p: 110, luz: 12, d: 'Cada um acende um pouquinho. Juntos, parecem uma rua.' },
  { id: 'tamboril', n: 'Tamboril', z: 3, m: 'isca', qt: 7, hp: 8, host: 1, v: 1.9, p: 130, d: 'Nem tudo que brilha é tesouro.' },
  { id: 'lula', n: 'Lula-vampira', z: 3, m: 'tinta', qt: 5, hp: 6, host: 1, v: .8, p: 130, d: 'A tinta dela apaga lanternas por alguns segundos. Longos segundos.' },
  { id: 'medusa', n: 'Coroa-do-abismo', z: 3, m: 'deriva', qt: 6, hp: 6, host: 1, v: .5, p: 120, luz: 26, d: 'Linda. Deixe-a passar.' },
  { id: 'isopode', n: 'Isópode-gigante', z: 4, m: 'calmo', qt: 6, v: .25, p: 200, d: 'Pode ficar cinco anos sem comer. Você, não.' },
  { id: 'sombra', n: 'Sombra', z: 4, m: 'sombra', qt: 8, hp: 7, host: 1, v: 1.15, p: 240, d: 'Só se mexe quando ninguém está iluminando.' },
  { id: 'vela', n: 'Vela-do-fundo', z: 4, m: 'cardume', qt: 5, gr: 3, v: .4, p: 200, luz: 16, d: 'Pequenas chamas frias. Seguem qualquer luz que se sinta sozinha.' },
  { id: 'lancinha', n: 'Peixe-lança', z: 4, m: 'caca', qt: 6, hp: 9, host: 1, v: 1.85, p: 220, d: 'Cego, rápido e muito, muito bom de ouvido.' },
  { id: 'g0', g: 1, n: 'Baiacu-Rei', z: 0, p: 80, d: 'Espeta quando cheio. Frágil quando vazio.' },
  { id: 'g1', g: 1, n: 'Caranguejo-Catedral', z: 1, p: 160, d: 'Carrega uma torre nas costas e cansa depois de pular.' },
  { id: 'g2', g: 1, n: 'Polvo do Galeão', z: 2, p: 300, d: 'Só abre o olho para ver o que sobrou.' },
  { id: 'g3', g: 1, n: 'Tubarão-Cego', z: 3, p: 500, d: 'Ataca o último som que ouviu. Paredes não fazem som.' },
  { id: 'g4', g: 1, n: 'Aquela que tem medo', z: 4, p: 900, d: 'Ela não queria machucar ninguém. Só não queria ficar no escuro.' },
];
