// Telas fora do mergulho: título, farol, oficina, diário, cartas, mapa, final. E o laço principal.
let CENA = null, DLG = null, IRIS = null, relogio = 0; const MENUS = [];
const trocar = (c, f) => { if (IRIS) return; IRIS = { t: 0, f: () => { f && f(); if (!f || CENA !== cMar || c !== cMar) CENA = c; } }; };

// ---------- falas ----------
function falar(l, fim) { if (DLG) { DLG.l = DLG.l.concat(l); const a = DLG.fim; DLG.fim = () => { a && a(); fim && fim(); }; return; } DLG = { l, i: 0, n: 0, fim }; }
function lerCarta(n) { const c = CARTAS[n]; const ant = DLG; DLG = { carta: n, l: [c], i: 0, n: 0, fim: () => { if (ant) DLG = ant; } }; }
function passoDlg() {
  const d = DLG, s = d.l[d.i][1], a = d.n; d.n += .75; if (!d.carta && d.carta !== 0 && d.n < s.length && Math.floor(d.n / 3) !== Math.floor(a / 3)) som('voz', { iv: 1.3, br: 1.8, el: .4, am: 1 }[d.l[d.i][0]]);
  if (I.conf || I.toque || I.volta) { if (d.n < s.length) d.n = 999; else if (d.i < d.l.length - 1) { d.i++; d.n = 0; som('menu'); } else { DLG = null; som('menu'); d.fim && d.fim(); } }
}
function desDlg() {
  const d = DLG; if (d.carta !== undefined) return desCarta(d.carta, relogio); const [q, s] = d.l[d.i], [n, sp] = GENTE[q]; painel(6, 112, 308, 62); ret(12, 118, 50, 50, q === 'el' ? '#05040c' : '#28406c'); ret(12, 118, 50, 1, '#f2c46a'); ret(12, 167, 50, 1, '#f2c46a');
  g.save(); g.beginPath(); g.rect(12, 119, 50, 48); g.clip(); desC(SP[sp], 37, 143 + (d.n < s.length && relogio % 10 < 5 ? 1 : 0), { s: 2 }); g.restore(); txt(n, 70, 118, OURO); let k = Math.floor(d.n); quebrar(s, 236).forEach((l, i) => { if (k > 0) txt(l.slice(0, k), 70, 130 + i * 11, '#fff'); k -= l.length + 1; }); if (d.n >= s.length && relogio % 40 < 26) txt('>', 303, 162, OURO);
}
function desCarta(n) { const [t, s] = CARTAS[n]; g.globalAlpha = .6; ret(0, 0, W, H, '#03040c'); g.globalAlpha = 1; painel(44, 14, 232, 152, '#fff0c8', '#b88868', '#e8d0a0'); for (let y = 46; y < 146; y += 12) ret(56, y, 208, 1, '#ecd8a8'); txt(t, 58, 24, '#b03050'); txt(`carta ${n + 1} de 12`, 262, 24, '#b88868', { al: 1 }); quebrar(s, 204).forEach((l, i) => txt(l, 58, 38 + i * 12, '#48304c')); desC(SP.garrafa, 260, 146); }

