// Lista de episódios. Para criar o EP 02: escreva as cenas dele num arquivo novo e acrescente uma linha aqui.
// Regra do autor: todo episódio tem introdução, desenvolvimento, gameplay, cutscenes animadas e encerramento próprio.
const EPISODIOS = [
  { n: 1, titulo: 'O PILOTO', caps: ['Prólogo', 'O restaurante', 'Bastidores', 'O chefe', 'A saída', 'Perseguição', 'Encerramento'], cenas: () => [prologo, restaurante, bastidores, chefao, saida, fuga, noite] },
];
const EP = () => EPISODIOS[S.ep] || EPISODIOS[0], doisN = n => String(n).padStart(2, '0'), epFeito = n => !!(S.eps[n] && S.eps[n].ok);
// S.pos = cena atual (igual ao total de cenas quando o episódio acabou), S.max = cena mais longe já aberta
function concluiEp() { const n = EP().n; S.eps[n] = { ok: 1, max: EP().caps.length - 1, est: { ...S.est } }; S.pos = EP().caps.length; S.max = S.pos - 1; S.zerou = 1; salva(); }
function abreEp(i) { const a = EP().n; S.eps[a] = { ...S.eps[a], max: S.max }; S.ep = i; S.pos = 0; S.max = (S.eps[EP().n] || {}).max || 0; S.est = { quedas: 0, golpes: 0, perf: 0, t: 0 }; salva(); comeca(0); }
