// Telas (título, mapa, mesa, loja, resultado, final), diálogos, menus e o laço principal.
let CENA = null, DLG = null, IRIS = null, relogio = 0; const MENUS = [];
const topo = () => MENUS[MENUS.length - 1];
function transicao(f) { if (IRIS) return; IRIS = { t: 0, f }; }
function trocar(c, ini) { transicao(() => { MENUS.length = 0; DLG = null; ini && ini(); CENA = c; }); }

// ---------- diálogo ----------
function falar(falas, fim) { DLG = { falas, i: 0, n: 0, fim }; }
const NOMEF = { vovo: 'Vovó', bule: 'Seu Bule', heroi: 'Pão de Queijo', torr: 'Torradeira', ping: 'Pinguim', pan: 'Panela', rai: 'Rainha' };
function passoDlg() {
  const d = DLG, s = dica(d.falas[d.i][1]), ch = d.falas[d.i][0]; if (I.ap.pausa) { DLG = null; d.fim && d.fim(); return; }
  if (d.n < s.length) { d.n = Math.min(s.length, d.n + .75); if (relogio % 5 === 0) som('voz', { vovo: 1.1, bule: .8, heroi: 1.9, torr: .6, ping: 1, pan: .5, rai: 1.4 }[ch] || 1.6); }
  if (I.conf || I.ap.fio || I.toque) { if (d.n < s.length) d.n = s.length; else { d.i++; d.n = 0; som('menu'); if (d.i >= d.falas.length) { DLG = null; d.fim && d.fim(); } } }
}
function desDlg() {
  const [q, t] = DLG.falas[DLG.i], s = dica(t), y = 112; painel(6, y, W - 12, 62); const sp = SP.falante[q], nome = NOMEF[q] || AMIGOS[+q[1]].nome;
  ret(12, y + 7, 48, 48, '#f3cf97'); g.save(); g.beginPath(); g.rect(12, y + 7, 48, 48); g.clip(); const z = sp.w > 34 ? 1 : 2; des(sp, 36, y + (z === 1 ? 56 : sp.h > 30 ? 90 : 55), { sx: z, sy: z * (DLG.n < s.length ? 1 + Math.sin(relogio * .5) * .03 : 1) }); g.restore();
  txt(nome, 68, y + 8, '#c22a43'); let n = Math.floor(DLG.n); quebrar(s, 236).forEach((l, i) => { if (n > 0) txt(l.slice(0, n), 68, y + 20 + i * 11, TINTA); n -= l.length + 1; });
  if (DLG.n >= s.length && relogio >> 4 & 1) txt('>', W - 18, y + 48, '#c22a43');
}