// ---------- menus ----------
const fechar = () => { MENUS.pop(); som('menu'); };
function abrirMenu(m) { m.sel = m.sel || 0; m.rol = 0; m.pega = () => typeof m.itens === 'function' ? m.itens() : m.itens; m.w = m.w || (m.lado ? 144 : 170); MENUS.push(m); return m; }
const LIN = 14;
function geo(m) { const n = m.pega().length, vis = Math.min(n, 9), h = vis * LIN + (m.t ? 30 : 14) + (m.sub ? 11 : 0), x = m.lado ? 6 : m.x !== undefined ? m.x : (W - m.w) / 2, y = m.lado ? 8 : m.y !== undefined ? m.y : (H - h) / 2; return { n, vis, h: m.lado ? 164 : h, x, y, y0: y + (m.t ? 22 : 7) + (m.sub ? 11 : 0) }; }
function passoMenu() {
  const m = MENUS[MENUS.length - 1]; if (m.passo) { m.passo(); return; } const it = m.pega(), q = geo(m); m.sel = Math.min(m.sel, it.length - 1); const mv = d => { m.sel = (m.sel + d + it.length) % it.length; som('menu'); };
  const seg = I.seg.cima || I.seg.baixo; m.rep = seg ? (m.rep || 0) + 1 : 0; const ry = Math.abs(I.y) > .5 ? Math.sign(I.y) : 0; const novo = ry && ry !== m.ry; m.ry = ry; if (I.ap.cima || (novo && ry < 0 && !I.seg.cima)) mv(-1); if (I.ap.baixo || (novo && ry > 0 && !I.seg.baixo)) mv(1); if (m.rep > 22 && m.rep % 6 === 0) mv(I.seg.cima ? -1 : 1);
  let a = it[m.sel], ok = I.conf; if (a.lr && (I.ap.esq || I.ap.dir)) { a.lr(I.ap.dir ? 1 : -1); som('menu'); }
  if (I.toque) { const i = Math.floor((I.toque.y - q.y0) / LIN) + m.rol; if (I.toque.x > q.x && I.toque.x < q.x + m.w && i >= m.rol && i < Math.min(it.length, m.rol + q.vis)) { ok = m.sel === i || !m.lado || it[i].n === 'Voltar'; if (!ok) som('menu'); m.sel = i; a = it[i]; } else if (m.lado && I.toque.x > q.x + m.w) ok = true; else if (I.toque.y < q.y0 && m.rol) mv(-1); }
  m.rol = lim(m.rol, m.sel - q.vis + 1, m.sel); m.rol = lim(m.rol, 0, Math.max(0, it.length - q.vis)); if (I.volta && !ok && m.sai !== 0) { m.volta ? m.volta() : fechar(); return; } if (ok) { if (a.off) som('nao'); else if (a.lr && !a.f) { a.lr(1); som('menu'); } else if (a.f) { som('ok'); a.f(); } }
}
function desMenu(m) {
  if (m.des) return m.des(); const it = m.pega(), q = geo(m); m.sel = Math.min(m.sel, it.length - 1); painel(q.x, q.y, m.w, q.h); txt(m.t, q.x + 10, q.y + 8, OURO); if (m.sub) txt(m.sub, q.x + 10, q.y + 19, '#a8b8d8');
  for (let i = m.rol; i < Math.min(it.length, m.rol + q.vis); i++) { const a = it[i], y = q.y0 + (i - m.rol) * LIN, s = i === m.sel; if (s) { ret(q.x + 4, y, m.w - 8, LIN - 1, OURO); ret(q.x + 4, y + LIN - 2, m.w - 8, 1, '#e8963e'); } const c = s ? '#241a30' : a.off ? '#7484a8' : a.cor || '#fff'; txt(a.n, q.x + 10, y + 3, c); if (a.d !== undefined) txt(a.d, q.x + m.w - 10, y + 3, c, { al: 1 }); }
  if (m.rol > 0) txt('·', q.x + m.w / 2, q.y0 - 7, OURO); if (m.rol + q.vis < it.length) { const y = q.y0 + q.vis * LIN; for (let i = 0; i < 3; i++) ret(q.x + m.w / 2 - 3 + i, y + i, 7 - i * 2, 1, OURO); }
  if (m.lado) { painel(154, 8, 160, 164); m.lado(it[m.sel], 154, 8, 160, 164); }
}
const VOLTAR = { n: 'Voltar', f: fechar };
const par = (s, x, y, w, c = '#fff', o = {}) => { const l = quebrar(s, w); l.forEach((a, i) => txt(a, x, y + i * 11, c, o)); return y + l.length * 11; };
const dinheiro = (x, y, al = 0) => { const s = String(S.din), w = larguraTxt(s) + 14; x -= w * al; g.drawImage(SP.moeda.c, ri(x), y - 2); txt(s, x + 14, y, OURO, { o: TINTA }); };

function opcoes() {
  const b = (k, n, d) => ({ n, d: S.op[k] ? 'sim' : 'não', lr: () => { S.op[k] = S.op[k] ? 0 : 1; salvar(); } }), v = (k, n) => ({ n, d: '< ' + S.op[k] + ' >', lr: d => { S.op[k] = (S.op[k] + d + 11) % 11; Som.volumes(); salvar(); } });
  abrirMenu({ t: 'Opções', w: 190, itens: () => [v('mus', 'Música'), v('sfx', 'Efeitos'), b('calmo', 'Modo calmo'), b('tremor', 'Tremor de tela'), b('flash', 'Clarões'), VOLTAR], sub: 'Calmo: menos dano e mais ar' });
}
function menuPausa() { som('menu'); abrirMenu({ t: 'Pausa', itens: [{ n: 'Continuar', f: fechar }, { n: 'Mapa', f: verMapa }, { n: 'Diário', f: verDiario }, { n: 'Controles', f: controles }, { n: 'Opções', f: opcoes }, { n: 'Pedir resgate', f: () => abrirMenu({ t: 'Puxar o cabo agora?', sub: S.op.calmo ? 'A carga vem junto.' : 'Metade da carga fica no fundo.', w: 190, itens: [{ n: 'Puxar', f: () => { MENUS.length = 0; J.g = null; J.fim = 60; } }, VOLTAR] }) }] }); }
function controles() { const n = NOMES[I.disp]; abrirMenu({ t: 'Controles', w: 230, itens: [{ n: 'Navegar', d: n.mover }, { n: 'Arpão (segure)', d: n.a }, { n: 'Sonar / atracar', d: n.b }, { n: 'Impulso', d: n.d }, { n: 'Bomba', d: n.c }, VOLTAR], sel: 5 }); }
function menuEstacao(e) {
  const v = J.carga.reduce((a, t) => a + TES[t].v, 0); abrirMenu({ t: 'Estação dos ' + (e.z * ZH) + ' m', w: 190, itens: () => [{ n: 'Mandar carga pra cima', d: J.carga.length ? '+' + v : '', off: !J.carga.length, f: () => { MENUS.pop(); mostrarVenda(vender()); } }, { n: 'Voltar ao farol', f: () => { MENUS.length = 0; irBase(); } }, { n: 'Mapa', f: verMapa }, { n: 'Continuar', f: fechar }] });
}

