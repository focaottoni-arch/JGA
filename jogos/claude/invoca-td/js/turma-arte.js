// Desenho dos cinco da versão 1.4. A folha turma.png tem corvo (0 a 3), cartas (4 a 6) e espada (7).
const pecinha = (g, i, x, y, a = 0, z = 1, fx = 1) => { g.save(); g.translate(Math.round(x), Math.round(y)); if (a) g.rotate(a); g.scale(z * fx, z); g.drawImage(IMG.turma, i * 24, 0, 24, 24, -12, -12, 24, 24); g.restore(); };
Object.assign(ERGUE, { espada: 1 });
Object.assign(ALTO, { espada(g, c) { const y = c.y - (c.T < .3 ? (1 - (c.T / .3) ** 2) * 80 : 0); g.globalAlpha = Math.min(1, c.T * 9, c.vi * 6); pecinha(g, 7, c.x, y - 9, Math.PI, 1.3); g.globalAlpha = 1; } });
Object.assign(TIRO, {
  corvo(g, p, t) { pecinha(g, Math.floor(t * 14 + p.d) % 4, p.x, p.y, 0, 1, Math.cos(p.a) < 0 ? -1 : 1); },
  seringa(g, p) { const c = Math.cos(p.a), s = Math.sin(p.a); linhaP(g, [[p.x - c * 7, p.y - s * 7], [p.x + c * 4, p.y + s * 4]], '#20242c', 5); linhaP(g, [[p.x - c * 6, p.y - s * 6], [p.x + c * 3, p.y + s * 3]], '#b4c83c', 3); linhaP(g, [[p.x + c * 4, p.y + s * 4], [p.x + c * 9, p.y + s * 9]], '#e0e4ec', 1); },
  carta(g, p, t) { if (p.q > 5) disco(g, p.x, p.y, 13, '#ffd86c', .35); pecinha(g, p.q > 5 ? 6 : p.q % 2 ? 4 : 5, p.x, p.y, t * 14, .8); },
});
Object.assign(CHAO, { arsenal(g, c, t) { const a = Math.min(1, c.vi, c.T * 3); aro(g, c.x, c.y, c.u.s.al, .8, '#6cf0a0', 2, a * .7); aro(g, c.x, c.y, c.u.s.al * (.4 + .6 * ((t * .7) % 1)), .8, '#2c7c5c', 2, a * .5); } });
Object.assign(CEU, {
  revoada(g, c) { g.globalAlpha = .28 * Math.min(1, c.vi, c.T * 3); g.fillStyle = '#0c0c1c'; g.fillRect(0, 0, 800, 360); g.globalAlpha = 1; },
  ato(g, c) { const a = Math.min(1, c.T * 5, c.vi * 4); g.globalAlpha = .55 * a; g.fillStyle = '#0c1024'; g.fillRect(0, 0, 800, 360); g.globalAlpha = 1; if (c.T > .25 && c.T < 1.65) { const k = Math.floor(c.T / .09), b = k * 2.4; heroi(g, 'isolda', ficha('isolda').e, 3, c.x + Math.cos(b) * 34, c.y + Math.sin(b) * 12, 1, Math.cos(b) > 0 ? -1 : 1); } },
  mao(g, c, t) { const a = Math.min(1, c.vi * 3); g.globalAlpha = .4 * a; g.fillStyle = '#180c14'; g.fillRect(0, 60, 800, 74); g.globalAlpha = a; c.c.forEach((q, i) => { const k = cl((c.T - i * .16) * 6, 0, 1); if (k <= 0) return; const x = 400 + (i - 2) * 48, y = 97 - (1 - k) * 60; pecinha(g, q > 5 ? 6 : q % 2 ? 4 : 5, x, y, (i - 2) * .04, 2.6); g.font = '16px ' + F1; g.textAlign = 'center'; g.fillStyle = '#24202c'; g.fillText(BARALHO[q][0], x, y - 15); }); g.globalAlpha = 1; },
});
Object.assign(EFEITO, { estoc(g, f) { const k = f.v / f.m; linhaP(g, [[f.x, f.y], [f.x1, f.y1]], '#8ca4ff', 4 * k); linhaP(g, [[f.x, f.y], [f.x1, f.y1]], '#ffffff', 1); disco(g, f.x1, f.y1, 6 * k, '#ffffff', .8); } });
function turmaUn(g, u, x, y, t) {
  if (u.barm) pecinha(g, 7, x - 14 * u.dir, y - 26 + Math.sin(t * 3 + u.i) * 2, -.5 * u.dir, .7);
  if (u.id === 'isolda' && u.foco) { const n = u.foco; for (let i = 0; i < n; i++) pxr(g, x - n * 1.5 + i * 3, y - 50, 2, 2, n > 9 ? '#ffe45c' : '#a4b8ff'); if (u.riv) aro(g, u.riv.x, u.riv.y, 12 + (u.riv.boss ? 20 : 0), .5, '#a4b8ff', 1, .8); }
}