// ---------- menus ----------
function abrirMenu(m) { MENUS.push({ sel: 0, larg: 170, ...m }); som('menu'); }
const fechar = () => { MENUS.pop(); som('menu'); };
function passoMenu() {
  const m = topo(); if (m.passo) return m.passo(m); const n = m.itens.length;
  if (I.ap.cima) { m.sel = (m.sel + n - 1) % n; som('menu'); } if (I.ap.baixo) { m.sel = (m.sel + 1) % n; som('menu'); }
  let ok = I.conf, dx = (I.ap.dir ? 1 : 0) - (I.ap.esq ? 1 : 0);
  if (I.toque) { const y0 = m._y; m.itens.forEach((it, i) => { if (I.toque.y >= y0 + i * 17 - 4 && I.toque.y < y0 + i * 17 + 13 && Math.abs(I.toque.x - W / 2) < m.larg / 2) { m.sel = i; if (it.lr) dx = I.toque.x > W / 2 + 40 ? 1 : -1; else ok = true; } }); }
  const it = m.itens[m.sel]; if (it.lr && ok && !dx) dx = 1; if (it.lr && dx) { it.lr(dx); som('menu'); salvar(); } else if (ok && it.f) { som('ok'); it.f(); } else if (I.volta && m.volta !== false) (m.volta || fechar)();
}
function desMenu(m) {
  if (m.des) return m.des(m); g.globalAlpha = .55; ret(0, 0, W, H, '#2a1026'); g.globalAlpha = 1; const h = m.itens.length * 17 + (m.titulo ? 26 : 12), y = ri((H - h) / 2); painel((W - m.larg) / 2, y, m.larg, h);
  if (m.titulo) txt(m.titulo, W / 2, y + 9, '#c22a43', { al: .5 }); m._y = y + (m.titulo ? 25 : 10);
  m.itens.forEach((it, i) => { const Y = m._y + i * 17, s = i === m.sel; if (s) ret((W - m.larg) / 2 + 6, Y - 4, m.larg - 12, 16, '#ffd28a'); if (it.val) { txt(it.t, (W - m.larg) / 2 + 14, Y, TINTA); txt('< ' + it.val() + ' >', (W + m.larg) / 2 - 14, Y, '#a03a4a', { al: 1 }); } else txt(it.t, W / 2, Y, TINTA, { al: .5 }); });
}
const barra = v => String(v).padStart(2, ' '), sn = v => v ? 'sim' : 'não';
function opcoes() {
  const o = S.op, liga = k => ({ val: () => sn(o[k]), lr: () => o[k] = o[k] ? 0 : 1 }), vol = k => ({ val: () => barra(o[k]), lr: d => { o[k] = lim(o[k] + d, 0, 10); Som.volumes(); } });
  abrirMenu({ titulo: 'Opções', larg: 210, itens: [{ t: 'Música', ...vol('mus') }, { t: 'Efeitos', ...vol('sfx') }, { t: 'Tremor de tela', ...liga('tremor') }, { t: 'Clarões', ...liga('flash') }, { t: 'Modo tranquilo (+2 vidas)', ...liga('calmo') }, { t: 'Voltar', f: fechar }] });
}
function pausar() {
  if (J.def.id === 'mesa') return abrirMenu({ titulo: 'Pausa', itens: [{ t: 'Continuar', f: fechar }, { t: 'Opções', f: opcoes }, { t: 'Voltar ao mapa', f: irMapa }] });
  abrirMenu({ titulo: J.def.nome, larg: 200, itens: [{ t: 'Continuar', f: fechar }, { t: 'Recomeçar', f: () => irFase(J.def) }, { t: 'Opções', f: opcoes }, { t: 'Sair para o mapa', f: () => { salvar(); irMapa(); } }] });
}
function pausaAuto() { if (CENA === cFase && !MENUS.length && !DLG && !IRIS && !J.fim && !J.p.morto) pausar(); }
window.voltarAndroid = () => { _fila.add('pausa'); };

// ---------- fase ----------
const cFase = {
  passo() { if (I.ap.pausa && !J.fim && !(J.chefe && J.chefe.morte)) return pausar(); if (J.def.id === 'mesa') passoMesa(); passoFase(); },
  des() { desFase(); if (J.def.id === 'mesa') return; if (J.t < 150) { const k = J.t < 20 ? (1 - J.t / 20) ** 2 * -200 : J.t > 125 ? ((J.t - 125) / 25) ** 2 * 260 : 0; if (J.def.chefe === undefined) { ret(W / 2 - 110 + k, 62, 220, 30, TINTA); ret(W / 2 - 110 + k, 64, 220, 26, MUNDOS[J.def.mundo].cor); txt(J.def.nome, W / 2 + k, 74, '#fff', { al: .5, o: TINTA }); } } },
};
function irFase(def) { trocar(cFase, () => { iniciarFase(def); if (J.chefe) falar(FALAS['antes' + def.chefe], () => { J.chefe.cena = 0; J.t = 999; }); }); }

// ---------- mesa da vovó ----------
let MESA = null;
function irMesa() { trocar(cFase, () => { iniciarFase(FASES.find(f => f.id === 'mesa')); MESA = []; const tem = k => S.fases[k] && S.fases[k].amigo;
  MESA.push({ x: 104, sp: SP.vovo, f: () => falar(S.fim ? FALAS.vovo1 : FALAS.vovo0) }, { x: 158, sp: SP.bule, loja: 1, f: loja }); let x = 206;
  FASES.forEach(f => { if (f.amigo !== undefined && tem(f.id)) { const i = f.amigo, a = AMIGOS[i]; MESA.push({ x, sp: SP.amigos[i], n: 0, f() { falar([['a' + i, a.f[this.n++ % 2]]]); } }); } if (f.amigo !== undefined) x += 42; }); if (S.fim) MESA.push({ x: 562, sp: SP.rai[0], f: () => falar(FALAS.rainha) }); }); }