// ---------- venda ----------
function vender() {
  const q = {}; for (const t of J.carga) q[t] = (q[t] || 0) + 1; const r = { l: Object.keys(TES).filter(t => q[t]).map(t => [t, q[t]]), tot: 0, ped: null }; for (const [t, n] of r.l) r.tot += n * TES[t].v;
  S.din += r.tot; const p = PEDIDOS[S.ped]; if (p && q[p[0]]) { S.pedN += q[p[0]]; if (S.pedN >= p[1]) { S.din += p[2]; S.ped++; S.pedN = 0; r.ped = p; } } J.carga = []; guardarMapa(); salvar(); return r;
}
function mostrarVenda(r, fim) {
  let t = 0; const alt = Math.min(r.l.length, 10) * 12 + 48 + (r.ped ? 26 : 0), y = (H - alt) / 2; som('compra');
  MENUS.push({ passo() { t++; if (t < r.l.length * 7 && t % 7 === 0) som('moeda', 1 + t / 100); if ((I.conf || I.toque || I.volta) && t > 14) { if (t < r.l.length * 7) t = 999; else { MENUS.splice(MENUS.indexOf(this), 1); som('ok'); fim && fim(); } } },
    des() { painel(70, y, 180, alt); txt('Carga vendida', 160, y + 8, OURO, { al: .5 }); let k = 0; r.l.slice(0, 10).forEach(([a, n], i) => { if (t < i * 7) return; const Y = y + 24 + i * 12; desC(SP[a], 86, Y + 4); txt(n + ' ' + TES[a].n, 98, Y, '#fff'); txt('+' + n * TES[a].v, 238, Y, OURO, { al: 1 }); k = i; }); void k; const Y = y + 26 + Math.min(10, r.l.length) * 12; ret(82, Y, 156, 1, '#404c74'); txt('Total', 98, Y + 6, '#fff'); txt('+' + r.tot, 238, Y + 6, OURO, { al: 1 }); if (r.ped) { txt('Pedido da Ivone completo!', 160, Y + 20, '#d8f8a0', { al: .5 }); txt('+' + r.ped[2], 160, Y + 31, OURO, { al: .5 }); } } });
}

