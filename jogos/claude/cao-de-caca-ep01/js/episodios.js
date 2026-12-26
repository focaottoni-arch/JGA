// Lista de episódios. Para criar outro: escreva as cenas num arquivo novo e acrescente uma linha aqui.
// dev: 1 = episódio ainda sem final. Ao acrescentar cenas em caps/cenas, quem parou no fim continua exatamente dali.
// Regra do autor: todo episódio tem introdução, desenvolvimento, gameplay, cutscenes animadas e encerramento próprio.
const EPISODIOS = [
  { n: 1, titulo: 'O PILOTO', caps: ['Prólogo', 'O restaurante', 'Bastidores', 'O chefe', 'A saída', 'Perseguição', 'Encerramento'], cenas: () => [prologo, restaurante, bastidores, chefao, saida, fuga, noite] },
  { n: 2, titulo: 'ALVO NOVO', caps: ['A ligação', 'Lembrança', 'Dados do alvo', 'O despertar', 'O bunker', 'Do alto'], cenas: () => [ligacao, lembranca, dadosAlvo, despertar, bunker, doAlto] },
  { n: 3, titulo: 'PRIMEIRO, O TRÁFICO', caps: ['Alerta geral', 'A nova ala', 'Casa de máquinas', 'O homem careca', 'Um contra um', 'A confiança', 'A pergunta', 'A saída', 'Ao vivo'], cenas: () => [alertaGeral, novaAla, maquinas, homemCareca, umContraUm, confianca, pergunta, aSaida, aoVivo] },
];
const EP = () => EPISODIOS[S.ep] || EPISODIOS[0], doisN = n => String(n).padStart(2, '0'), epFeito = n => !!(S.eps[n] && S.eps[n].ok);
// S.pos = cena atual (igual ao total de cenas quando o episódio acabou), S.max = cena mais longe já aberta
function concluiEp() { const n = EP().n; S.eps[n] = { ...S.eps[n], max: EP().caps.length - 1, est: { ...S.est } }; if (!EP().dev) S.eps[n].ok = 1; S.pos = EP().caps.length; S.max = S.pos - 1; if (S.ep === 0) S.zerou = 1; salva(); }
const epMax = i => i === S.ep ? S.max : (S.eps[EPISODIOS[i].n] || {}).max || 0, epAberto = i => i <= S.ep || epFeito(EPISODIOS[i - 1].n) || !!(S.eps[EPISODIOS[i].n] || {}).livre;
function trocaEp(i) { const a = EP().n; S.eps[a] = { ...S.eps[a], max: S.max, pos: S.pos }; if (i !== S.ep) S.est = { quedas: 0, golpes: 0, perf: 0, t: 0 }; S.ep = i; S.max = (S.eps[EP().n] || {}).max || 0; }
function abreEp(i, c) { trocaEp(i); const p = (S.eps[EP().n] || {}).pos || 0; comeca(c ?? (p < EP().caps.length ? p : 0)); }
function liberaTudo() { EPISODIOS.forEach(e => { S.eps[e.n] = { ...S.eps[e.n], max: e.caps.length - 1, livre: 1 }; }); S.max = EP().caps.length - 1; salva(); }
