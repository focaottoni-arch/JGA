// node ferramentas/teste-relogio-ep16.js
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const vm = require('node:vm');

const script = readFileSync(join(__dirname,
  '../temporada-2/ep-03-a-chegada-a-prisao/relogio-da-missao.js'), 'utf8');
function abre(S) {
  const jogo = {
    S, MODO: 'cut', PAUSA: null, REVER: null, ROT: { i: 2 }, ep: 16, gravacoes: 0,
    document: { hidden: false }, VOZ: { atual: null }, som() {}, sons: 0,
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

const texto = j => j.chama('textoRelogio16()'), passa = (j, dt, n = 1) => { for (let i = 0; i < n; i++) j.chama(`passoRelogio16(${dt})`); };

// Antes de o guarda cair: sem relógio na tela e sem contagem, mesmo com um tempo salvo de outra vez.
const novo = abre({ pos: 2, max: 2, eps: {} });
passa(novo, 1, 15);
assert.equal(texto(novo), '--:--:--');
novo.jogo.S.eps[16] = { relogio: 3000, relogioV: 3, busca: { pistas: { mesa: true } } };
novo.jogo.MODO = 'luta';
passa(novo, 1, 5);
assert.equal(novo.chama('missao16EmCurso()'), false);
assert.equal(novo.jogo.S.eps[16].relogio, 3000);

// O acionamento começa a missão: 01:30:00 e investigação do zero.
novo.chama('ativaRelogio16()');
assert.equal(novo.chama('PRAZO16'), 5400);
assert.equal(texto(novo), '01:30:00');
assert.equal(novo.jogo.S.eps[16].busca, undefined);

// Conta um para um enquanto se joga, basquete e atividades incluídos. Cutscene, conversa e pausa não gastam.
for (const [modo, t] of [['cut', '01:30:00'], ['anda', '01:29:59'], ['basquete16', '01:29:58'], ['pista16', '01:29:57'], ['cut', '01:29:57']]) {
  novo.jogo.MODO = modo; passa(novo, 1); assert.equal(texto(novo), t, modo);
}
novo.jogo.MODO = 'anda';
novo.jogo.VOZ.atual = {}; passa(novo, 1, 5); assert.equal(texto(novo), '01:29:57'); novo.jogo.VOZ.atual = null;
novo.jogo.PAUSA = 'pausa'; passa(novo, 1, 5); assert.equal(texto(novo), '01:29:57'); novo.jogo.PAUSA = null;
novo.jogo.document.hidden = true; passa(novo, 1, 5); assert.equal(texto(novo), '01:29:57'); novo.jogo.document.hidden = false;
novo.jogo.ep = 15; passa(novo, 1, 5); novo.jogo.ep = 16; assert.equal(texto(novo), '01:29:57');   // só vale no EP 03
novo.jogo.REVER = { relogio: 100 }; passa(novo, 1, 5); assert.equal(texto(novo), '00:01:40'); novo.jogo.REVER = null;   // rever não mexe no save
assert.equal(texto(novo), '01:29:57');

// Os quatro avisos aparecem uma vez cada, e o relógio para no zero sem mudar mais nada.
const avisos = [];
while (novo.jogo.S.eps[16].relogio > 0) { novo.chama('ALERTA16.s = ""'); passa(novo, 1); const a = novo.chama('ALERTA16.s'); if (a) avisos.push([a, novo.jogo.S.eps[16].relogio]); }
assert.deepEqual(avisos, [['RESTAM 30 MINUTOS', 1800], ['RESTAM 15 MINUTOS', 900], ['RESTAM 5 MINUTOS', 300], ['RESTA 1 MINUTO', 60]]);
passa(novo, 1, 5);
assert.equal(texto(novo), '00:00:00');
assert.equal(novo.jogo.MODO, 'anda');

// Save de versões antigas: mantém a mesma fração do prazo, uma vez só.
const antigo = abre({ pos: 3, max: 3, eps: { 16: { parte01: 1, relogioV: 2, relogio: 7200, max: 3 } } });
antigo.jogo.ROT.i = 3;
assert.equal(texto(antigo), '00:45:00');
const outro = abre(JSON.parse(JSON.stringify(antigo.jogo.S)));
outro.jogo.ROT.i = 3;
assert.equal(texto(outro), '00:45:00');
console.log('Relógio do EP 03: 01:30:00 depois do guarda, pausas, avisos, zero, rever e saves antigos OK.');
