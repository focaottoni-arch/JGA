// EP __N__ — __TITULO__. Modelo: troque tudo o que está entre colchetes pelo que o autor pediu.
Object.assign(TIPO, { n__N__: { hp: 74, v: 62, d: 9, pre: .5, al: 44 } }); NOMES.n__N__ = 'CAPANGA';  // vida, velocidade, dano, tempo de aviso, alcance
const sala__N__ = (x, y, z) => { cenario('sala__N__', x, y, z); cena.obj = [{ n: 'cx12', x: 300, y: 210 }, { n: 'cxp12', x: 620, y: 390 }, { n: 'cx12', x: 760, y: 200 }]; comVida(); TJ = { leg: 344 }; };
const close__N__ = (e, o = {}) => pessoa(e, { vira: 1, v: 1, olho: 'lado', sobr: 'calma', ...o });

// ==== introdução ====
function* abertura__N__() {
  HEROI = 'l12o'; Som.musica('preparo12'); sala__N__(180, 280, 1.5); const eu = ator('l12o', 40, 300, 2), n = ator('n__N__', 330, 300, 3);
  cam(230, 290, 1.4, 1); yield abre(.8); yield passos(eu, 210, 300, 60); yield .3;                    // entra andando, a câmera acompanha
  yield fala('n__N__', '[Primeira fala.]', 'fa'); yield fala('l12o', '[Resposta curta do 17.]');         // os dois se olham: um com d 2 (direita), o outro com d 3 (esquerda)
  const q = close__N__('l12o'); cena.tela = so7('fundoarm12', q, 2.6, 3, 5, { luz: .6 }); yield .5; yield naTV(q, '[Fala em close.]', { olho: 'meio' }); cena.tela = null;
  n.an = 'wi'; som('aviso'); corta(300, 290, 2.2); yield .35; Som.musica(null); som('chefao'); treme(5, .4); cena.tela = tituloEp('__TITULO__', 'EP __N__'); yield 2.7; cena.tela = null; yield some2(.2);
}
// ==== gameplay ====
function* missao__N__() {
  HEROI = 'l12o'; Som.musica('sede12'); sala__N__(90, 300, 1.1); preto = 1; yield abre(.3); J12(60, 300, 2); L.mult = 1;  // J12 dá as pistolas douradas; o dano +75% era só do EP 12
  barril(480, 300); dica('[Uma dica curta.]', 4); MODO = 'luta';
  yield combate([[['n__N__', 330, 290], ['n__N__', 420, 350]], [['n__N__', 924, 116, [900, 190]], ['n__N__', 924, 116, [940, 200]], ['n__N__', 700, 330]]], '[NOME DO LUGAR]');
  guardaEst(); ONDA = null; yield chega(924, 150, 'ENTRAR', { x: 924, y: 110 }, 40); som('porta'); Som.musica(null); yield some2(.4);
}
// ==== encerramento ====
function* final__N__() {
  HEROI = 'l12o'; Som.musica('fim12'); sala__N__(560, 290, 1.3); const eu = ator('l12o', 460, 300, 2); preto = 1; yield abre(.8); cam(520, 290, 2, .5); yield passos(eu, 540, 300, 46); eu.d = 0; yield 1;
  const q = close__N__('l12o', { olho: 'meio' }); cena.tela = so7('fundoarm12', q, 2.8, 3.4, 5, { luz: .5 }); yield .8; yield naTV(q, '[Última fala.]', { olho: 'firme' }); yield .6; cena.tela = null; limpa(); Som.musica(null);
  yield concluido10(1, 'EP. __N__ — CONCLUÍDO.'); yield concluido10(0, 'EP. __N__ — CONCLUÍDO.'); paraMenu();  // salva o progresso e mostra o botão do menu
}