// ---------- mapa ----------
function verMapa() {
  if (!MAPA) prepararMundo(); const c = novaTela(LW, LH), x = c.getContext('2d'), no = CENA === cMar; for (let y = 0; y < LH; y++) for (let i = 0; i < LW; i++) if (MAPA[(y >> 2) * MW + (i >> 2)]) { const z = zonaDe(y * T), k = MUNDO.m[y * LW + i]; x.fillStyle = k === 2 ? OURO : k ? ZONAS[z].roc[2] : ['#2a7894', '#1c5a60', '#28345c', '#232c5c', '#301838'][z]; x.fillRect(i, y, 1, 1); }
  let sy = no ? J.p.y / T * 2 - 80 : 0; MENUS.push({ passo() { sy = lim(sy + I.y * 5, -10, LH * 2 - 150); if (I.toque) { if (I.toque.x > 268) return fechar(); sy = lim(sy + (I.toque.y > 90 ? 90 : -90), -10, LH * 2 - 150); som('menu'); } if (I.conf || I.volta) fechar(); },
    des() { ret(0, 0, W, H, '#05070f'); const X = 14, P = (a, b) => [X + a / T * 2, b / T * 2 - sy + 10], t = relogio; g.drawImage(c, 0, Math.max(0, sy / 2 - 5), LW, 95, X, Math.max(0, sy / 2 - 5) * 2 - sy + 10, LW * 2, 190); for (let z = 0; z < NZ; z++) { const y = z * ZH * 2 - sy + 10; if (y > -10 && y < H) { for (let i = 0; i < 240; i += 6) ret(X + i, y, 3, 1, '#404c74'); txt(z * ZH + ' m', 258, y + 3, ZONAS[z].eco); if (S.mer && (z <= S.est.length || !z)) quebrar(ZONAS[z].n, 58).forEach((s, i) => txt(s, 258, y + 14 + i * 10, '#a8b8d8')); } }
      const loz = ([a, b], k, n = 4) => { for (let i = -n; i <= n; i++) ret(a - n + Math.abs(i), b + i, (n - Math.abs(i)) * 2 + 1, 1, k); }; loz(P(DOCA.x, DOCA.y), '#ffb070', 3); for (const e of MUNDO.est) if (S.est.includes(e.z)) loz(P(e.x, e.y), '#8cf4e4', 3); MUNDO.salas.forEach((s, z) => { if (z <= nv('casco') && !S.frag[z]) { loz(P(s.x, s.y), t % 40 < 22 ? '#fff' : OURO, 5); loz(P(s.x, s.y), OURO, 3); } }); if (no && t % 24 < 16) { const [a, b] = P(J.p.x, J.p.y); ret(a - 2, b - 2, 5, 5, '#fff'); ret(a - 1, b - 1, 3, 3, '#ee5a4f'); }
      painel(252, H - 58, 64, 52); [['caco', OURO], ['estação', '#8cf4e4'], ['você', '#ee5a4f']].forEach(([s, k], i) => { loz([261, H - 47 + i * 11], k, 3); txt(s, 269, H - 51 + i * 11, '#fff'); }); txt(I.disp === 'toque' ? 'fechar' : 'mova · sair', 284, H - 18, '#a8b8d8', { al: .5 }); } });
}

// ---------- diário e cartas ----------
function verDiario() {
  const n = ESP.filter(e => S.cat[e.id]).length; abrirMenu({ t: `Diário ${n}/${ESP.length}`, itens: [...ESP.map(e => ({ n: S.cat[e.id] ? e.n : '???', e, off: !S.cat[e.id] })), VOLTAR], lado(a, x, y, w) {
    if (!a.e) { par('Use o sonar perto de um bicho para registrá-lo.', x + 10, y + 14, w - 20, '#a8b8d8'); return; } const e = a.e, k = S.cat[e.id], s = SP[e.id][relogio >> 4 & 1], es = Math.max(1, Math.min(2, Math.floor(Math.min(140 / s.w, 66 / s.h)))); ret(x + 6, y + 6, w - 12, 76, ZONAS[e.z].agua[0]); ret(x + 6, y + 50, w - 12, 32, ZONAS[e.z].agua[1]); g.save(); g.beginPath(); g.rect(x + 6, y + 6, w - 12, 76); g.clip(); if (k) desC(s, x + w / 2, y + 44 + Math.sin(relogio * .05) * 2, { s: es }); else txt('?', x + w / 2, y + 36, '#fff', { al: .5, z: 2, o: TINTA }); g.restore();
    txt(k ? e.n : 'Desconhecido', x + 10, y + 90, OURO); txt(ZONAS[e.z].n, x + 10, y + 101, ZONAS[e.z].eco); par(k ? e.d : 'Alguém mora aqui e ainda não foi apresentado.', x + 10, y + 116, w - 20); } });
}
function verCartas() { abrirMenu({ t: `Cartas ${S.gar.length}/12`, itens: [...CARTAS.map((c, i) => ({ n: S.gar.includes(i) ? c[0] : '???', i, off: !S.gar.includes(i), f: () => lerCarta(i) })), VOLTAR], lado(a, x, y, w) { desC(SP.garrafa, x + w / 2, y + 40, { s: 3 }); if (a.i === undefined) par('Garrafas com cartas da antiga faroleira. Há doze no mar.', x + 10, y + 84, w - 20, '#a8b8d8'); else if (a.off) par('Ainda está no fundo: ' + ZONAS[GARZ[a.i]].n + '.' + (GARZ.indexOf(GARZ[a.i]) < a.i ? ' Atrás de pedra rachada.' : ''), x + 10, y + 84, w - 20, '#a8b8d8'); else par(CARTAS[a.i][1].slice(0, 70) + '...', x + 10, y + 84, w - 20); } }); }

