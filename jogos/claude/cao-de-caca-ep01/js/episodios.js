// Lista de episódios. Para criar outro: escreva as cenas num arquivo novo e acrescente uma linha aqui.
// semFita: capítulos que são só luta, sem cena para o gravador.
// dev: 1 = episódio ainda sem final. Ao acrescentar cenas em caps/cenas, quem parou no fim continua exatamente dali.
// Regra do autor: todo episódio tem introdução, desenvolvimento, gameplay, cutscenes animadas e encerramento próprio.
const EPISODIOS = [
  { n: 1, titulo: 'O PILOTO', caps: ['Prólogo', 'O restaurante', 'Bastidores', 'O chefe', 'A saída', 'Perseguição', 'Encerramento'], cenas: () => [prologo, restaurante, bastidores, chefao, saida, fuga, noite] },
  { n: 2, titulo: 'ALVO NOVO', caps: ['A ligação', 'Lembrança', 'Dados do alvo', 'O despertar', 'O bunker', 'Do alto'], cenas: () => [ligacao, lembranca, dadosAlvo, despertar, bunker, doAlto] },
  { n: 3, titulo: 'PRIMEIRO, O TRÁFICO', caps: ['Alerta geral', 'A nova ala', 'Casa de máquinas', 'O homem careca', 'Um contra um', 'A confiança', 'A pergunta', 'A saída', 'Ao vivo'], semFita: [4], cenas: () => [alertaGeral, novaAla, maquinas, homemCareca, umContraUm, confianca, pergunta, aSaida, aoVivo] },
  { n: 4, titulo: 'MARCAS DO PASSADO', dev: 1, caps: ['A investigação', 'A assinatura', 'As gravações'], cenas: () => [aInvestigacao, aAssinatura, asGravacoes] },
  { n: 5, titulo: 'CAÇA AO FANTASMA', dev: 1, caps: ['O suspeito', 'Perseguição', 'O prédio', 'O salto', 'O rádio'], semFita: [1], cenas: () => [oSuspeito, persegue, oPredio, oSalto, oRadio] },
  { n: 6, titulo: 'O PREÇO DA INFORMAÇÃO', dev: 1, caps: ['O quarto', 'Novas informações', 'O bar', 'A arena', 'Martelo', 'Vértice', 'Mandinga', 'Titã', 'Imperador', 'A pergunta'], cenas: () => [oQuarto, novasInfo, oBar, aArena, vsMartelo, vsVertice, vsMandinga, vsTita, vsImperador, aPergunta] },
  { n: 7, titulo: 'O OUTRO LADO DA MOEDA', cont: 1, caps: ['A reunião', 'As ruas da cidade', 'O bêbado', 'Confusão no bar', 'O inconveniente', 'O ringue', 'Ligando os pontos', 'Encerramento'], cenas: () => [aReuniao, asRuas, oBebado, confusao, vsBebado, oRingue, ligandoPontos, fimBrayan] },
  { n: 8, titulo: 'UMA NOVA APARÊNCIA', dev: 1, caps: ['A barbearia', 'Os oito homens', 'O confronto', 'Não me sigam'], semFita: [2], cenas: () => [aBarbearia, osOito, oConfronto, naoMeSigam] },
  { n: 9, titulo: 'O PROJETO DE ELIMINAÇÃO', dev: 1, caps: ['O banco', 'Mar aberto', 'A praia', 'Os galpões', 'O administrativo', 'A lista', 'A saída da ilha', 'A escolha', 'O começo do jogo'], cenas: () => [oBanco, marAberto, aPraia, osGalpoes, oAdministrativo, aLista, saidaIlha, aEscolha, comecoDoJogo] },
  { n: 10, titulo: 'O CÃO DE CAÇA', caps: ['O caso', 'O Poço', 'A pesquisa', 'Antes e depois', 'A mesma marca', 'A ligação', 'Debaixo do viaduto', 'A gravação', 'O Cão de Caça'], cenas: () => [oCaso10, oPoco10, aPesquisa10, antesDepois10, mesmaMarca10, aLigacao10, oEncontro10, aGravacao10, oCaoDeCaca10] },
  { n: 11, titulo: 'SAMURAI', cont: 1, caps: ['Uma semana atrás', 'O alto do prédio', 'A cidade', 'Fechado', 'O campeão', 'Samurai contra Imperador', 'Não foi o suficiente'], cenas: () => [umaSemana11, oAlto11, aCidade11, fechado11, oCampeao11, aLuta11, oFracasso11] },
];
const EP = () => EPISODIOS[REVER ? REVER.ep : S.ep] || EPISODIOS[0], doisN = n => String(n).padStart(2, '0'), epFeito = n => !!(S.eps[n] && S.eps[n].ok);
// S.pos = cena atual (igual ao total de cenas quando o episódio acabou), S.max = cena mais longe já aberta
function concluiEp() { const n = EP().n; if (ROT) S.fita[ROT.k] = 1; S.eps[n] = { ...S.eps[n], max: EP().caps.length - 1, est: { ...S.est } }; if (!EP().dev) S.eps[n].ok = 1; S.pos = EP().caps.length; S.max = S.pos - 1; if (S.ep === 0) S.zerou = 1; salva(); }
const epMax = i => i === S.ep ? S.max : (S.eps[EPISODIOS[i].n] || {}).max || 0, epVisto = i => (i === S.ep ? S.pos : (S.eps[EPISODIOS[i].n] || {}).pos || 0) >= EPISODIOS[i].caps.length, epAcabou = i => { const e = EPISODIOS[i]; return epFeito(e.n) || epVisto(i) || !!S.fita[e.n + '.' + (e.caps.length - 1)] || !!(S.eps[e.n] || {}).livre; },  // terminou uma vez, vale para sempre: rever um capítulo ou começar um jogo novo não fecha o próximo
  epAberto = i => i <= S.ep || epAcabou(i - 1) || (S.eps[EPISODIOS[i].n] || {}).max > 0 || !!(S.eps[EPISODIOS[i].n] || {}).livre;
