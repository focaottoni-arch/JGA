// Lutadores, golpes e história.
const LUT = {
  rin: { n: 'RIN', sub: 'a que sempre levanta', cor: '#ff8a28', cor2: '#ffe070', vida: 100, vel: 3.7, forca: 1, arena: 'telhado', mus: 'luta1', e1: 'Punho Cometa', e2: 'Foguete', e3: 'Estrela Cadente', fin: 'Chuva de Cometa', secreta: '→ → ↓', sq: [6, 6, 2], b: 's' },
  dandara: { n: 'DANDARA', sub: 'o vento da roda', cor: '#30d080', cor2: '#d8ffb0', vida: 100, vel: 4.2, forca: 1.06, arena: 'roda', mus: 'luta2', e1: 'Lâmina de Vento', e2: 'Helicóptero', e3: 'Armada', fin: 'Ventania', secreta: '← → →', sq: [4, 6, 6], b: 'k' },
  touro: { n: 'TOURO', sub: 'o campeão mascarado', cor: '#e84838', cor2: '#ffd060', vida: 112, vel: 2.8, forca: 1.08, arena: 'arena', mus: 'luta3', e1: 'Terremoto', e2: 'Chifrada', e3: 'Estouro da Boiada', fin: 'Até a Lua', secreta: '↓ ↓ →', sq: [2, 2, 6], b: 's' },
  cha: { n: 'MESTRE CHÁ', sub: 'servido quente', cor: '#40c8b8', cor2: '#e0fff0', vida: 90, vel: 3.2, forca: 1.02, arena: 'jardim', mus: 'luta4', e1: 'Dragão de Vapor', e2: 'Garça', e3: 'Dança da Folha', fin: 'Hora do Chá', secreta: '→ ↓ ←', sq: [6, 2, 4], b: 's' },
  faisca: { n: 'FAÍSCA', sub: 'conserta tudo no soco', cor: '#40e0ff', cor2: '#ffffff', vida: 100, vel: 3.9, forca: 1.06, arena: 'usina', mus: 'luta5', e1: 'Curto-Circuito', e2: 'Para-Raios', e3: 'Alta Tensão', fin: 'Conta de Luz', secreta: '← ← →', sq: [4, 4, 6], b: 's' },
  ninguem: { n: 'NINGUÉM', sub: '...', cor: '#a8a0c8', cor2: '#f0ecff', vida: 106, vel: 3.8, forca: 1.0, arena: 'vazio', mus: 'chefe', e1: 'Eco', e2: 'Queda ao Contrário', e3: 'Passo Vazio', fin: 'Esquecimento', secreta: '↓ ← →', sq: [2, 4, 6], b: 's' },
};
const ORDEM = ['rin', 'dandara', 'touro', 'cha', 'faisca', 'ninguem'];
// t: duração de cada quadro · at: quadros que acertam · j: junta que bate · d: dano · hs: tempo de dor · em: empurrão
const GOL = {
  soco: { an: 'soco', t: [3, 5, 7], at: [1], j: ['mE'], d: 4, hs: 17, em: 3.4, corre: 1.2, som: .9 },
  socof: { an: 'socof', t: [6, 3, 6, 11], at: [2], j: ['mD'], d: 8, hs: 22, em: 7, corre: 3, som: .7 },
  gancho: { an: 'gancho', t: [6, 3, 9, 13], at: [1, 2], j: ['mD', 'cD'], d: 11, hs: 30, em: 3, sobe: -12.5, som: .5, forte: 1 },
  socoar: { an: 'socoar', t: [5, 30], at: [1], j: ['mD'], d: 7, hs: 21, em: 5, ar: 1, som: .8 },
  chute: { an: 'chute', t: [6, 7, 4, 8], at: [1], j: ['pD'], d: 7, hs: 20, em: 6, corre: .6, som: .75 },
  chutef: { an: 'chutef', t: [7, 5, 4, 5, 10], at: [2, 3], j: ['pE'], d: 10, hs: 26, em: 11, corre: 2.2, som: .55, forte: 1 },
  rasteira: { an: 'rasteira', t: [6, 7, 5, 9], at: [1], j: ['pE'], d: 7, hs: 20, em: 3, derruba: 1, baixo: 1, som: .7 },
  chutear: { an: 'chutear', t: [4, 30], at: [1], j: ['pE'], d: 8, hs: 23, em: 6, ar: 1, som: .7 },
};
// a ordem da história: a adversária de cada luta e as falas (quem, texto, expressão)
const HIST = [
  { r: 'dandara', antes: [['rin', 'Onde eu estou? Que lugar é esse?', 'normal'], ['dandara', 'Na torre. Todo mundo que cai aparece aqui.', 'normal'], ['dandara', 'E só sai quem ainda consegue levantar.', 'brava'], ['rin', 'Então eu saio hoje.', 'feliz']], depois: [['dandara', 'Você cai bonito. Mas levanta melhor ainda!', 'feliz']] },
  { r: 'touro', antes: [['touro', 'Trinta lutas! Nenhuma derrota!', 'grito'], ['rin', 'E você nunca teve medo de perder?', 'normal'], ['touro', '...Todo santo dia. Por isso a máscara.', 'triste']], depois: [['touro', 'Perdi. E continuo inteiro! Que alívio!', 'feliz']] },
  { r: 'cha', antes: [['cha', 'Sente-se. O chá está quase pronto.', 'feliz'], ['rin', 'Eu vim lutar.', 'brava'], ['cha', 'Eu sei. É que depois ele esfria.', 'normal']], depois: [['cha', 'Lá em cima tem alguém com o seu rosto.', 'triste'], ['rin', 'O meu rosto?', 'normal'], ['cha', 'Ela parou de levantar faz tempo.', 'triste']] },
  { r: 'faisca', antes: [['faisca', 'O elevador quebrou. Conserto por uma luta!', 'feliz'], ['rin', 'E se eu ganhar?', 'normal'], ['faisca', 'Aí eu conserto de graça. E chorando.', 'triste']], depois: [['faisca', 'Último andar. Ninguém volta de lá.', 'triste'], ['rin', 'Ninguém é um nome?', 'normal'], ['faisca', '...Agora que você falou...', 'dor']] },
  { r: 'ninguem', antes: [['ninguem', 'Demorou.', 'normal'], ['rin', 'Você... sou eu?', 'triste'], ['ninguem', 'Eu tive muitos nomes. Em todos eu levantei.', 'normal'], ['ninguem', 'Até o dia em que eu cansei.', 'triste'], ['rin', 'Então hoje eu levanto por nós duas.', 'brava']], depois: [] },
];
const FINAL = [['ninguem', 'Acaba logo com isso. Eu perdi.', 'triste'], ['rin', 'Não. Você só está no chão.', 'normal'], ['rin', 'Eu conheço bem o chão. Me dá a mão.', 'feliz'], ['ninguem', 'E se eu cair de novo?', 'triste'], ['rin', 'Aí a gente levanta de novo. Agora somos duas.', 'feliz'], ['ninguem', 'Eu lembrei de uma coisa... Um telhado. Um macarrão quente. Uma bola vermelha.', 'normal'], ['rin', 'Eu também sonho com isso.', 'normal'], ['ninguem', 'Não era sonho.', 'feliz']];
const DICAS = ['Segure DEFESA para bloquear. Contra rasteira, defenda abaixado.', 'SOCO e CHUTE juntos, bem perto: agarrão. Não dá para defender!', 'Fez a sequência certinha? O golpe sai mais forte.', 'Abaixado + SOCO é o gancho. Joga o rival para cima!', 'Rival no ar? Acerte de novo antes de ele cair.', 'Barra cheia: DEFESA + ESPECIAL solta o raio-X.', 'Nas Configurações tem um cheat: cada golpe com um toque.'];