// ---------- oficina ----------
function oficina() {
  const it = () => [...Object.keys(UPS).map(k => { const u = UPS[k], n = nv(k), max = n >= u.p.length, tr = k === 'casco' && !max && !S.frag[n]; return { n: u.n, k, d: max ? 'máx' : tr ? 'caco' : u.p[n], off: max || tr || S.din < u.p[n], tr, max, f: () => { S.din -= u.p[n]; S.up[k] = n + 1; salvar(); som('compra'); } }; }), VOLTAR];
  abrirMenu({ t: 'Oficina', itens: it, lado(a, x, y, w) { desC(SP.ivone, x + 24, y + 22, { s: 1 }); txt('Ivone', x + 44, y + 12, OURO); dinheiro(x + 44, y + 26); if (!a.k) { par('Tudo soldado com carinho e fita isolante.', x + 10, y + 48, w - 20, '#a8b8d8'); return; } const u = UPS[a.k], n = nv(a.k); desC(SP[u.ic], x + 20, y + 58, { s: 1.5 }); txt(u.n, x + 34, y + 54, '#fff'); for (let i = 0; i < u.p.length; i++) ret(x + 10 + i * 14, y + 74, 11, 5, i < n ? OURO : '#2a4a88'); let Y = y + 88; for (const d of u.d) Y = par(d, x + 10, Y, w - 20, '#d4e4f8') + 3; if (a.tr) par(`Traga o caco do ${['Recife', 'fundo da Floresta', 'Cemitério', 'fundo da Fossa'][n]}.`, x + 10, Y, w - 20, '#ff9c50'); else if (!a.max && S.din < u.p[n]) txt('Faltam ' + (u.p[n] - S.din), x + 10, Y, '#ff9c50'); } });
}
function pedido() { const p = PEDIDOS[S.ped]; if (!p) return falar([['iv', 'Você já trouxe tudo o que eu podia querer. Agora eu só quero que você volte inteiro toda noite.']]); falar([['iv', p[3]], ['iv', `Traz ${p[1]} de ${TES[p[0]].n} e eu pago ${p[2]} por cima do preço. (${S.pedN} de ${p[1]})`]]); }