function passoMesa() {
  const p = J.p; if (IRIS) return; p.vida = maxVida(); J.perto = MESA.find(m => Math.abs(m.x - p.x - 5) < 20);
  if (J.perto && (I.ap.fio || I.ap.cima || I.ap.ok)) { I.ap.fio = false; p.d = J.perto.x > p.x ? 1 : -1; som('ok'); J.perto.f(); } if (p.x > J.N.w * T - 16 || p.x < 4) irMapa();
}
function desMesaGente() { for (const m of MESA) { const y = 14 * T + 2, k = Math.abs(Math.sin(relogio * .06 + m.x)) * 2; ret(m.x - m.sp.w * .35, y - 2, m.sp.w * .7, 2, 'rgba(60,20,40,.35)'); des(m.sp2 || m.sp, m.x, y - k); if (m.loja) { painel(m.x - 15, y - 48, 30, 15); txt('LOJA', m.x, y - 44, '#c22a43', { al: .5 }); } if (J.perto === m) { const s = dica(m.loja ? '{fio}: comprar' : '{fio}: conversar'); txt(s, m.x, y - m.sp.h - (m.loja ? 36 : 14), '#fff', { al: .5, o: TINTA }); } } txt('Mapa >', J.N.w * T - 42, 14 * T - 34, '#fff', { al: .5, o: TINTA }); if (S.fim) des(SP.queijao, 610, 14 * T + 2); }

// ---------- loja ----------
function loja() {
  abrirMenu({ des: desLoja, passo(m) {
    const n = LOJA.length, c = 4; if (I.ap.dir) { m.sel = (m.sel + 1) % n; som('menu'); } if (I.ap.esq) { m.sel = (m.sel + n - 1) % n; som('menu'); } if (I.ap.baixo && m.sel + c < n) { m.sel += c; som('menu'); } if (I.ap.cima && m.sel >= c) { m.sel -= c; som('menu'); }
    let ok = I.conf; if (I.toque) { const { x, y } = I.toque; if (y < 24 && x > 270) return fechar(); LOJA.forEach((_, i) => { const X = 14 + i % c * 40, Y = 30 + (i / c | 0) * 42; if (x >= X && x < X + 38 && y >= Y && y < Y + 40) { if (m.sel === i) ok = true; else { m.sel = i; som('menu'); } } }); if (x > 184 && y > 130) ok = true; }
    if (I.volta) return fechar(); if (!ok) return; const it = LOJA[m.sel], ch = it.id.startsWith('c:') && it.id.slice(2), tem = S.itens[it.id];
    if (tem) { if (ch) { S.chapeu = S.chapeu === ch ? '' : ch; som('ok'); } else som('nao'); } else if (it.q ? totalQ() >= it.q : S.farelos >= it.p) { if (!it.q) S.farelos -= it.p; S.itens[it.id] = 1; if (ch) S.chapeu = ch; if (it.id === 'fio') J.p.alcance = 122; som('compra'); } else som('nao'); salvar();
  } });
}
function desLoja(m) {
  ret(0, 0, W, H, '#c8504a'); for (let x = 0; x < W; x += 16) for (let y = 0; y < H; y += 16) if ((x + y) / 16 % 2) ret(x, y, 16, 16, '#d8665a'); painel(6, 5, W - 12, H - 10); txt('Lojinha do Seu Bule', 14, 13, '#c22a43'); des(SP.o[0], 238, 22); txt(S.farelos, 246, 13, TINTA); txt('X', W - 20, 13, '#c22a43');
  LOJA.forEach((it, i) => { const X = 14 + i % 4 * 40, Y = 30 + (i / 4 | 0) * 42, s = i === m.sel, tem = S.itens[it.id], ch = it.id.startsWith('c:') && it.id.slice(2); ret(X, Y, 37, 39, s ? '#c22a43' : '#d9a565'); ret(X + 2, Y + 2, 33, 35, s ? '#ffe9b0' : '#fbe0b0'); if (ch) des(SP.chapeu[ch], X + 18, Y + 21); else des(it.sp(), X + 18, Y + 23); txt(tem ? (ch ? (S.chapeu === ch ? 'usando' : 'seu') : 'seu') : it.q ? it.q + 'q' : it.p, X + 18, Y + 26, tem ? '#226248' : S.farelos >= it.p ? TINTA : '#a5707a', { al: .5 }); });
  const it = LOJA[m.sel], ch = it.id.startsWith('c:') && it.id.slice(2), tem = S.itens[it.id]; txt(it.nome, 184, 32, TINTA); quebrar(it.d, 118).forEach((l, i) => txt(l, 184, 46 + i * 11, '#7a4450')); des(SP.parado[relogio >> 5 & 1], 246, 126, { sx: 2, sy: 2 }); const c = ch || S.chapeu; if (c) des(SP.chapeu[c], 246, 102, { sx: 2, sy: 2 });
  const s = tem ? (ch ? (S.chapeu === ch ? 'Tirar' : 'Vestir') : 'Já é seu') : it.q ? (totalQ() >= it.q ? 'Pegar' : totalQ() + ' de ' + it.q) : S.farelos >= it.p ? 'Comprar' : 'Faltam farelos'; painel(184, 143, 122, 20, '#ffd28a'); txt(s, 245, 149, TINTA, { al: .5 });
}