const epNovo = () => { for (let i = EPISODIOS.length - 1; i > S.ep; i--) if (epAberto(i)) return (S.eps[EPISODIOS[i].n] || {}).max > 0 || (S.eps[EPISODIOS[i].n] || {}).pos > 0 || S.fita[EPISODIOS[i].n + '.0'] ? 0 : i; return 0; };  // o episódio mais novo, aberto e ainda não jogado
function trocaEp(i) { const a = EP().n; S.eps[a] = { ...S.eps[a], max: S.max, pos: S.pos }; if (i !== S.ep) S.est = { quedas: 0, golpes: 0, perf: 0, t: 0 }; S.ep = i; S.max = (S.eps[EP().n] || {}).max || 0; }
function abreEp(i, c) { trocaEp(i); const p = (S.eps[EP().n] || {}).pos || 0; comeca(c ?? (p < EP().caps.length ? p : 0)); }
function liberaTudo() { EPISODIOS.forEach(e => { S.eps[e.n] = { ...S.eps[e.n], max: e.caps.length - 1, livre: 1 }; }); S.max = EP().caps.length - 1; salva(); }
// Cenas já assistidas (S.visto) e fitas do gravador (S.fita). Quem vem de uma versão antiga ganha as fitas do que já passou;
// as cenas refeitas na 1.4 e a do detetive contam como novas, e quem já tinha terminado o EP 03 volta para a saída.
if (!S.visto || !S.fita) { S.visto = {}; S.fita = {}; EPISODIOS.forEach((e, i) => { const q = S.eps[e.n] || {}, at = i === S.ep, m = at ? S.max : q.max || 0, n = q.ok ? m + 1 : q.livre ? (at ? S.pos : q.pos || 0) : m; for (let c = 0; c < Math.min(n, e.caps.length); c++) { S.fita[e.n + '.' + c] = 1; if (e.n < 3 || c < 7) S.visto[e.n + '.' + c] = 9999; } }); if (S.eps[3] && S.eps[3].ok) { S.eps[3].pos = 7; if (S.ep === 2) S.pos = 7; } salva(); }
