// A lotação da Unidade 7. São pessoas de fundo: têm rotina e uma fala curta do dia a dia, sem pista e sem história.
// O desenho vem de atelie/multidao16.py. Campos como em pessoas-na-prisao.js; olha é o lado para onde a pessoa vira quando a quadra tem jogo.
// Em caminho, o terceiro número é o lado em que a pessoa para.
const LOTACAO16 = {
  docas: [
    ['teixeira', 744, 188, 0, 'vigiando', { volta: 'parado', fala: 'Olha o degrau. A madeira molhada já derrubou dois hoje.' }],
  ],
  controle: [
    ['hilario', 870, 482, 0, 'sentado', { volta: 'conversa-sentado', fala: 'Cheguei agora. Ainda não me deram cama.' }],
    ['marta', 642, 371, 0, 'digitando', { fala: 'Se a tela congelar mais uma vez, eu volto pro papel.' }],
    ['soares', 938, 412, 0, 'vigiando', { volta: 'parado', fala: 'Passa um de cada vez no detector. Sem pressa.' }],
  ],
  celas: [
    ['leandro', 462, 366, 0, 'grade', { fase: 4, fala: 'Tem um colchão no chão e outro em cima dele.' }],
    ['cassio', 206, 366, 0, 'grade', { fala: 'Três camas, cinco pessoas. Faz a conta.' }],
    ['moacir', 330, 366, 0, 'grade', { fase: 2, fala: 'Aqui a gente dorme em turno.' }],
    ['anselmo', 218, 458, 2, 'cartas', { volta: 'sentado', fala: 'Falta uma torre. A gente usa um botão no lugar.' }],
    ['fausto', 254, 458, 3, 'conversa-sentado', { volta: 'cartas', fase: 3, fala: 'O botão já ganhou mais partida do que eu.' }],
  ],
  celasb: [
    ['josias', 1346, 366, 0, 'grade', { fase: 4, fala: 'Hoje estendi a roupa. Amanhã ela seca. Talvez.' }],
    ['jurandir', 1094, 366, 0, 'grade', { fala: 'A goteira cai certinho em cima do meu travesseiro.' }],
    ['heitor', 1222, 358, 0, 'encostado', { fase: 2, fala: 'Troquei de cama quatro vezes. Todas rangem.' }],
    ['nestor', 1070, 450, 0, 'rodo', { caminho: [[1070, 450, 0], [1170, 446, 0]], fala: 'Eu passo o rodo e o teto molha de novo.' }],
    ['gaspar', 1368, 479, 0, 'lendo', { volta: 'sentado', fala: 'Esse livro está sem as dez últimas páginas.' }],
  ],
  celasc: [
    ['ramiro', 462, 1402, 0, 'grade', { fase: 5, fala: 'Aqui o inverno começa mais cedo.' }],
    ['dirceu', 206, 1402, 0, 'grade', { fala: 'Dá pra ouvir o mar batendo daqui. A noite inteira.' }],
    ['laercio', 336, 1394, 0, 'encostado', { fase: 3, fala: 'Hoje entraram mais seis no bloco.' }],
    ['tiao', 288, 1505, 2, 'cartas', { volta: 'sentado', fala: 'Não olha a minha mão. Nem fala o que você viu.' }],
    ['waldir', 392, 1505, 3, 'cartas', { volta: 'conversa-sentado', fase: 3, fala: 'Ele blefa desde ontem.' }],
  ],
  celasd: [
    ['delfim', 1346, 1402, 0, 'grade', { fase: 4, fala: 'Quem dorme perto da porta acorda com a ronda.' }],
    ['rogerio', 1256, 1510, 0, 'sentado', { volta: 'conversa-sentado', fase: 2, fala: 'Lá dentro não cabe mais. Eu fico no banco.' }],
    ['severo', 1094, 1402, 0, 'grade', { fala: 'Tá frio desse lado.' }],
    ['brito', 1222, 1394, 0, 'encostado', { fase: 2, fala: 'O banho é de três minutos. Eu contei dois.' }],
    ['evaristo', 1182, 1510, 0, 'lendo', { volta: 'sentado', fala: 'Sem os óculos eu leio só as letras grandes.' }],
    ['queiroz', 1100, 1462, 0, 'vigiando', { caminho: [[1100, 1462, 0], [1318, 1456, 0]], fala: 'Bloco cheio. Circula pelo meio, por favor.' }],
  ],
  galeria: [
    ['romeu', 640, 1282, 0, 'lendo', { volta: 'sentado', fala: 'Leio aqui porque na cela não tem luz.' }],
    ['ciro', 948, 1282, 0, 'sentado', { volta: 'conversa-sentado', fase: 3, fala: 'Tô só vendo o povo passar.' }],
    ['gilson', 640, 1236, 2, 'parado', { caminho: [[640, 1236, 0], [960, 1236, 0]], fala: 'Desse lado o vento não pega.' }],
    ['ulisses', 914, 584, 0, 'lendo', { volta: 'sentado', fala: 'Jornal da semana passada. Ainda serve.' }],
    ['batista', 560, 730, 0, 'vigiando', { caminho: [[560, 730, 2], [560, 930, 0], [560, 1120, 2]], fala: 'Contei o corredor duas vezes. Deu número diferente.' }],
    ['dalva', 1048, 1120, 0, 'vigiando', { caminho: [[1048, 1120, 3], [1048, 900, 0], [1048, 720, 3]], fala: 'Quando chove, o pátio inteiro se aperta aqui dentro.' }],
    ['jonas', 600, 592, 1, 'fone', { fala: 'Só mais um minuto. A linha caiu duas vezes.' }],
    ['clovis', 644, 598, 3, 'parado', { fala: 'Estou na fila do telefone. Desde o café.' }],
    ['nivaldo', 518, 828, 0, 'sentado', { volta: 'conversa-sentado', olha: 2, fala: 'Banco vazio aqui é artigo de luxo.' }],
    ['geraldo', 1090, 766, 0, 'sentado', { volta: 'conversa-sentado', olha: 3, fase: 4, fala: 'Meu joelho avisa a chuva antes do rádio.' }],
  ],
  patio: [
    ['aldo', 634, 842, 2, 'parado', { volta: 'conversando', fala: 'Fico em pé mesmo. Do banco não dá pra ver o aro.' }],
    ['benicio', 632, 872, 2, 'parado', { fase: 4, fala: 'Sai da linha. Já levei uma bolada hoje.' }],
    ['cosme', 976, 838, 3, 'conversando', { volta: 'parado', fase: 2, fala: 'Quem perde lava a roupa do outro.' }],
    ['damiao', 978, 870, 3, 'parado', { fase: 5, fala: 'No meu tempo a tabela tinha rede.' }],
    ['emerson', 736, 918, 1, 'parado', { olha: 1, fase: 1, fala: 'Quero ver quem encara ele.' }],
    ['fabiano', 872, 920, 1, 'parado', { olha: 1, fase: 3, fala: 'Falta marcação. Ninguém marca aqui.' }],
    ['jacinto', 902, 916, 1, 'conversando', { olha: 1, volta: 'parado', fase: 6, fala: 'Eu marco. Sentado, mas marco.' }],
    ['edson', 690, 956, 2, 'parado', { volta: 'conversando', fala: 'O pátio encolheu ou fui eu que cresci?' }],
    ['milton', 732, 954, 3, 'conversando', { volta: 'parado', fase: 3, fala: 'Três blocos na mesma hora de sol. Dá nisso.' }],
    ['wagner', 712, 940, 0, 'parado', { volta: 'conversando', fase: 6, fala: 'Fica do lado de cá. A bola sobra sempre pra lá.' }],
    ['otavio', 594, 792, 0, 'sentado', { volta: 'conversa-sentado', olha: 2, fala: 'O aro tá torto pra esquerda. Todo mundo sabe.' }],
    ['bras', 622, 792, 0, 'conversa-sentado', { volta: 'sentado', olha: 2, fase: 4, fala: 'Aquele ali não solta a bola nem pra comer.' }],
    ['zeca', 986, 792, 0, 'sentado', { volta: 'conversa-sentado', olha: 3, fase: 2, fala: 'Eu jogo. Só não me deixam.' }],
    ['ademar', 1014, 792, 0, 'conversa-sentado', { volta: 'sentado', olha: 3, fase: 6, fala: 'Ele joga nada. Fica reclamando do vento.' }],
    ['lauro', 860, 1131, 2, 'cartas', { volta: 'sentado', fala: 'Xeque. Ou quase.' }],
    ['inacio', 896, 1131, 3, 'sentado', { volta: 'cartas', fase: 3, fala: 'Quase não vale.' }],
    ['cirilo', 640, 1000, 2, 'parado', { caminho: [[640, 1000, 2], [744, 1000, 2]], fala: 'Trinta voltas por dia. É o que dá pra andar.' }],
    ['abel', 980, 1000, 3, 'parado', { caminho: [[980, 1000, 3], [880, 986, 3]], fase: 3, fala: 'O sol passa por aqui dez minutos. Eu espero.' }],
  ],
  cozinha: [
    ['zulmiro', 296, 882, 1, 'mexendo', { fala: 'Panela pra cem, prato pra duzentos.' }],
    ['osmar', 262, 912, 0, 'cortando', { fala: 'Cebola. De novo cebola.' }],
    ['celio', 336, 968, 1, 'parado', { caminho: [[336, 968, 0], [340, 900, 1]], fala: 'Cuidado, chão molhado.' }],
  ],
  refeitorio: [
    ['otoniel', 344, 708, 0, 'comendo', { volta: 'sentado', fase: 3, fala: 'Pega um prato antes que acabe.' }],
    ['saulo', 342, 754, 1, 'comendo', { volta: 'conversa-sentado', fala: 'Senta. Quer dizer, se achar onde.' }],
    ['davi', 384, 754, 1, 'comendo', { fase: 2, fala: 'Feijão ralo é sopa. Eu chamo de sopa.' }],
    ['valdo', 196, 630, 1, 'parado', { volta: 'conversando', fala: 'A fila anda. Devagar, mas anda.' }],
    ['simao', 238, 632, 1, 'parado', { fase: 3, fala: 'Se acabar o arroz, eu volto pro fim da fila.' }],
    ['adelino', 200, 652, 0, 'comendo', { volta: 'sentado', fala: 'Come rápido que tem gente esperando o banco.' }],
    ['tarcisio', 242, 696, 1, 'comendo', { fase: 2, fala: 'Esse pão serve de martelo.' }],
    ['mauro', 206, 716, 0, 'comendo', { volta: 'conversa-sentado', fase: 1, fala: 'Troco a fruta pelo seu caldo.' }],
    ['ruben', 268, 716, 0, 'comendo', { volta: 'sentado', fase: 5, fala: 'Tá cheio hoje. Tá cheio sempre.' }],
    ['elias', 344, 634, 0, 'conversa-sentado', { volta: 'comendo', fase: 2, fala: 'Guardei lugar pro meu colega. Faz uma hora.' }],
    ['norberto', 384, 678, 1, 'comendo', { volta: 'sentado', fase: 4, fala: 'Colher de plástico contra carne dura. Adivinha quem perde.' }],
  ],
  biblioteca: [
    ['tobias', 1262, 707, 1, 'lendo', { volta: 'sentado', fala: 'Aqui é o único lugar em que falam baixo.' }],
    ['amaro', 1174, 604, 1, 'folheando', { volta: 'parado', fala: 'Alguém misturou os volumes. Estou arrumando.' }],
  ],
  academia: [
    ['edmar', 330, 1276, 0, 'sentado', { volta: 'conversa-sentado', fala: 'Descanso conta como treino. Pergunta pro Dario.' }],
    ['breno', 398, 1172, 2, 'soco', { fala: 'Segura não. Deixa que ele aguenta.' }],
    ['caue', 246, 1166, 0, 'agacha', { volta: 'parado', fala: 'Dezoito, dezenove... perdi a conta.' }],
  ],
  enfermaria: [
    ['elisa', 1190, 898, 1, 'anotando', { caminho: [[1190, 898, 1], [1308, 900, 1]], fala: 'Dois leitos e uma lista de vinte nomes.' }],
    ['hugo', 1358, 874, 0, 'sentado', { volta: 'conversa-sentado', fala: 'Escorreguei no corredor. Foi a goteira.' }],
  ],
  laboratorio: [
    ['sonia', 1334, 1052, 0, 'anotando', { volta: 'parado', fala: 'Não encosta nos frascos, por favor.' }],
    ['walter', 1200, 1042, 1, 'anotando', { caminho: [[1200, 1042, 1], [1262, 1040, 1]], fala: 'A água da caixa passou no teste. Por pouco.' }],
  ],
  vigilancia: [
    ['pires', 1208, 1222, 1, 'digitando', { fala: 'A câmera quatro só mostra chuvisco.' }],
    ['janete', 1258, 1222, 1, 'digitando', { volta: 'sentado', fase: 3, fala: 'Muita gente pra pouca tela.' }],
    ['macedo', 1190, 1284, 0, 'sentado', { volta: 'conversa-sentado', fala: 'Dobrei o turno. Me dá cinco minutos.' }],
  ],
};
for (const [sala, lista] of Object.entries(LOTACAO16)) for (const [n, x, y, d, a, resto] of lista) {
  NOMES[n + '16'] = ({ benicio: 'BENÍCIO', damiao: 'DAMIÃO', rogerio: 'ROGÉRIO', hilario: 'HILÁRIO', cassio: 'CÁSSIO', tiao: 'TIÃO', laercio: 'LAÉRCIO', otavio: 'OTÁVIO', bras: 'BRÁS', inacio: 'INÁCIO', celio: 'CÉLIO', tarcisio: 'TARCÍSIO', simao: 'SIMÃO', caue: 'CAUÊ', sonia: 'SÔNIA' })[n] || n.toUpperCase();
  (PESSOAS_INTERIOR16[sala] ??= []).push({ id: n + '16', x, y, d, a, figurante: 1, alcance: /grade|encostado/.test(a) ? 56 : 32, ...resto });
}