// ---------- mapa ----------
const NOS = ['mesa', ...FASES.filter(f => f.id !== 'mesa').map(f => f.id)];
const POS = NOS.map((_, i) => i === 0 ? { x: 20, y: 132 } : i === 13 ? { x: 298, y: 52 } : { x: 48 + (i - 1) * 21, y: [122, 98, 118, 138, 112, 92, 112, 136, 116, 96, 118, 92][i - 1] });
const abriu = i => i === 0 || i === 1 || (i === 13 ? S.fim && totalQ() >= 18 : S.fases[NOS[i - 1]] && S.fases[NOS[i - 1]].ok);
let MP = { x: 20, y: 132, d: 1, tela: null };
function irMapa() { trocar(cMapa, () => { Som.musica('mapa'); MP.x = POS[S.no].x; MP.y = POS[S.no].y; }); }
function pintarMapa() {
  const c = novaTela(W, H), x = c.getContext('2d'), r = (a, b, l, h, k) => { x.fillStyle = k; x.fillRect(a, b, l, h); };
  const faixas = [[0, 100, 0], [100, 164, 1], [164, 228, 2], [228, 320, 3]];
  for (const [a, b, w] of faixas) for (const { c: im } of fundo(w).slice(0, 2)) x.drawImage(im, a, 0, b - a, H, a, 0, b - a, H);
  const chao = [['#ffd2c4', '#ee4b4b', '#a65c40'], ['#fff', '#d9f0fc', '#69b1e2'], ['#8f8aa8', '#2b2440', '#96343f'], ['#a5f0b8', '#4bb58f', '#57304c']];
  for (let X = 0; X < W; X++) { const w = faixas.findIndex(f => X >= f[0] && X < f[1]), y = 146 + ri(Math.sin(X * .05) * 4), k = chao[w]; r(X, y, 1, 40, k[2]); r(X, y, 1, 8, w === 0 && (X >> 2) % 2 ? '#fff6ea' : k[1]); r(X, y, 1, 2, k[0]); }
  for (const X of [100, 164, 228]) { r(X - 2, 0, 5, H, TINTA); r(X - 1, 0, 3, H, '#c98850'); r(X - 1, 0, 1, H, '#ffd9a0'); }
  for (let i = 1; i < NOS.length - 1; i++) { const a = POS[i - 1], b = POS[i]; const n = Math.hypot(b.x - a.x, b.y - a.y) / 5; for (let q = 1; q < n; q++) { const X = a.x + (b.x - a.x) * q / n, Y = a.y + (b.y - a.y) * q / n; r(X - 1 | 0, Y - 1 | 0, 4, 4, TINTA); r(X | 0, Y | 0, 2, 2, '#fff3d6'); } } return c;
}
const cMapa = {
  passo() {
    const p = POS[S.no], perto = Math.hypot(p.x - MP.x, p.y - MP.y) < 1; MP.x += lim(p.x - MP.x, -2.2, 2.2); MP.y += lim(p.y - MP.y, -2.4, 2.4);
    const ir1 = d => { const n = S.no + d; if (n < 0 || n >= NOS.length) return; if (!abriu(n)) return som('nao'); S.no = n; MP.d = d; som('menu'); };
    if (perto) { if (I.ap.dir) ir1(1); else if (I.ap.esq) ir1(-1); else if (I.ap.cima && S.no === 12) ir1(1); else if (I.ap.baixo && S.no === 13) ir1(-1); }
    let ok = I.conf || I.ap.fio; if (I.toque) { const { x, y } = I.toque; if (y > 158) ok = true; else { let b = -1, bd = 15; POS.forEach((q, i) => { const d = Math.hypot(q.x - x, q.y - y); if (d < bd) { bd = d; b = i; } }); if (b >= 0) { if (b === S.no) ok = true; else if (abriu(b)) { MP.d = b > S.no ? 1 : -1; S.no = b; som('menu'); } else som('nao'); } } }
    if (I.ap.pausa) return abrirMenu({ titulo: 'Mapa', itens: [{ t: 'Continuar', f: fechar }, { t: 'Opções', f: opcoes }, { t: 'Tela de título', f: irTitulo }] });
    if (ok) { som('ok'); salvar(); if (S.no === 0) irMesa(); else irFase(FASES.find(f => f.id === NOS[S.no])); }
  },
  des() {
    MP.tela = MP.tela || pintarMapa(); g.drawImage(MP.tela, 0, 0);
    POS.forEach((q, i) => { const f = S.fases[NOS[i]], a = abriu(i), d = FASES.find(z => z.id === NOS[i]), ch = d.chefe !== undefined; if (i === 13 && !S.fim) return; if (i === 0) { des(SP.bule, q.x, q.y + 12, { sx: .8, sy: .8 }); return; } const R1 = ch ? 8 : 6; for (const [r, c] of [[R1 + 1, TINTA], [R1, a ? (f && f.ok ? '#ffc22e' : '#ee4b4b') : '#8d7a8c']]) for (let y = -r; y <= r; y++) { const l = ri(Math.sqrt(r * r - y * y)); ret(q.x - l, q.y + y * .8, l * 2, 1, c); } ret(q.x - 3, q.y - 4, 5, 1, a ? '#fff3c0' : '#b5a5b4'); if (ch) txt('!', q.x, q.y - 3, a ? '#fff' : '#d9ccd6', { o: TINTA, al: .5 }); if (i === 13) txt('+', q.x, q.y - 3, '#fff', { o: TINTA, al: .5 }); });
    const anda = Math.hypot(POS[S.no].x - MP.x, POS[S.no].y - MP.y) > 1, y = MP.y - 3 - (anda ? Math.abs(Math.sin(relogio * .3)) * 4 : 0); des(anda ? SP.corre[relogio >> 2 & 3] : SP.parado[relogio >> 5 & 1], MP.x, y, { v: MP.d < 0 }); if (S.chapeu) des(SP.chapeu[S.chapeu], MP.x, y - 13, { v: MP.d < 0 });
    painel(4, 4, 150, 20); des(SP.o[0], 14, 19); txt(S.farelos, 22, 10, TINTA); des(SP.Q, 74, 23, { sx: .8, sy: .8 }); txt(totalQ() + '/27', 86, 10, TINTA); des(SP.vida[1], 130, 20); txt(maxVida(), 139, 10, TINTA);
    const id = NOS[S.no], d = FASES.find(f => f.id === id), f = S.fases[id]; painel(4, 157, W - 8, 21); txt(d.nome, 12, 164, '#c22a43');
    if (id === 'mesa') txt('amigos e lojinha', W - 12, 164, TINTA, { al: 1 }); else if (f && f.ok) { let x = W - 12; txt(tempo(f.t), x, 164, TINTA, { al: 1 }); x -= 42; if (d.chefe === undefined) { for (let i = 2; i >= 0; i--) { des(f.q[i] ? SP.Q : SP.Qf, x - 4, 175, { sx: .8, sy: .8 }); x -= 17; } if (d.amigo !== undefined) des(SP.amigos[d.amigo], x - 4, 178, { al: f.amigo ? 1 : .35, sx: .8, sy: .8 }); } if (f.ileso) txt('★'.replace('★', '♥'), x - 26, 164, '#ee4b4b'); } else txt('novo!', W - 12, 164, '#226248', { al: 1 });
  },
};
const tempo = t => { const s = t / 60; return (s / 60 | 0) + ':' + String(s % 60 | 0).padStart(2, '0') + '.' + (s * 10 % 10 | 0); };

