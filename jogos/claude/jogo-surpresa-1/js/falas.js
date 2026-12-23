// Personagens e textos.
const AMIGOS = [
  { nome: 'Brigadeiro', f: ['Fiquei preso num pote! Eu, que nasci pra ser enrolado na mão.', 'Você sabia que ninguém consegue comer só um de mim? É um elogio, eu acho.'] },
  { nome: 'Coxinha', f: ['Começa pela ponta ou pela base? Tanto faz. Só não me pergunte olhando assim.', 'Aquele pinguim me deixou fria. FRIA! Coxinha não perdoa isso.'] },
  { nome: 'Pudim', f: ['Tremi de medo lá dentro. Bom... eu tremo de qualquer jeito.', 'Se alguém falar que meus furinhos são defeito, eu desabo.'] },
  { nome: 'Cafezinho', f: ['ACORDEI! TÔ ACORDADO! QUE HORAS SÃO? VAMOS CORRER!', 'Só mais um golinho e eu paro. Falei isso ontem também.'] },
  { nome: 'Beijinho', f: ['Me confundiram com bola de neve. Pelo menos estava calor.', 'O cravo na cabeça é charme. Ninguém come, todo mundo respeita.'] },
  { nome: 'Pastel', f: ['Sou de vento. É por isso que penso tão leve.', 'Leite no fogo a gente não larga nem pra piscar. Foi assim que tudo subiu.'] },
  { nome: 'Churros', f: ['Meu recheio? Doce de leite. Meu segredo? Também.', 'Lá no escuro eu segui os cogumelos. Eles brilham pra quem está perdido.'] },
  { nome: 'Paçoca', f: ['Cuidado, não me aperta! Eu esfarelo de emoção.', 'A rainha nem é má. Só nunca foi convidada pra um café.'] },
];
const FALAS = {
  intro: [['vovo', 'Pronto! Fornada quentinha pro café das cinco. Vou só buscar os óculos...'], ['rai', 'Formigas... AGORA! Levem tudo! Os doces, os salgados e o meu QUEIJÃO!'],
    ['a0', 'Socorrooo! Me puseram num pote!'], ['vovo', 'Ué. Cadê todo mundo? Sobrou só um pão de queijo atrás da forma...'], ['heroi', '...!'], ['vovo', 'Vai, meu filho. Você é pequeno, mas tem um fio de queijo que não arrebenta por nada!']],
  antes0: [['torr', 'TRRRIM! Pão de queijo? Aqui só passa pão de FORMA.'], ['torr', 'Vou te deixar no ponto. No ponto CARVÃO!']],
  depois0: [['torr', 'Pi-pi... acho que queimei um fusível.'], ['bule', 'Muito bem! E olha só: rolando assim, você aprendeu a ROLAR! Use {dash}, no chão ou no ar.']],
  antes1: [['ping', 'Eu morava EM CIMA da geladeira. Aí alguém disse que saí de moda.'], ['ping', 'Agora eu moro dentro. E aqui ninguém entra sem casaco!']],
  depois1: [['ping', 'Tá bom, tá bom... você tem estilo. Leva isto, caiu do armário.'], ['bule', 'FERMENTO! Agora você cresce no ar: aperte {pulo} de novo depois de pular.']],
  antes2: [['pan', 'Tsss... Estou... tsss... sob MUITA pressão.'], ['pan', 'Quando eu apitar, todo mundo corre. Ouviu? TSSSSS!']],
  depois2: [['pan', 'Aaaah... que alívio. Era só isso que eu precisava.'], ['bule', 'Você ficou mais recheado: ganhou UM CORAÇÃO a mais. Agora, a rachadura no rodapé...']],
  antes3: [['rai', 'Então o farelinho chegou até aqui.'], ['rai', 'Todo dia, às cinco, eu sinto o cheiro do café. E todo dia me varrem pra fora!'], ['rai', 'Hoje a mesa é MINHA!']],
  depois3: [['rai', 'Pode levar o queijão... Eu só queria saber como era sentar à mesa.'], ['heroi', '...'], ['heroi', '!'], ['rai', 'Um convite? Pra MIM?']],
  fim: [['vovo', 'Achei os óculos! Estavam na minha cabeça o tempo todo.'], ['vovo', 'Mas olha que mesa linda! E que visita elegante, de coroa e tudo.'], ['rai', 'O café está... divino. Posso levar um farelinho pra viagem?'], ['vovo', 'Leva um pote, minha filha. Mas VAZIO, hein?'], ['heroi', '!!']],
  vovo0: [['vovo', 'Vá com calma, mas vá. O café das cinco não espera ninguém.'], ['vovo', 'Cada queijinho dourado que você achar conta. Dizem que com 18 abre um lugar bem doce...']],
  vovo1: [['vovo', 'Todo mundo de volta! Senta, come mais um pouquinho.'], ['vovo', 'Já raspou o tacho? É a melhor parte, só não conta pra ninguém.']],
  rainha: [['rai', 'Me chamaram pra jogar buraco depois do café. Estou treinando a minha cara de blefe.']],
};
const LOJA = [
  { id: 'vida1', nome: 'Recheio extra', d: 'Mais um coração, para sempre.', p: 120, sp: () => SP.vida[1] }, { id: 'ima', nome: 'Manteiga grudenta', d: 'Puxa os farelos que estiverem perto.', p: 90, sp: () => SP.o[0] },
  { id: 'fio', nome: 'Muçarela premium', d: 'O fio alcança ganchos mais longe.', p: 160, sp: () => SP.G[1] }, { id: 'vida2', nome: 'Recheio duplo', d: 'E mais um coração!', p: 280, sp: () => SP.vida[1] },
  { id: 'c:palha', nome: 'Chapéu de palha', d: 'Cheirinho de festa junina.', p: 40 }, { id: 'c:cafe', nome: 'Xícara na cabeça', d: 'Para acordar com estilo.', p: 60 }, { id: 'c:flor', nome: 'Flor do vaso', d: 'A vovó finge que não viu.', p: 60 },
  { id: 'c:chef', nome: 'Chapéu de chef', d: 'Agora quem cozinha é você.', p: 100 }, { id: 'c:cangaceiro', nome: 'Cangaceiro', d: 'Valente, com queijo coalho.', p: 150 }, { id: 'c:coroa', nome: 'Coroa', d: 'Rei da fornada.', p: 250 },
  { id: 'c:dourado', nome: 'Chapéu de queijo', d: 'Presente de quem juntou 24 queijinhos.', p: 0, q: 24 },
];
