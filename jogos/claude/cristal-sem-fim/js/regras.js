// Regras do Cristal Sem Fim. Nada aqui desenha: o robô de teste usa este arquivo sozinho.
const rnd = (a, b) => a + Math.random() * (b - a), cl = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t, TAU = Math.PI * 2;
// personagem: nome, título, preço base, energia por segundo, cor do golpe, ritmo, quadro do golpe
const P = [['ravi', 'Ravi', 'Punho teimoso', 15, .1, '#ff6c6c', .5, 3], ['taina', 'Tainá', 'Capoeirista', 100, 1, '#ffb45c', .8, 4], ['otto', 'Otto', 'Boxeador gentil', 1100, 8, '#ff8c78', .9, 3], ['livia', 'Lívia', 'Manoplas de trovão', 12e3, 47, '#8cdcff', .75, 3], ['zefiro', 'Zéfiro', 'Espada do vento', 13e4, 260, '#a8f0dc', .7, 3], ['samira', 'Samira', 'Adagas do deserto', 14e5, 1400, '#ffd88c', .5, 3], ['bento', 'Dom Bento', 'Mestre do bastão', 2e7, 7800, '#e8c890', 1.1, 3], ['kenzo', 'Kenzo', 'Arqueiro de espírito', 33e7, 44e3, '#c8a4ff', 1, 3], ['nerissa', 'Nerissa', 'Maga dos espelhos', 51e8, 26e4, '#a4f4f4', 1.1, 3], ['velda', 'Velda', 'Foice do luto', 75e9, 16e5, '#ff74a4', 1.2, 3], ['icaro', 'Ícaro', 'Asas de lâmina', 1e12, 1e7, '#fff0a8', .8, 3], ['aurelio', 'Aurélio', 'Rei sem trono', 14e12, 65e6, '#ffc85c', 1.3, 3]].map((q, i) => ({ i, id: q[0], n: q[1], f: q[2], b: q[3], e: q[4], c: q[5], v: q[6], q: q[7] }));
// treino de cada personagem: dobra a energia dele. [quantos precisa, preço em relação ao base, nome]
const TR = [[1, 10, 'Aquecimento'], [5, 50, 'Treino duro'], [25, 500, 'Técnica secreta'], [50, 5e4, 'Fúria'], [100, 5e6, 'Despertar'], [150, 5e8, 'Sem limite'], [200, 5e11, 'Lenda viva'], [250, 5e14, 'Mito'], [300, 5e17, 'Forma final'], [350, 5e20, 'Além do fim'], [400, 5e23, 'Infinito'], [450, 5e27, 'Infinito +1'], [500, 5e31, 'Infinito +2'], [600, 5e38, 'Infinito +3']];
const PU = [['Mão firme', 500], ['Mão pesada', 5e4], ['Soco trincado', 5e6], ['Soco relâmpago', 5e8], ['Soco meteoro', 5e10], ['Soco solar', 5e13], ['Soco do vazio', 5e16], ['Soco sem fim', 5e19], ['Soco proibido', 5e23], ['Um soco só', 5e27]];  // cada um: toque +2% da energia por segundo
// aura: nome, 1 em quantas, multiplicador, cor, desenho
const AU = [['Brasa', 2, 1.1, '#ff8c5c', 0], ['Névoa', 5, 1.25, '#a8b8c8', 1], ['Maré', 12, 1.5, '#5cb8e8', 1], ['Vendaval', 30, 2, '#8ce0bc', 2], ['Trovão', 80, 2.5, '#fff08c', 3], ['Sangue Frio', 250, 3.5, '#e84860', 0], ['Eclipse', 1e3, 5, '#b48cff', 4], ['Fênix Negra', 5e3, 8, '#ff6cb0', 0], ['Tempestade Real', 25e3, 15, '#ffd05c', 3], ['Supernova', 15e4, 30, '#ffffff', 4], ['Vazio Absoluto', 1e6, 77, '#8c5cff', 4], ['Sem Fim', 1e7, 250, '#6cfff0', 5]].map((q, i) => ({ i, n: q[0], u: q[1], m: q[2], c: q[3], t: q[4] }));
// poderes de alma (ficam para sempre): nome, texto, preço, quanto sobe, máximo
const AL = { auto: ['Toque fantasma', 'Bate sozinho: +2 toques por segundo', 1, 2, 10], compra: ['Mão invisível', 'Compra personagens e treinos sozinho', 15, 1, 1], sorte: ['Olho da sorte', 'Sorte nas auras +50%', 3, 2.2, 20], ouro: ['Chama dourada', 'Cristal dourado 15% mais rápido', 4, 2.4, 6], forca: ['Alma de ferro', 'Toda energia +50%', 5, 2.5, 60], sono: ['Sonho lúcido', 'Fechado, rende +10% (começa em 50%)', 5, 2.5, 5] };
const PADRAO = () => ({ v: 1, e: 0, tot: 0, vida: 0, n: P.map(() => 0), tr: P.map(() => 0), pu: 0, alma: 0, almaT: 0, al: {}, ren: 0, au: {}, aura: -1, giros: 0, gauto: false, toq: 0, que: 0, dou: 0, hp: 40, conq: {}, cod: {}, ult: Date.now(), t: 0, op: { mus: 6, sfx: 8, tremor: true }, ch: { rica: false, sorte: false }, tut: 0, q: 1 });
let S = PADRAO(), B = [], NOVAS = [];  // B: bônus de tempo {k, m, t, max}
const temB = k => B.find(b => b.k === k), nv = k => S.al[k] || 0;
const mAura = () => S.aura < 0 ? 1 : AU[S.aura].m * (1 + Math.min(1, .05 * ((S.au[S.aura] || 1) - 1))), mAlma = () => 1 + .03 * S.almaT, mConq = () => 1 + .02 * Object.keys(S.conq).length;
const mGeral = () => mAura() * mAlma() * mConq() * (1 + .5 * nv('forca')) * (temB('frenesi') ? temB('frenesi').m : 1) * (S.ch.rica ? 1e6 : 1);
const eDe = i => P[i].e * 2 ** S.tr[i] * S.n[i], eps = () => { let s = 0; for (let i = 0; i < 12; i++) s += eDe(i); return s * mGeral(); };
const toque = () => (2 ** S.tr[0] * mGeral() + eps() * .02 * S.pu) * (temB('furia') ? 77 : 1);
const preco = (i, q = 1, de = S.n[i]) => P[i].b * 1.15 ** de * (1.15 ** q - 1) / .15, cabe = i => Math.max(0, Math.floor(Math.log(S.e * .15 / (P[i].b * 1.15 ** S.n[i]) + 1) / Math.log(1.15) + 1e-9));
const quanto = i => S.q === 0 ? Math.max(1, cabe(i)) : S.q;
function compra(i, q = quanto(i)) { const c = preco(i, q); if (!(S.e >= c)) return 0; S.e -= c; S.n[i] += q; return q; }
const melhorias = () => { const L = []; for (const p of P) { const t = TR[S.tr[p.i]]; if (t && S.n[p.i] >= t[0]) L.push({ p, n: t[2], c: p.b * t[1], x: `${p.n} x2` }); } if (S.pu < PU.length && S.toq >= 30) L.push({ n: PU[S.pu][0], c: PU[S.pu][1], x: 'Toque +2% da energia/s' }); return L.sort((a, b) => a.c - b.c); };
function treina(m) { if (!(S.e >= m.c)) return false; S.e -= m.c; if (m.p) S.tr[m.p.i]++; else S.pu++; return true; }
function ganha(v) { S.e = Math.min(S.e + v, 1e300); S.tot = Math.min(S.tot + v, 1e300); S.vida = Math.min(S.vida + v, 1e300); }
// cristal: racha com os golpes, quebra e solta um prêmio
const hpMax = () => 40 + Math.min(60, S.que * 2);
function racha(d) { S.hp -= d; if (S.hp > 0) return 0; S.que++; S.hp = hpMax(); const v = Math.max(toque() * 15, eps() * 12); ganha(v); return v; }
function bate() { const v = toque(), cr = Math.random() < .06; const g = cr ? v * 10 : v; ganha(g); S.toq++; return { v: g, cr, q: racha(cr ? 4 : 1) }; }
// cristal dourado
const espDou = () => rnd(45, 100) * .85 ** nv('ouro'); let douT = 35;
function pegaDou() { S.dou++; const r = Math.random(); let o; if (r < .46) { o = { n: 'FRENESI x7', x: '60 segundos', k: 'frenesi', m: 7, t: 60 }; } else if (r < .62) o = { n: 'TOQUE x77', x: '12 segundos. BATE!', k: 'furia', m: 77, t: 12 }; else if (r < .67) o = { n: 'FRENESI x77', x: '10 segundos', k: 'frenesi', m: 77, t: 10 }; else { const v = Math.max(50, Math.min(S.e * .2, eps() * 900) + eps() * 60 + toque() * 20); ganha(v); return { n: 'CHUVA DE ENERGIA', v }; } const b = temB(o.k); if (b) { b.t = Math.max(b.t, o.t); b.max = b.t; b.m = Math.max(b.m, o.m); } else B.push({ k: o.k, m: o.m, t: o.t, max: o.t }); return o; }
// auras: tenta da mais rara para a mais comum
const sorte = () => (1 + .5 * nv('sorte')) * (temB('sorte') ? 10 : 1) * (S.ch.sorte ? 1e5 : 1);
function gira() { S.giros++; const k = sorte(); let i = 0; for (let j = AU.length - 1; j > 0; j--) if (Math.random() < k / AU[j].u) { i = j; break; } const novo = !S.au[i]; S.au[i] = (S.au[i] || 0) + 1; if (novo && (S.aura < 0 || AU[i].m > AU[S.aura].m)) S.aura = i; return { a: AU[i], novo }; }
// renascer
const almasDe = t => Math.floor(Math.cbrt(t / 1e8)), almas = () => almasDe(S.tot);
function renasce() { const g = almas(); if (g < 1) return 0; S.alma += g; S.almaT += g; S.ren++; S.e = S.tot = 0; S.n = P.map(() => 0); S.tr = P.map(() => 0); S.pu = 0; B = []; S.hp = hpMax(); return g; }
const precoAl = k => Math.ceil(AL[k][2] * AL[k][3] ** nv(k)); function poeAl(k) { const c = precoAl(k); if (nv(k) >= AL[k][4] || S.alma < c) return false; S.alma -= c; S.al[k] = nv(k) + 1; return true; }
// conquistas: +2% de energia cada
const CQ = []; for (const [k, r, l] of [['vida', () => S.vida, [1e3, 1e6, 1e9, 1e12, 1e15, 1e18, 1e21, 1e24, 1e27, 1e30, 1e36, 1e42]], ['toq', () => S.toq, [100, 1e3, 5e3, 2e4, 1e5]], ['que', () => S.que, [1, 25, 100, 500, 2e3]], ['dou', () => S.dou, [1, 7, 27, 77, 177]], ['giros', () => S.giros, [10, 100, 1e3, 1e4]], ['ren', () => S.ren, [1, 5, 10, 25]]]) l.forEach(v => CQ.push({ id: k + v, k, v, ok: () => r() >= v })); for (const p of P) [50, 200].forEach(v => CQ.push({ id: p.id + v, k: p.n, v, ok: () => S.n[p.i] >= v }));
const NC = { vida: 'de energia', toq: 'toques', que: 'cristais quebrados', dou: 'dourados', giros: 'giros de aura', ren: 'renascimentos' };
function confere() { for (const c of CQ) if (!S.conq[c.id] && c.ok()) { S.conq[c.id] = 1; NOVAS.push(c); } }
// melhor compra: a que se paga mais rápido
function melhor() { let m = null; const g = mGeral(); for (const p of P) { const c = preco(p.i, 1), d = p.e * 2 ** S.tr[p.i] * g + (p.i ? 0 : 1e-9), r = c / d; if (!m || r < m.r) m = { r, c, f: () => compra(p.i, 1) }; } for (const u of melhorias()) { const d = u.p ? eDe(u.p.i) * g + (u.p.i ? 0 : toque() * 2) : eps() * .02 * 4 + 1e-9, r = u.c / d; if (r < m.r) m = { r, c: u.c, f: () => treina(u) }; } return m; }
let acT = 0, atT = 0, cqT = 0;
function anda(dt) {  // devolve o que aconteceu, para a tela mostrar
  const o = { q: 0, t: 0 }; S.t += dt; ganha(eps() * dt); let d = 0; for (let i = 0; i < 12; i++) if (S.n[i]) d += .22; if (d) o.q += racha(d * dt);
  for (const b of B) b.t -= dt; B = B.filter(b => b.t > 0); if (nv('auto')) { atT += dt * nv('auto') * 2; while (atT >= 1) { atT--; const r = bate(); o.t++; o.v = r.v; o.q += r.q; } }
  if (nv('compra') && !S.semAuto) { acT -= dt; if (acT <= 0) { acT = .15; for (let k = 0; k < 12; k++) { const m = melhor(); if (S.e < m.c) break; m.f(); } } } cqT -= dt; if (cqT <= 0) { cqT = .5; confere(); } return o;
}
const CODES = { CRISTAL: ['30 minutos de energia', () => ganha(Math.max(5e3, eps() * 1800))], SORTE: ['Sorte x10 por 2 minutos', () => B.push({ k: 'sorte', m: 10, t: 120, max: 120 })], FRENESI: ['Frenesi x7 por 2 minutos', () => B.push({ k: 'frenesi', m: 7, t: 120, max: 120 })], RELEASE: ['10 almas', () => { S.alma += 10; S.almaT += 10; }] };
const NOM = ['', ' mil', ' mi', ' bi', ' tri', ' qua', ' qui', ' sex', ' sep', ' oct', ' non', ' dec'];
function fmt(v) { v *= 1 + 1e-9; if (!(v < 1e301)) return 'infinito'; if (v < 1e3) return v < 10 && v % 1 > .04 ? v.toFixed(1).replace('.', ',') : '' + Math.floor(v); let k = Math.floor(Math.log10(v) / 3 + 1e-9), m = v / 1e3 ** k; if (m >= 999.95) { k++; m /= 1e3; } const s = (m < 10 ? m.toFixed(2) : m < 100 ? m.toFixed(1) : '' + Math.floor(m)).replace('.', ','); if (k < NOM.length) return s + NOM[k]; k -= NOM.length; return s + ' ' + String.fromCharCode(97 + Math.floor(k / 26) % 26, 97 + k % 26); }