// ---------- resultado ----------
function abrirResultado(r) {
  MENUS.push({ t: 0, passo(m) { m.t++; if (m.t === 20 || m.t === 40 || m.t === 60) som('farelo', 1 + m.t / 80); if (m.t > 50 && (I.conf || I.toque || I.ap.fio)) { som('ok'); m.passo = () => {}; seguir(r); } }, des(m) {
    g.globalAlpha = .5; ret(0, 0, W, H, '#2a1026'); g.globalAlpha = 1; const ch = J.def.chefe !== undefined, k = Math.max(0, 1 - m.t / 14) ** 2 * 160; painel(60, 26 + k, 200, 128); txt(ch ? 'Chefe vencido!' : 'Fase completa!', W / 2, 34 + k, '#c22a43', { al: .5 });
    if (m.t > 14 && !ch) for (let i = 0; i < 3; i++) des(r.q[i] ? SP.Q : SP.Qf, 116 + i * 44, 78, { sx: 1.5, sy: 1.5, al: r.q[i] || r.antes[i] ? 1 : .5 }); if (ch) des([SP.torr, SP.ping, SP.pan, SP.rai][J.def.chefe][2], W / 2, 90 + k, { sx: .8, sy: .8 });
    if (m.t > 30) { txt('Farelos', 74, 92, TINTA); txt('+' + r.far, 246, 92, TINTA, { al: 1 }); } if (m.t > 40) { txt('Tempo', 74, 105, TINTA); txt(tempo(r.t) + (r.rec && !r.novo ? ' recorde!' : ''), 246, 105, r.rec && !r.novo ? '#226248' : TINTA, { al: 1 }); }
    if (m.t > 50) txt(r.ileso ? '♥ Nem um arranhão! ♥' : r.amigo ? AMIGOS[J.def.amigo].nome + ' voltou pra mesa!' : J.def.amigo !== undefined && !infoFase(J.def.id).amigo ? 'Ainda tem alguém preso ali...' : 'Muito bem!', W / 2, 120, '#a03a4a', { al: .5 }); if (m.t > 60 && relogio >> 5 & 1) txt(I.disp === 'toque' ? 'Toque para continuar' : 'Aperte para continuar', W / 2, 137, TINTA, { al: .5 }); } });
}
function seguir(r) { const i = NOS.indexOf(J.def.id); if (r.novo && i < 12) S.no = i + 1; if (J.def.id === '4-3') { S.fim = 1; salvar(); return trocar(cFim, iniciarFim); } salvar(); irMapa(); }