// ---------- o farol ----------
let _ceu = null;
function desCeu(h = 128) { if (!_ceu) { const cs = ['#10142c', '#20264c', '#403470', '#7a4080', '#c85a7a', '#ff9c70', '#ffd098'].map(hx); _ceu = novaTela(W, 128); const x = _ceu.getContext('2d'); for (let j = 0; j < 128; j++) for (let i = 0; i < W; i++) { const v = (j / 128) ** 1.25 * (cs.length - 1), k = Math.min(cs.length - 1, Math.floor(v + BAYER[j & 3][i & 3] / 16)); x.fillStyle = `rgb(${cs[k]})`; x.fillRect(i, j, 1, 1); } const r = rngDe(5); for (let i = 0; i < 46; i++) { x.fillStyle = r() < .3 ? '#fff' : '#a8b8d8'; x.fillRect(r() * W | 0, r() * 60 | 0, 1, 1); } } g.drawImage(_ceu, 0, h - 128); }
function criarFarol() { SP.farol = [0, 1].map(on => spr(38, 82, p => { for (let y = 24; y < 80; y++) { const w = 13 + (y - 24) * .16; p.b(19 - w / 2 | 0, y, w | 0, 1, (y - 24) % 22 < 11 ? R.branco : R.verm, 0); } for (let y = 24; y < 80; y++) { const w = 13 + (y - 24) * .16 | 0; for (let i = 0; i < w; i++) p.p((19 - w / 2 | 0) + i, y, ((y - 24) % 22 < 11 ? R.branco : R.verm)[i < 2 ? 0 : i < w * .55 ? 1 : i < w * .85 ? 2 : 3]); } p.r(9, 21, 20, 3, '#404c74').r(9, 21, 20, 1, '#8088b0'); for (let x = 9; x < 29; x += 4) p.r(x, 17, 1, 4, '#404c74'); p.r(13, 10, 12, 11, on ? '#fff6c8' : '#2a4a88').r(13, 10, 1, 11, '#404c74').r(24, 10, 1, 11, '#404c74').r(18, 10, 1, 11, '#404c74'); for (let i = 0; i < 7; i++) p.r(12 + i, 9 - i, 14 - i * 2, 1, '#b03050'); p.r(18, 1, 2, 3, '#404c74').r(16, 70, 6, 10, '#483048').r(17, 40, 3, 5, on ? OURO : '#30386a').r(17, 56, 3, 5, OURO); })); }
function desFeixe(x, y, a, l) { g.fillStyle = '#ffe9b0'; const c = Math.cos(a), s = Math.sin(a) * .22; for (let i = 6; i < l; i += 4) { const w = 2 + i * .13; g.globalAlpha = .34 * (1 - i / l); g.fillRect(ri(x + c * i), ri(y + s * i - w / 2), 4, ri(w)); } g.globalAlpha = 1; }
function desCena(t, on) {
  desCeu(); const mar = 128; g.fillStyle = '#ffd098'; for (let i = -11; i <= 11; i++) { const l = Math.sqrt(121 - i * i); if (i < 6) ret(226 - l, 112 + i, l * 2, 1, i % 4 === 3 ? '#ffb070' : '#fff0c0'); } for (let i = 0; i < 5; i++) { const x = (i * 90 + t * .05) % 400 - 50, y = 40 + i * 13; ret(x, y, 46, 3, '#7a4080'); ret(x + 8, y - 2, 26, 2, '#a05088'); }
  ret(0, mar, W, H - mar, '#1f4c78'); for (let j = 0; j < 13; j++) for (let i = 0; i < 9; i++) { const x = ((i * 43 + j * 17 + Math.sin(t * .02 + j) * 6) % 340) - 10; ret(x, mar + 2 + j * 4, 14 - j * .3, 1, j < 4 ? '#e8826e' : j % 2 ? '#3a78a0' : '#2c5f8c'); } for (let j = 0; j < 9; j++) ret(226 - 10 + Math.sin(t * .05 + j) * 4 + j, mar + 1 + j * 4, 20 - j * 2, 1, '#ffd098');
  for (let y = 0; y < 74; y++) { const w = 92 + Math.sin(y * .5) * 3 + y * .3 - (y < 5 ? (5 - y) * 4 : 0); ret(0, 106 + y, w, 1, y < 3 ? '#7cc870' : y < 5 ? '#3c8868' : y % 9 < 2 ? '#30243c' : '#483048'); if (y > 5) ret(w - 5, 106 + y, 5, 1, '#6a4458'); } ret(92, 132, 46, 3, '#b88868'); ret(92, 131, 46, 1, '#e8c088'); for (const x of [104, 122, 135]) ret(x, 135, 3, 16, '#785058');
  if (on) { const a = t * .016; desFeixe(50, 41, a, 280); desFeixe(50, 41, a + Math.PI, 280); } desC(SP.farol[on ? 1 : 0], 50, 67); for (let i = 0; i < 5; i++) if (S.frag[i]) ret(44 + i * 3, 36 + (i % 2) * 4, 2, 3, OURO); const b = Math.sin(t * .04) * 1.5; desC(SP.sub[t >> 5 & 1], 156, 136 + b); ret(140, 141, 34, 4, '#1f4c78'); ret(142, 141, 30, 1, '#7cc4ec');
  g.drawImage(SP.gato.c, 6, 5, 16, 14, 74, 94 + (t % 200 < 8 ? 1 : 0), 16, 14);
}
function desSuperficie(x0, y0) { desCeu(Math.min(H, y0) < 128 ? y0 : y0); if (y0 > 128) ret(0, 0, W, y0 - 128, '#10142c'); if (S.fim) { const a = relogio * .016; desFeixe(x0 + 52, y0 - 66, a, 300); desFeixe(x0 + 52, y0 - 66, a + Math.PI, 300); } desC(SP.farol[S.fim ? 1 : 0], x0 + 52, y0 - 40); }
function irBase(cb) {
  MENUS.length = 0; trocar(cBase, () => { const r = J && J.carga.length ? vender() : null; J = null; Som.musica('base'); cBase.menu(); if (r) mostrarVenda(r, cb); else cb && cb(); salvar(); });
}
const cBase = {
  passo() {}, des() { desCena(relogio, S.fim); if (!S.din && S.mer < 1) return; },
  menu() { MENUS.length = 0; abrirMenu({ base: 1, sai: 0, t: 'O farol', x: 186, y: 14, w: 126, itens: () => [{ n: 'Mergulhar', cor: OURO, f: sair }, { n: 'Oficina', f: oficina, d: Object.keys(UPS).some(k => { const n = nv(k), u = UPS[k]; return n < u.p.length && S.din >= u.p[n] && (k !== 'casco' || S.frag[n]); }) ? '!' : '' }, { n: 'Pedido', f: pedido, d: PEDIDOS[S.ped] ? S.pedN + '/' + PEDIDOS[S.ped][1] : '' }, { n: 'Diário', f: verDiario, d: ESP.filter(e => S.cat[e.id]).length + '/25' }, { n: 'Cartas', f: verCartas, d: S.gar.length + '/12' }, { n: 'Mapa', f: verMapa }, { n: 'Opções', f: opcoes }, { n: 'Título', f: () => { MENUS.length = 0; irTitulo(); } }] }); },
};
function sair() { const vai = z => { MENUS.length = 0; trocar(cMar, () => mergulhar(z)); }; if (!S.est.length) return vai(0); abrirMenu({ t: 'De onde sair?', itens: [{ n: 'Superfície', f: () => vai(0) }, ...S.est.map(z => ({ n: ZONAS[z].n, d: z * ZH + ' m', f: () => vai(z) })), VOLTAR], sel: S.est.length }); }

