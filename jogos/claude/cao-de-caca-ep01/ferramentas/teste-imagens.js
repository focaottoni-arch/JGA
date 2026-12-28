// node ferramentas/teste-imagens.js [pasta]   Abre todas as folhas do jogo, confere se nenhuma sai em branco e simula folhas que somem no meio do jogo.
const { chromium } = require('playwright'), path = require('node:path'), assert = require('node:assert/strict');
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }), p = await b.newPage({ viewport: { width: 800, height: 360 } }), er = [];
  p.on('pageerror', e => er.push(e.message));
  await p.goto('file://' + path.resolve(process.argv[2] || path.join(__dirname, '..')) + '/index.html'); await p.waitForTimeout(2000);
  const r = await p.evaluate(async () => {
    const r = { n: 0, ruins: [] };
    for (const f of Object.values(FOTOS)) { try { const b = await abreFolha(f), v = visivel(b, 1); if (v < f.ref * .9) r.ruins.push(f.n); b.close(); r.n++; } catch (e) { r.ruins.push(f.n + ': ' + e.message); } }
    return r;
  });
  assert.deepEqual(r.ruins, []);
  const alvo = ['17-bracos16', '17-basquete-ataque16', 'predio16'];
  await p.evaluate(async l => {
    window.uso = setInterval(() => l.forEach(n => IMG[n]), 30); await new Promise(ok => setTimeout(ok, 1500));
    for (const n of l) { const f = FOTOS[n]; f.b.close(); f.b = await createImageBitmap(new ImageData(f.i.width, f.i.height)); }
  }, alvo);
  await p.waitForTimeout(12000);
  const q = await p.evaluate(l => ({ feitas: MEM.refeitas, ok: l.map(n => { const f = FOTOS[n]; return !!f.b && visivel(f.b, 1) > f.ref * .9; }) }), alvo);
  assert.deepEqual(q.ok, [true, true, true]); assert.equal(q.feitas, 3); assert.deepEqual(er, []);
  console.log('Imagens: ' + r.n + ' folhas abertas e visíveis; folha que some no meio do jogo volta sozinha.'); await b.close();
})();