// ---------- final ----------
let FM = null; function iniciarFim() { Som.musica('mesa'); FM = { t: 0, conf: [], fala: 0 }; }
const cFim = {
  passo() { FM.t++; if (FM.t % 4 === 0) FM.conf.push({ x: rnd(W), y: -4, v: rnd(.4, 1), c: ['#ffe768', '#ff9a8a', '#8fd6f5', '#fff', '#8bd450'][rnd(5) | 0], f: rnd(9) }); for (const c of FM.conf) { c.y += c.v; c.x += Math.sin(c.y * .05 + c.f) * .5; } FM.conf = FM.conf.filter(c => c.y < H); if (FM.t === 70) falar(FALAS.fim, () => FM.fala = FM.t); if (FM.fala && FM.t - FM.fala > 90 && (I.conf || I.toque)) irMapa(); },
  des() {
    desFundo(0, 30); des(SP.vovo, 160, 118, { sx: 2, sy: 2 }); ret(0, 118, W, 62, '#fff6ea'); for (let x = 0; x < W; x += 12) for (let y = 118; y < H; y += 12) if (((x + y - 118) / 12 & 1) === 0) ret(x, y, 12, 12, '#ee4b4b'); ret(0, 116, W, 3, '#ffd2c4'); des(SP.queijao, 160, 140); FASES.forEach(f => { if (f.amigo === undefined) return; const i = f.amigo, x = 18 + i * 32 + (i > 3 ? 60 : 0), pula = Math.abs(Math.sin(FM.t * .09 + i)) * 7; if (S.fases[f.id] && S.fases[f.id].amigo) des(SP.amigos[i], x, 136 - pula, { sx: 1, sy: 1 }); else { g.globalAlpha = .6; des(SP.E, x, 136, { sx: .5, sy: .5 }); g.globalAlpha = 1; } });
    des(SP.rai[0], 234, 176); des(SP.parado[FM.t >> 4 & 1], 96, 172 - Math.abs(Math.sin(FM.t * .1)) * 10, { sx: 2, sy: 2 }); for (const c of FM.conf) ret(c.x, c.y, 2, FM.t + c.f * 9 >> 3 & 1 ? 3 : 1, c.c);
    if (FM.fala) { painel(50, 10, 220, 62); txt('FIM', W / 2, 18, '#c22a43', { al: .5, z: 2 }); const n = FASES.filter(f => S.fases[f.id] && S.fases[f.id].amigo).length; txt(n + ' de 8 amigos  ·  ' + totalQ() + ' de 27 queijinhos', W / 2, 40, TINTA, { al: .5 }); txt(totalQ() >= 18 ? 'Um lugar doce apareceu no mapa!' : 'Junte 18 e descubra um lugar doce!', W / 2, 54, '#a03a4a', { al: .5 }); }
  },
};