// ---------- final ----------
function escolherFim() {
  abrirMenu({ sai: 0, t: 'O último caco está quente.', w: 230, itens: [{ n: 'Levar o caco e acender o farol inteiro', f: () => fim('luz') }, { n: 'Deixar o caco com ela', f: () => fim('junto') }] });
}
function fim(k) { MENUS.length = 0; S.fim = k; const c = J.carga.length ? vender() : null; void c; salvar(); trocar(cFim, () => { cFim.t = 0; cFim.i = 0; J = null; Som.musica('fim'); som('farol'); }); }
const cFim = {
  t: 0, i: 0, passo() { this.t++; const l = FINAIS[S.fim]; if ((I.conf || I.toque) && this.t > 40) { this.t = 0; this.i++; som('menu'); if (this.i > l.length) irBase(() => falar([['br', 'Miau.'], ['iv', 'Tem coisa que você ainda não achou lá embaixo. O mar continua aberto, faroleiro.']])); } },
  des() { const l = FINAIS[S.fim], t = relogio, i = Math.min(this.i, l.length); if (this.i >= 2 && this.i < l.length) { ret(0, 0, W, H, '#05040c'); for (let k = 0; k < 40; k++) ret((k * 71) % W, ((k * 37 - t * .2) % H + H) % H, 1, 1, '#404c74'); const a = Math.sin(t * .02); if (S.fim === 'junto') { desC(SP.g4[1], 210, 84 + a * 3); desC(SP.sub[t >> 3 & 1], 112, 88 - a * 3); g.globalAlpha = .25; g.drawImage(luzRedonda(72), 40, 16); g.globalAlpha = 1; desC(SP.frag[t >> 4 & 1], 168, 82 + a * 2); } else { if (Math.sin(t * .03) > .2) { g.globalAlpha = .2; ret(0, 0, W, 60, '#ffe9b0'); g.globalAlpha = 1; } desC(SP.g4[Math.sin(t * .03) > .2 ? 1 : 0], 160, 96 + a * 3); } } else desCena(t, 1);
    if (this.i < l.length) { painel(20, 132, 280, 40); const s = quebrar(l[i], 258); s.forEach((q, k) => txt(q, W / 2, 140 + k * 11 + (s.length < 2 ? 5 : 0), '#fff', { al: .5 })); if (this.t > 40 && t % 40 < 26) txt('>', 290, 160, OURO); }
    else { painel(66, 34, 188, 112); txt('FIM', W / 2, 44, OURO, { al: .5, z: 3 }); [['Mergulhos', S.mer], ['Diário', ESP.filter(e => S.cat[e.id]).length + ' de 25'], ['Cartas', S.gar.length + ' de 12'], ['Pedidos', S.ped + ' de 10']].forEach(([a, b], k) => { txt(a, 84, 80 + k * 13, '#fff'); txt(b, 236, 80 + k * 13, OURO, { al: 1 }); }); } },
};

// ---------- título ----------
function irTitulo() { const f = () => { J = null; Som.musica('tit'); const tem = S.ini, novo = () => { const op = S.op; S = novoSave(); S.op = op; S.ini = 1; salvar(); MUNDO = null; MENUS.length = 0; comecar(); };
  MENUS.length = 0; abrirMenu({ sai: 0, t: '', x: 196, y: tem ? 72 : 88, w: 112, itens: [tem ? { n: 'Continuar', f: () => { MENUS.length = 0; prepararMundo(); irBase(); } } : { n: 'Jogar', f: novo }, ...(tem ? [{ n: 'Novo jogo', f: () => abrirMenu({ t: 'Apagar tudo e recomeçar?', w: 190, sel: 1, itens: [{ n: 'Sim, do zero', f: novo }, { n: 'Não!', f: fechar }] }) }] : []), { n: 'Controles', f: controles }, { n: 'Opções', f: opcoes }] }); }; if (CENA) trocar(cTit, f); else { CENA = cTit; f(); } }
