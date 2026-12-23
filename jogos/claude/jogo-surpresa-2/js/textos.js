// Todos os textos e a economia.
const GENTE = { iv: ['Ivone', 'ivone'], am: ['Amália', 'amalia'], br: ['Breu', 'gato'], el: ['???', 'ela'] };
const UPS = {
  casco: { n: 'Casco', d: ['Aguenta 120 m a mais e dá um coração.', 'O vidro é temperado com a luz de um caco da lente.'], p: [90, 550, 1450, 3340], ic: 'cristal' },
  ar: { n: 'Tanque de ar', d: ['Mais tempo embaixo da água.'], p: [60, 320, 940, 2030], ic: 'perola' },
  arpao: { n: 'Arpão', d: ['Mais força em cada disparo.'], p: [80, 380, 1090, 2460], ic: 'coral' },
  porao: { n: 'Porão', d: ['Cabem mais 5 tesouros por viagem.'], p: [50, 290, 800, 1740], ic: 'concha' },
  motor: { n: 'Motor', d: ['Navega mais rápido e o impulso volta antes.'], p: [80, 440, 1230], ic: 'relogio' },
  sonar: { n: 'Sonar', d: ['O som vai mais longe e o eco demora mais a sumir.'], p: [70, 380, 1090], ic: 'opala' },
  luz: { n: 'Lanterna', d: ['Um facho mais comprido. O escuro agradece.'], p: [60, 350, 1020], ic: 'ambar' },
  bomba: { n: 'Bombas', d: ['Duas bombas a mais por mergulho. Abrem pedra rachada.'], p: [140, 610, 1380], ic: 'negra' },
};
const AR = [80, 115, 155, 200, 250], FORCA = [1, 1.7, 2.5, 3.5, 5];
const nv = k => S.up[k] || 0;
const PEDIDOS = [
  ['concha', 4, 40, 'Preciso de conchas pra enfeitar a janela. É técnico, juro.'], ['perola', 2, 70, 'Pérola serve de rolamento. Fica chique e não range.'], ['coral', 5, 150, 'Coral solto, daquele que já caiu. Vira tinta vermelha.'],
  ['ambar', 3, 240, 'Âmbar! Tem mosquito mais velho que a minha avó aí dentro.'], ['moeda', 5, 380, 'Moedas antigas. Vou apostar no cara ou coroa com o gato.'], ['relogio', 2, 420, 'Conserto relógio desde pequena. Me traz os afogados.'],
  ['cristal', 5, 800, 'Cristal azul vibra na frequência do rádio. Quero ouvir mais longe.'], ['opala', 3, 1000, 'Dizem que a opala viva muda de cor quando alguém mente.'], ['osso', 4, 1400, 'Osso estelar. Não pergunta. Eu também não perguntaria.'], ['negra', 2, 1900, 'Uma estrela negra pra cada lado da porta. Pra dar sorte.'],
];
const FALAS = {
  intro: [['iv', 'Alô, farol? Aqui é a Ivone, da oficina do porto. Você é quem herdou a torre da Dona Amália?'], ['iv', 'Então já viu: a lâmpada está lá, mas a lente sumiu. Sem lente, não tem luz. Faz sessenta anos.'], ['iv', 'Ela se partiu em cinco e foi parar no fundo. Ninguém desce porque os bichos ficaram... estranhos.'], ['br', 'Miau.'], ['iv', 'Esse é o Breu. Vem junto com o farol. E o submarino amarelo na garagem também. Pode usar.'], ['iv', 'Desce, junta o que brilhar, volta, e eu melhoro o casco. Falo com você pelo rádio.']],
  z1: [['iv', 'Você está na floresta. Cuidado: a barracuda escuta o sonar. Se ela vier, apaga a pressa e atira.']],
  z2: [['iv', 'Esses navios... todos bateram na mesma noite. A noite em que a luz apagou.'], ['br', 'Mrrr.']],
  z3: [['iv', 'O rádio está falhando. Daqui pra baixo a luz do sol nunca chegou. Nem uma vez.'], ['iv', 'Se vir uma luzinha dourada parada... desconfia.']],
  z4: [['iv', '...ouve? ...tem alguma coisa respirando no canal...'], ['el', '...'], ['br', 'O gato não mia. Ele olha para baixo, pela janela, como quem conhece.']],
  est: [['iv', 'Achou uma estação velha! Ela te dá ar, conserta o casco e manda a carga pra cima.'], ['iv', 'Da próxima vez você já pode sair direto dela.']],
  f0: [['iv', 'Um caco da lente! Olha como ele brilha, mesmo de noite.'], ['iv', 'Traz pra cá: com a luz dele eu tempero o vidro. Um casco novo aguenta mais 120 metros.']],
  f1: [['iv', 'Dois! O caranguejo usava uma capela de casco? Queria ter visto.'], ['br', 'Miau!']],
  f2: [['iv', 'Três. Sabe o que é engraçado? Os cacos não caíram. Cada um estava guardado, como se alguém tivesse posto ali.']],
  f3: [['iv', 'Quatro. Falta um. O último está no Breu... não o gato. O lugar.'], ['iv', 'Foi ela quem deu o nome do lugar ao gato. Ou o contrário. Nunca entendi.']],
  g0: [['iv', 'Isso aí é um baiacu? Quando incha, sai da frente! Quando murchar, é a sua chance.']], g1: [['iv', 'O casco dele não fura. Mas ninguém pula com uma igreja nas costas sem cansar.']], g2: [['iv', 'Repara na sombra antes do tentáculo. E só vale atirar no olho aberto!']], g3: [['iv', 'Ele é cego. Vai atrás do último som. Usa o sonar... e sai de perto da parede.']],
  g4: [['el', '...luz?...'], ['el', '...não... apaga... não... NÃO APAGA...'], ['iv', 'Seu arpão nem arranha! Espera... ela recuou da sombra, não de você. Aponta a lanterna pra ela!']],
  calma: [['el', '...quente...'], ['el', 'A moça vinha. Trazia luz. Contava histórias. Depois a moça parou de vir.'], ['el', 'Eu subi para procurar. O barulho dos barcos doía. Eu não queria. Eu não queria.'], ['el', 'Guardei o último pedaço. Para ela achar o caminho. ...Você veio pelo caminho dela?']],
  morte: [['iv', 'Te peguei com o cabo! Metade da carga ficou lá embaixo, mas você não. É a conta que importa.']],
};
const CARTAS = [
  ['Dia 1', 'Cheguei ao farol hoje. É frio, é torto e é meu. Quem achar esta garrafa: a porta não tranca e sempre tem café. — Amália'], ['Dia 40', 'Um gatinho preto subiu a escada de 112 degraus e dormiu em cima do livro de registros. Não registrou nada. Chamei de Breu.'],
  ['Dia 203', 'De madrugada, quando a luz gira, alguma coisa lá embaixo gira junto. Pensei que fosse reflexo. Reflexo não pisca de volta.'], ['Dia 210', 'Consertei o submarino amarelo. Ivone me ajudou. Tem oito anos e aperta parafuso melhor que o pai.'], ['Dia 251', 'Desci até a floresta. A coisa ficou no limite da lanterna, com vergonha. Deixei um biscoito. Ideia tola: biscoito embaixo d\'água.'],
  ['Dia 377', 'Ela tem muitos olhos e nenhum nome. Perguntei se podia chamá-la de Breu também. O gato não se opôs.'], ['Dia 502', 'Descobri do que ela tem medo. Uma criatura do fundo do mar, do tamanho de um navio... tem medo do escuro.'], ['Dia 640', 'Toda noite viro a lente um grau para baixo. Os barcos reclamam que a luz ficou fraca. Só um grau. Ela dorme.'],
  ['Dia 1.900', 'O médico disse que não devo mais mergulhar. Não contei a ela. Não sei como se conta uma coisa dessas a alguém tão grande.'], ['Dia 1.904', 'Vou partir a lente em cinco. Um pedaço em cada andar do mar, como lampiões numa escada. Para que ela tenha luz até embaixo.'],
  ['Dia 1.905', 'Os bichos fortes prometeram guardar os pedaços. O baiacu exigiu uma coroa. Eu perdoo os barcos; espero que os barcos me perdoem.'], ['Dia 1.906', 'A quem vier depois: a luz não é para mandar embora o escuro. É para fazer companhia a quem mora nele. Suba, tome café. Depois desça de novo.'],
];
const FINAIS = {
  luz: ['Os cinco cacos voltaram a ser uma lente só.', 'Na primeira noite, a luz alcançou o horizonte. Barco nenhum bateu.', 'Lá embaixo, ela viu o clarão passar sobre a água. A cada volta, um segundo de dia.', 'Não era companhia. Mas era alguma coisa. Ela aprendeu a contar os segundos.', 'Às vezes, quando a luz gira, alguma coisa lá no fundo pisca de volta.'],
  junto: ['Você colou quatro cacos. O quinto ficou com ela.', 'A luz do farol é um pouco torta. Os barcos se acostumaram: é o farol que olha para baixo.', 'Toda quinta-feira, um submarino amarelo desce com uma lanterna, um gato e uma história.', 'Biscoitos embaixo d\'água continuam sendo uma ideia tola. Vocês levam mesmo assim.', 'E o escuro, que era só escuro, agora tem nome, casa e visita.'],
};