// ---------- título ----------
function irTitulo() { trocar(cTit, iniciarTit); }
function iniciarTit() { Som.musica('mesa'); const tem = Object.values(S.fases).some(f => f.ok) || S.intro; const jogar = () => { if (S.intro) irMapa(); else trocar(cIntro, () => { FM = { t: 0 }; falar(FALAS.intro, () => { S.intro = 1; S.no = 1; salvar(); irFase(FASES[0]); }); }); };
  const novo = () => abrirMenu({ titulo: 'Apagar tudo e recomeçar?', larg: 190, sel: 1, itens: [{ t: 'Sim, do zero', f: () => { const op = S.op; S = novoSave(); S.op = op; salvar(); MENUS.length = 0; iniciarTit(); cTit.jogar(); } }, { t: 'Não!', f: fechar }] }); cTit.jogar = jogar; cTit.itens = tem ? [['Continuar', jogar], ['Novo jogo', novo], ['Opções', opcoes]] : [['Jogar', jogar], ['Opções', opcoes]]; cTit.sel = 0; }
const cTit = {
  itens: [], sel: 0,
  passo() { const n = this.itens.length; if (I.ap.cima) { this.sel = (this.sel + n - 1) % n; som('menu'); } if (I.ap.baixo) { this.sel = (this.sel + 1) % n; som('menu'); } let ok = I.conf; if (I.toque) this.itens.forEach((_, i) => { if (Math.abs(I.toque.y - 121 - i * 17) < 9 && Math.abs(I.toque.x - 226) < 62) { this.sel = i; ok = true; } }); if (ok) { som('ok'); this.itens[this.sel][1](); } },
  des() {
    const t = relogio; desFundo(0, t * .25); for (let x = 0; x < W; x += 16) for (let y = 0; y < 3; y++) ret(x, 148 + y * 16, 16, 16, (x / 16 + y) % 2 ? '#fff6ea' : '#ee4b4b'); ret(0, 146, W, 3, '#ffd2c4');
    [6, 1, 3, 0].forEach((i, k) => des(SP.amigos[i], 20 + k * 24, 158 - Math.abs(Math.sin(t * .05 + k)) * 3));
    const a = Math.sin(t * .035) * .75, X = 74 + Math.sin(a) * 56, Y = 58 + Math.cos(a) * 56; corda(X, Y, 74, 58); des(SP.pendura, X, Y + 18, { sx: 1.5, sy: 1.5, v: Math.cos(t * .035) < 0 }); if (S.chapeu) des(SP.chapeu[S.chapeu], X, Y - 3, { sx: 1.5, sy: 1.5, v: Math.cos(t * .035) < 0 });
    const L = (s, y, z) => { txt(s, W / 2, y + z / 2, '#c9702a', { al: .5, z, o: TINTA }); txt(s, W / 2, y, '#ffe768', { al: .5, z }); }; L('FIO DE', 14, 2); L('QUEIJO', 34, 4); for (const [x, h] of [[74, 6], [118, 9], [160, 5], [206, 12], [238, 7]]) { const q = h + Math.sin(t * .04 + x) * 2; ret(x - 1, 60, 5, q + 2, TINTA); ret(x, 60, 3, q, '#ffc22e'); }
    this.itens.forEach(([s], i) => { const Y = 113 + i * 17, k = i === this.sel; painel(166, Y, 120, 16, k ? '#ffd23e' : '#fff3d6'); txt(s, 226, Y + 5, TINTA, { al: .5 }); if (k) des(SP.o[t >> 3 & 3], 176, Y + 13); });
  },
};
const cIntro = { passo() { FM.t++; }, des() { desFundo(0, 30); for (let x = 0; x < W; x += 16) for (let y = 0; y < 5; y++) ret(x, 100 + y * 16, 16, 16, (x / 16 + y) % 2 ? '#fff6ea' : '#ee4b4b'); ret(0, 98, W, 3, '#ffd2c4'); const i = DLG ? DLG.i : 9; if (i !== 1 && i !== 2) des(SP.vovo, 230, 100, { sx: 1.5, sy: 1.5 }); if (i < 1) { SP.amigos.forEach((a, k) => des(a, 24 + k * 22, 108)); des(SP.queijao, 280, 110); } else if (i < 3) SP.amigos.forEach((a, k) => { const x = 24 + k * 22 + FM.t * .4 % 400; des(a, x, 98 - (FM.t >> 3) % 2); des(SP.a[FM.t >> 3 & 1], x, 108); }); else des(SP.parado[FM.t >> 5 & 1], 120, 108, { sx: 1.5, sy: 1.5 }); } };