function comecar() { prepararMundo(); trocar(cBase, () => { MENUS.length = 0; Som.musica('base'); falar(FALAS.intro, () => cBase.menu()); }); }
const cTit = { passo() {}, des() { desCena(relogio, S.fim); 'BREU'.split('').forEach((l, i) => { const x = 104 + i * 50, y = 16 + Math.sin(relogio * .03 + i * .7) * 2; txt(l, x, y + 3, '#7a4080', { z: 7, o: TINTA }); txt(l, x, y, '#fff6c8', { z: 7 }); }); } };

// ---------- laço ----------
window.pausaAuto = () => { if (CENA === cMar && J && !MENUS.length && !DLG && !IRIS && !J.fim) menuPausa(); };
window.voltarAndroid = () => _fila.add('pausa');
function desIris() { const t = IRIS.t, r = Math.max(0, t < 22 ? 1 - t / 22 : (t - 26) / 22) * 200; let x = W / 2, y = H / 2; if (CENA === cMar && J) { x = J.p.x - J.cam.x; y = J.p.y - J.cam.y; } for (let Y = 0; Y < H; Y += 2) { const d = Math.abs(Y - y); if (d >= r) ret(0, Y, W, 2, TINTA); else { const l = Math.sqrt(r * r - d * d); ret(0, Y, Math.max(0, x - l), 2, TINTA); ret(x + l, Y, W, 2, TINTA); } } }
let _pre = null;
function prePintar() { if (!J || !MUNDO) return; if (!_pre) { const z = [J.zona + 1, J.zona - 1].find(z => z >= 0 && z < NZ && !_tz[z]); if (z === undefined || J.zona < 0) return; _pre = { z, y: 0, c: novaTela(LW * T, ZH * T), m: MUNDO }; } if (_pre.m !== MUNDO || _tz[_pre.z]) { _pre = null; return; } for (let k = 0; k < 2 && _pre.y < ZH; k++, _pre.y++) for (let x = 0; x < LW; x++) pintarBloco(MUNDO, _pre.c, _pre.z, x, _pre.y); if (_pre.y >= ZH) { _tz[_pre.z] = _pre.c; if (!_ag[_pre.z]) { _ag[_pre.z] = criarAgua(_pre.z); _lg[_pre.z] = criarLonge(_pre.z); } _pre = null; } }
function quadro() {
  lerEntrada(); relogio++;
  if (IRIS) { IRIS.t++; if (IRIS.t === 23) IRIS.f(); if (IRIS.t >= 48) IRIS = null; if (IRIS && IRIS.t < 26) return; if (IRIS) { I.ap = {}; I.conf = I.volta = false; I.toque = null; } }
  if (DLG) passoDlg(); else if (MENUS.length) passoMenu(); else CENA.passo(); prePintar(); const m = CENA !== cMar || !!MENUS.length || !!DLG; if (m !== quadro.m) { quadro.m = m; document.body.classList.toggle('emmenu', m); if (m) { _joy.x = _joy.y = 0; _tq.clear(); } }
}
function pintar() { g.globalAlpha = 1; CENA.des(); const m = MENUS[MENUS.length - 1]; if (m && CENA === cMar && !m.base) { g.globalAlpha = .5; ret(0, 0, W, H, '#03040c'); g.globalAlpha = 1; } if (m) { desMenu(m); if (m.base) dinheiro(306, H - 14, 1); } if (DLG) desDlg(); if (IRIS) desIris(); if (Som.estaMudo) txt('mudo', W - 6, H - 12, '#fff', { al: 1, o: TINTA }); }
let _ant = 0, _ac = 0;
function laco(t) { requestAnimationFrame(laco); const d = Math.min(100, t - _ant); _ant = t; _ac += d; if (Math.abs(d - 1000 / 60) < 1.5) _ac = Math.max(_ac, 1000 / 60); let n = 0; while (_ac >= 1000 / 60 - .01 && n++ < 5) { _ac -= 1000 / 60; quadro(); } if (n) pintar(); if (_ac < 0) _ac = 0; }
function ajustar() { const q = document.getElementById('palco'), dpr = window.devicePixelRatio || 1, emPe = innerHeight > innerWidth, b = TOQUE ? 0 : 24, aw = q.clientWidth - b, ah = (TOQUE && emPe ? innerHeight * .5 : q.clientHeight) - b; let k = Math.min(aw / W, ah / H) * dpr; const f = Math.floor(k); if (f >= 1 && f / k > .8) k = f; cv.style.width = W * k / dpr + 'px'; cv.style.height = H * k / dpr + 'px'; }
addEventListener('resize', ajustar); new ResizeObserver(ajustar).observe(document.getElementById('palco')); ajustar();
criarSprites(); criarFarol(); irTitulo(); requestAnimationFrame(laco);
