// node ferramentas/teste-relogio-ep16.js
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const vm = require('node:vm');

const script = readFileSync(join(__dirname,
  '../temporada-2/ep-03-a-chegada-a-prisao/relogio-da-missao.js'), 'utf8');
function abre(S) {
  const jogo = {
    S, MODO: 'cut', PAUSA: null, REVER: null, ROT: null, ep: 16, gravacoes: 0,
    document: { hidden: false },
    addEventListener() {},
    cl: (v, a, b) => Math.max(a, Math.min(b, v)),
    doisN: n => String(n).padStart(2, '0'),
  };
  jogo.EP = () => ({ n: jogo.ep });
  jogo.salva = () => { jogo.gravacoes++; };
  vm.createContext(jogo);
  vm.runInContext(script, jogo);
  return { jogo, chama: codigo => vm.runInContext(codigo, jogo) };
}

const novo = abre({ pos: 2, max: 2, eps: {} });
novo.chama('passoRelogio16(15)');
assert.equal(novo.chama('textoRelogio16()'), '--:--:--');
assert.equal(novo.jogo.gravacoes, 0);
novo.chama('ativaRelogio16()');
assert.equal(novo.chama('textoRelogio16()'), '04:00:00');
for (const [modo, texto] of [['cut','03:59:48'],['anda','03:59:36'],
  ['luta','03:59:24'],['escalada16','03:59:12'],['cut','03:59:00']]) {
  novo.jogo.MODO = modo;
  novo.chama('passoRelogio16(1)');
  assert.equal(novo.chama('textoRelogio16()'), texto);
}
novo.jogo.PAUSA = 'pausa';
novo.chama('passoRelogio16(10)');
assert.equal(novo.chama('textoRelogio16()'), '03:59:00');
novo.jogo.PAUSA = null;
novo.jogo.ep = 15;
novo.chama('passoRelogio16(10)');
assert.equal(novo.chama('textoRelogio16()'), '03:59:00');

novo.jogo.ep = 16;
novo.jogo.REVER = {};
novo.chama('ativaRelogio16(); passoRelogio16(2)');
assert.equal(novo.chama('textoRelogio16()'), '03:59:36');
novo.jogo.REVER = null;
novo.chama('ativaRelogio16()');
assert.equal(novo.chama('textoRelogio16()'), '03:59:00');
novo.chama('passoRelogio16(2000)');
assert.equal(novo.chama('textoRelogio16()'), '00:00:00');
assert.equal(novo.jogo.MODO, 'cut');

const antigo = abre({ pos: 2, max: 2, eps: { 16: { parte01: 1, relogio: 53998, max: 2 } } });
assert.equal(antigo.jogo.S.pos, 3);
assert.equal(antigo.jogo.S.eps[16].relogio, 14398);
assert.equal(antigo.chama('textoRelogio16()'), '03:59:58');
const recarregado = abre(JSON.parse(JSON.stringify(antigo.jogo.S)));
recarregado.chama('ativaRelogio16()');
assert.equal(recarregado.chama('textoRelogio16()'), '03:59:58');
console.log('Timer do EP 03: ativação, avanço entre modos, pausa, replay, zero e migração OK.');