// ---------- laço ----------
function desIris() { const t = IRIS.t, k = t < 22 ? 1 - t / 22 : (t - 26) / 22, r = Math.max(0, k) * 200; let x = W / 2, y = H / 2; if (CENA === cFase && J && !J.p.volta) { x = lim(J.p.x + 5 - J.cam.x, 0, W); y = lim(J.p.y + 6 - J.cam.y, 0, H); } for (let Y = 0; Y < H; Y += 2) { const d = Math.abs(Y - y); if (d >= r) ret(0, Y, W, 2, TINTA); else { const l = Math.sqrt(r * r - d * d); ret(0, Y, Math.max(0, x - l), 2, TINTA); ret(x + l, Y, W, 2, TINTA); } } }
function quadro() {
  lerEntrada(); relogio++;
  if (IRIS) { IRIS.t++; if (IRIS.t === 23) { const f = IRIS.f; f(); } if (IRIS.t >= 48) IRIS = null; if (IRIS && IRIS.t < 24) return; if (IRIS) { I.ap = {}; I.conf = I.volta = false; I.toque = null; } }
  if (MENUS.length) passoMenu(); else if (DLG) passoDlg(); else if (CENA) CENA.passo();
}
function pintar() {
  if (!CENA) return; CENA.des(); if (CENA === cFase && J.def.id === 'mesa') { g.save(); g.translate(-ri(J.cam.x), -ri(J.cam.y)); desMesaGente(); desHeroi(); g.restore(); }
  if (DLG) desDlg(); for (const m of MENUS) desMenu(m); if (IRIS) desIris(); if (Som.estaMudo) txt('mudo', W - 6, H - 12, '#fff', { al: 1, o: TINTA });
}
let _ant = 0, _ac = 0;
function laco(t) { requestAnimationFrame(laco); const d = Math.min(100, t - _ant); _ant = t; _ac += d; if (Math.abs(d - 1000 / 60) < 1.5) _ac = Math.max(_ac, 1000 / 60); let n = 0; while (_ac >= 1000 / 60 - .01 && n++ < 5) { _ac -= 1000 / 60; quadro(); } if (n) pintar(); if (_ac < 0) _ac = 0; }

// ---------- tamanho: múltiplos inteiros de pixel ----------
function ajustar() {
  const c = document.getElementById('caixa'), q = document.getElementById('palco'), dpr = window.devicePixelRatio || 1, emPe = innerHeight > innerWidth, borda = document.body.classList.contains('app') || TOQUE ? 0 : 20;
  const aw = q.clientWidth - borda, ah = (TOQUE && emPe ? innerHeight * .55 : q.clientHeight) - borda; let k = Math.min(aw / W, ah / H) * dpr; const f = Math.floor(k); if (f >= 1 && f / k > .8) k = f; cv.style.width = W * k / dpr + 'px'; cv.style.height = H * k / dpr + 'px'; void c;
}
addEventListener('resize', ajustar); new ResizeObserver(ajustar).observe(document.getElementById('palco')); ajustar();
criarSprites(); CENA = cTit; iniciarTit(); requestAnimationFrame(laco);
