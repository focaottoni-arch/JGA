// node ferramentas/teste-pistas-ep16.js
// Confere a regra das cinco pistas nas 120 ordens possíveis, com o save lido de volta entre uma pista e outra.
const assert = require('node:assert/strict'), { readFileSync } = require('node:fs'), { join } = require('node:path'), vm = require('node:vm');
const script = readFileSync(join(__dirname, '../temporada-2/ep-03-a-chegada-a-prisao/investigacao.js'), 'utf8');
const abre = S => { const j = { S, REVER: null, CHEGADA16: { patio: [784, 852, 1], celas: [10, 20, 2] }, gravou: 0, addEventListener() {} }; j.salva = () => { j.gravou++; }; vm.createContext(j); vm.runInContext(script, j); return { j, chama: c => vm.runInContext(c, j) }; };
const IDS = ['caderno', 'mesa', 'bilhete', 'documentos', 'quadra'], ordens = l => l.length < 2 ? [l] : l.flatMap((x, i) => ordens(l.filter((_, k) => k !== i)).map(r => [x, ...r]));
const todas = ordens(IDS);
assert.equal(todas.length, 120);
for (const ordem of todas) {
  let S = { eps: { 16: { relogio: 5000 } } };
  ordem.forEach((id, i) => {
    let t = abre(S);
    t.chama('var B = progressoEdgar16()');
    assert.equal(t.chama('qtdPistas16(B)'), i);
    assert.equal(t.chama('investigacaoCompleta16(B)'), false);
    t.chama('B.deduziu = true'); assert.equal(t.chama('edgarNaBiblioteca16()'), false, 'Edgar antes da hora'); t.chama('delete B.deduziu');
    assert.equal(t.chama(`anotaPista16(B, '${id}')`), true);
    assert.equal(t.j.gravou, 1, 'grava na hora');
    assert.equal(t.chama(`anotaPista16(B, '${id}')`), false, 'pista repetida');
    assert.equal(t.chama("anotaPista16(B, 'inventada')"), false);
    S = JSON.parse(JSON.stringify(S));
  });
  const t = abre(S);
  t.chama('var B = progressoEdgar16()');
  assert.equal(t.chama('investigacaoCompleta16(B)'), true);
  assert.equal(t.chama('edgarNaBiblioteca16()'), false);   // ainda falta a dedução
  t.chama('B.deduziu = true');
  assert.equal(t.chama('edgarNaBiblioteca16()'), true);
}
const velho = abre({ eps: { 16: { busca: { v: 3, local: 'celas', pistas: { caderno: true, mesa: true }, achou: true } } } });
velho.chama('var B = progressoEdgar16()');
assert.equal(velho.chama('[qtdPistas16(B), B.v, B.achou, B.x].join()'), '2,4,false,10');
console.log('Pistas do EP 03: 120 ordens, save entre pistas, repetição, Edgar na hora certa e save antigo OK.');
