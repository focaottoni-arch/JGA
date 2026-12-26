// Galeria de personagens. Só entra quem falou ou pesou na história, e só aparece depois de encontrado: antes disso é uma sombra, sem nome.
// ap: [episódio, capítulo] em que a pessoa aparece. r: retratos, o último já liberado vale. tx: textos que se abrem conforme a história anda.
// Limites do autor: não dizer se Brayan é o nome verdadeiro, nem adiantar nada que a história ainda não mostrou.
const GENTE = [
  { r: [[1, 1, 'd17'], [6, 1, 'l17'], [8, 0, 'l8o'], [12, 0, 'l12o']], n: '17', p: 'Agente da CCA', tx: [[1, 0, 'Um número no lugar do nome. Não sonha, não pergunta, obedece.'], [3, 5, 'Trabalha sozinho e não perde a calma.'], [8, 0, 'Mudou o cabelo depois que viram o rosto dele.'], [9, 8, 'Ouviu sobre a lista. Não acreditou.'], [12, 6, 'Perguntaram em quê ele confia. Respondeu: na próxima ordem.']], f: 'O vinho caiu.' },
  { r: [[2, 0, 'valvula']], n: 'VÁLVULA', p: 'A voz do rádio', tx: [[2, 0, 'Passa as missões ao 17. Ninguém viu o rosto por trás da voz.'], [6, 1, 'Sempre sabe um pouco mais do que conta.']] },
  { r: [[7, 0, 'bra'], [12, 4, 'b12']], n: 'BRAYAN', p: 'Integrante da organização', tx: [[7, 0, 'Fala alto, dorme pouco e não leva desaforo para casa.'], [7, 6, 'Já foi o #12-7. Conhece o 17 desde criança.'], [9, 5, 'Leu a lista que não devia e jogou o rádio no mar.'], [9, 8, 'Sentou no banco ao lado do 17 e contou tudo.'], [12, 4, 'Guardou o uniforme da CCA. Para não esquecer.'], [12, 5, 'Foi oferecido em troca de um portão aberto.']], f: 'Uma pessoa só. Ótimo. Já fiquei bem mais calmo.' },
  { r: [[4, 0, 'det']], a: [3, 8], n: 'MICHAEL AURORA', p: 'Detetive', tx: [[3, 8, 'Vinte anos de casos resolvidos. Este não deixa ele dormir.'], [5, 3, 'Perseguiu um homem de preto pelos telhados. E perdeu.'], [10, 0, 'Levou o caso para casa. Literalmente.'], [10, 8, 'Agora sabe como chamar o homem que procura.']], f: 'Uma assinatura. Quem assina quer ser reconhecido.', fe: [10, 0] },
  { r: [[2, 1, 'k12']], n: '#12-7', p: 'Equipe 7', tx: [[2, 1, 'O menino que dividia o treino com o 17.'], [7, 6, 'Cresceu. Hoje atende por Brayan.']] },
  { r: [[2, 1, 'instrutor']], n: 'O INSTRUTOR', p: 'CCA', tx: [[2, 1, 'Ensinou a equipe 7 a lutar. Nunca ensinou a parar.']] },
  { r: [[9, 1, 'central']], n: 'CENTRAL', p: 'CCA', tx: [[9, 1, 'Dá ordens e não responde perguntas.'], [9, 7, 'Mandou não ler os documentos. E sabia por quê.']], f: 'Perguntas não fazem parte do protocolo.', fe: [9, 7] },
  { r: [[1, 2, 'chefe']], n: 'O CHEFE', p: 'Chefe de cozinha', tx: [[1, 2, 'Primeiro alvo que vimos. Reconheceu o terno na hora.']], f: 'Cliente não entra na cozinha. Saída é por ali.' },
  { r: [[1, 1, 'garcom']], n: 'O GARÇOM', p: 'Restaurante', tx: [[1, 1, 'Educado até o fim do expediente.']], f: 'Boa noite, senhor! Mesa para um?' },
  { r: [[1, 1, 'mulher']], n: 'A MULHER DO VINHO', p: 'Restaurante', tx: [[1, 1, 'O vestido branco não sobreviveu ao jantar.']], f: 'Eu VI que caiu! Caiu em MIM!' },
  { r: [[1, 1, 'homem']], n: 'O ACOMPANHANTE', p: 'Restaurante', tx: [[1, 1, 'Sabia o preço do vestido. Fez questão de avisar.']] },
  { r: [[3, 3, 'careca']], n: 'O HOMEM CARECA', p: 'Bunker', tx: [[3, 3, 'O último de pé dentro do bunker.'], [3, 6, 'Fez ao 17 uma pergunta que ninguém tinha feito.']] },
  { r: [[4, 0, 'apr']], a: [3, 8], n: 'A APRESENTADORA', p: 'Plantão de notícias', tx: [[3, 8, 'Contou à cidade o que havia embaixo da fábrica de leite.']] },
  { r: [[4, 0, 'per']], n: 'A PERITA', p: 'Polícia', tx: [[4, 0, 'Achou a marca riscada em cada cápsula.']] },
  { r: [[4, 2, 'tec']], n: 'O TÉCNICO', p: 'Polícia, no fone', tx: [[4, 2, 'Viu a mesma gravação cem vezes para achar um vulto.']] },
  { r: [[4, 0, 'pol']], n: 'O POLICIAL', p: 'Polícia', tx: [[4, 0, 'Braço direito do detetive. Corre atrás e carrega o rádio.']] },
  { r: [[6, 2, 'bal']], n: 'BALCONISTA', p: 'Bar da arena', tx: [[6, 2, 'Serve bebida, vende informação e finge que não ouviu.']] },
  { r: [[6, 3, 'org']], n: 'O ORGANIZADOR', p: 'Arena', tx: [[6, 3, 'Quem quer resposta dele, primeiro sobe no ringue.']] },
  { r: [[6, 3, 'nar']], n: 'O NARRADOR', p: 'Arena', tx: [[6, 3, 'Grita por todo mundo. De graça.']] },
  { r: [[6, 4, 'mar']], n: 'MARTELO', p: 'Lutador', tx: [[6, 4, 'Bate como quem prega parede.']] },
  { r: [[6, 5, 'ver']], n: 'VÉRTICE', p: 'Lutador', tx: [[6, 5, 'Mede cada golpe antes de dar.']] },
  { r: [[6, 6, 'man']], n: 'MANDINGA', p: 'Lutador', tx: [[6, 6, 'Dança primeiro. Quando você percebe, já caiu.']] },
  { r: [[6, 7, 'tit']], n: 'TITÃ', p: 'Lutador', tx: [[6, 7, 'Ocupa metade da arena parado.']] },
  { r: [[6, 8, 'imp']], n: 'IMPERADOR', p: 'Campeão da arena', tx: [[6, 8, 'Nunca tinha perdido a coroa.'], [11, 4, 'Alguém pagou para o 17 não sair da arena. Ele perdeu, e deixou sair.']] },
  { r: [[11, 0, 'sam']], n: 'SAMURAI', p: '#05-6 · Equipe 6 da CCA', tx: [[11, 0, '29 anos. O nome, foi ele quem escolheu.'], [11, 3, 'Recebeu uma porta fechada. Deixou duas metades.'], [11, 6, 'Trata cada trabalho como quem limpa a lâmina: sem pressa.']], f: 'Será fácil...', fe: [11, 0] },
  { r: [[7, 0, 'lid']], n: 'O LÍDER', p: 'Organização', tx: [[7, 0, 'Não levanta a voz. Não precisa.'], [12, 5, 'Levantou a voz uma vez. Entregou quem trabalhava para ele.']], f: 'Discutir não vai resolver nada.' },
  { r: [[7, 2, 'beb']], n: 'O BÊBADO', p: 'Bar', tx: [[7, 2, 'Pediu gelo. Recebeu água. Declarou guerra.'], [7, 4, 'Luta melhor torto do que muita gente reta.']], f: 'Que outros clientes? Eu sou TODOS os clientes!' },
  { r: [[7, 2, 'bmn']], n: 'O BARMAN', p: 'Bar', tx: [[7, 2, 'Só queria fechar no horário.']], f: 'Senhor... isso é gelo.' },
  { r: [[8, 0, 'brb']], n: 'O BARBEIRO', p: 'Barbearia', tx: [[8, 0, 'Responsável pelo moicano mais comentado da cidade.']] },
  { r: [[8, 1, 'h1'], [10, 6, 'h1x']], n: 'O PRIMEIRO DOS OITO', p: 'Motoqueiros', tx: [[8, 1, 'Fala pelo grupo. Deu o primeiro soco no beco e acertou o ar.'], [10, 6, 'Foi contratado. Só não contaram o tamanho do serviço.']] },
  { r: [[8, 1, 'h6'], [10, 6, 'h6x']], n: 'O DO CELULAR', p: 'Motoqueiros', tx: [[8, 1, 'Filma tudo. Até o que não devia.'], [10, 7, 'A gravação dele vale mais que três semanas de investigação.']] },
  { r: [[8, 1, 'h4'], [10, 6, 'h4x']], n: 'O QUE FOI POR TRÁS', p: 'Motoqueiros', tx: [[8, 1, 'Tentou pegar o 17 pelas costas. Uma vez.']] },
  { r: [[8, 1, 'h7'], [10, 6, 'h7x']], n: 'O DA CONVERSA', p: 'Motoqueiros', tx: [[8, 1, 'Levantou a mão para pedir calma. Não deu tempo.']] },
  { r: [[9, 4, 'il6']], n: 'O ARQUIVISTA', p: 'Ilha', tx: [[9, 4, 'Nove anos guardando papéis que ninguém devia ler.'], [9, 6, 'Ajudou quem precisava sair.']], f: 'Eu sei. Faz nove anos que eu sei.', fe: [9, 5] },
  { r: [[9, 6, 'il3']], n: 'O CHEFE DA GUARDA', p: 'Ilha', tx: [[9, 6, 'Ficou entre a pasta e o barco. Não por muito tempo.']] },
];
const jaViu = ([n, c]) => { const i = EPISODIOS.findIndex(e => e.n === n); if (i < 0) return false; if (S.fita[n + '.' + c]) return true; return epMax(i) > c || (epVisto(i) && epMax(i) >= c); };
const conhece = g => jaViu(g.a || [g.r[0][0], g.r[0][1]]), rosto0 = g => (g.r.filter(q => jaViu(q)).pop() || g.r[0])[2], novos0 = () => { const v = S.gente || (S.gente = {}); return GENTE.filter(g => conhece(g) && !v[g.n]).length; };
const GAL = { i: -1, p: 0 };
function pintaGente(x0, w0, m, fecha) {
  const w = Math.min(VW - 20, 720), x = (VW - w) / 2, y = 10, h = VH - 20; caixa(x, y, w, h, '#241f2c'); const v = S.gente || (S.gente = {}), N = GENTE.filter(conhece).length; txt('PERSONAGENS', x + 16, y + 22, { t: 26 }); txt(`${N} de ${GENTE.length} encontrados`, x + w - 14, y + 23, { t: 17, a: 'right', c: '#e8c890' }); if (GAL.i < 0 || !GENTE[GAL.i]) GAL.i = Math.max(0, GENTE.findIndex(conhece));
  const lw = Math.min(236, w * .35), gx = x + lw + 14, gw = w - lw - 26, C2 = 6, c = Math.min(62, (gw + 6) / C2 - 6), L2 = 3, por = C2 * L2, P = Math.ceil(GENTE.length / por), rh = 82; GAL.p = Math.min(GAL.p, P - 1);
  GENTE.slice(GAL.p * por, GAL.p * por + por).forEach((g, k) => { const i = GAL.p * por + k, X = gx + (k % C2) * ((gw + 6) / C2), Y = y + 42 + (k / C2 | 0) * rh, on = conhece(g), s = i === GAL.i; cx.fillStyle = s ? '#c02c44' : '#14111c'; cx.fillRect(X - 3, Y - 3, c + 6, c + 20); if (on) { pinta0(g, X, Y, c, 0); txt0(g.n, X + c / 2, Y + c + 8, { t: 13, a: 'center', w: c + 2, c: s ? '#fff' : '#c8c0d0' }); if (!v[g.n]) { cx.fillStyle = '#e8b040'; cx.fillRect(X + c - 24, Y, 24, 11); txt0('NOVO', X + c - 12, Y + 6, { t: 11, a: 'center', c: '#241c10', o: null }); } } else sombra0(X, Y, c); area(X - 3, Y - 3, c + 6, c + 20, () => { GAL.i = i; som('menu'); if (on && !v[g.n]) v[g.n] = 1; }, 'ge' + i); });
  const g = GENTE[GAL.i], on = conhece(g), X = x + 14, W = lw - 10, T = Math.min(136, W - 40), XR = X + (W - T) / 2; cx.fillStyle = '#17141f'; cx.fillRect(X - 4, y + 40, W + 8, h - 50); if (on) { v[g.n] = 1; pinta0(g, XR, y + 48, T, 1); } else sombra0(XR, y + 48, T);
  let Y = y + 48 + T + 17; txt(on ? g.n : '???', X + W / 2, Y, { t: 23, a: 'center', w: W - 4 }); Y += 18; txt(on ? g.p : 'Ainda não apareceu na sua história', X + W / 2, Y, { t: 15, a: 'center', c: '#f05068', w: W - 4 }); Y += 18; if (on) { const l = g.tx.filter(q => jaViu(q)).slice(-3); for (const q of l) { for (const s of linhas(q[2], W - 8, 15)) { if (Y > y + h - 14) break; txt(s, X + 2, Y, { t: 15, c: '#e4dce8' }); Y += 15; } Y += 3; } if (g.f && (!g.fe || jaViu(g.fe))) { const F = linhas('"' + g.f + '"', W - 8, 15); if (Y + F.length * 15 < y + h - 12) for (const s of F) { txt(s, X + 2, Y, { t: 15, c: '#e8c890' }); Y += 15; } } }
  const by = y + h - 42; if (P > 1) { bot(gx, by, 44, 34, '<', () => { GAL.p = (GAL.p + P - 1) % P; }, { t: 24, id: 'gant' }); txt(`${GAL.p + 1} de ${P}`, gx + 78, by + 18, { t: 17, a: 'center' }); bot(gx + 112, by, 44, 34, '>', () => { GAL.p = (GAL.p + 1) % P; }, { t: 24, id: 'gprox' }); } bot(x + w - 148, by, 136, 34, 'VOLTAR', fecha, { c: '#9c2c40', t: 21, id: 'gvolta' });
}
const APR0 = {}; function pinta0(g, x, y, t, grande) {
  const e = rosto0(g), a = VOZ.atual; if (e === 'apr') { cx.fillStyle = '#0c0a12'; cx.fillRect(x - 2, y - 2, t + 4, t + 4); const q = cx.createLinearGradient(0, y, 0, y + t); q.addColorStop(0, '#46506a'); q.addColorStop(1, '#262c40'); cx.fillStyle = q; cx.fillRect(x, y, t, t); cx.save(); cx.beginPath(); cx.rect(x, y, t, t); cx.clip(); { const p = APR0.p || (APR0.p = gente(1, { vira: .5, v: .5, lx: 0, ly: 0 })), K = t / 82; animaGente(p, Math.min(.05, Math.max(0, tempo - (APR0.u || 0)))); APR0.u = tempo; p.boca = 'fecha'; cx.translate(x + t / 2, y + t * .5 + (NH - 50) * K); cx.scale(K, K); cx.imageSmoothingEnabled = K * ESC < 1.4; corpoGente(p); } cx.restore(); cx.imageSmoothingEnabled = false; return; }
  VOZ.atual = null; retrato(e === 'tec' ? 'central' : e, grande && e === 'd17' && tempo % 5 > 4.6 ? 'gl' : 'id0', x, y, t); VOZ.atual = a;
}
function sombra0(x, y, t) { cx.fillStyle = '#1b1823'; cx.fillRect(x, y, t, t); cx.fillStyle = '#0c0a12'; cx.beginPath(); cx.arc(x + t / 2, y + t * .42, t * .2, 0, 7); cx.fill(); cx.beginPath(); cx.ellipse(x + t / 2, y + t, t * .38, t * .34, 0, Math.PI, 0); cx.fill(); txt0('?', x + t / 2, y + t * .5, { t: t * .42, a: 'center', c: '#4c4658' }); }
