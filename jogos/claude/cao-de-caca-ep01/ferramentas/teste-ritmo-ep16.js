// node ferramentas/teste-ritmo-ep16.js
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const arquivo = path.join(__dirname, '../temporada-2/ep-03-a-chegada-a-prisao/ritmo-da-escalada.js');
const motor = vm.runInNewContext(fs.readFileSync(arquivo, 'utf8') + `
  ({ novaEscalada16, passoEscalada16, tocaEscalada16, RITMO16 });
`);
const { novaEscalada16, passoEscalada16, tocaEscalada16, RITMO16 } = motor;

function jogaBatidas(jitter = 0) {
  const r = novaEscalada16();
  const janelas = new Set();
  for (let i = 0; i < 5600 && !r.fim; i++) {
    passoEscalada16(r, i % 4 ? 1 / 60 : 1 / 37);
    janelas.add(r.janela);
    const atraso = jitter * Math.sin(r.batidas * 1.8);
    if (!r.resolvido && r.t >= r.alvo + atraso && r.t <= r.alvo + r.janela) {
      tocaEscalada16(r, r.espera);
    }
  }
  assert(r.fim);
  assert.equal(r.ponto, RITMO16.alvo);
  assert(r.t >= 60 && r.t <= 90, r.t);
  assert.equal(janelas.size, 4);
  return r.t;
}

const perfeito = jogaBatidas();
jogaBatidas(.095);

const seguido = novaEscalada16();
for (let i = 0; i < 6000; i++) {
  passoEscalada16(seguido, 1 / 60);
  tocaEscalada16(seguido, (i % 2) ? 'A' : 'B');
}
assert(!seguido.fim);
assert.equal(seguido.ponto, 0);

const r = novaEscalada16();
for (let i = 0; i < 19; i++) {
  while (r.t < r.alvo) passoEscalada16(r, 1 / 60);
  const outra = r.espera === 'A' ? 'B' : 'A';
  assert.equal(tocaEscalada16(r, r.espera), 'Perfeito');
  assert.equal(r.espera, outra);
  assert.equal(tocaEscalada16(r, outra), '');
  while (r.resolvido) passoEscalada16(r, 1 / 60);
}
assert.equal(r.base, 18);
assert.equal(r.ponto, 19);
while (r.t < r.alvo) passoEscalada16(r, 1 / 60);
assert.equal(tocaEscalada16(r, r.espera === 'A' ? 'B' : 'A'), 'Mão trocada');
assert.equal(r.ponto, 18.25);
const batida = r.batidas;
while (r.batidas < batida + 5) passoEscalada16(r, 1 / 60);
assert.equal(r.ponto, 18);

console.log('Escalada: ' + perfeito.toFixed(1) + ' s no ritmo, quatro janelas, pausa, retenção parcial e bloqueio de toques repetidos.');
