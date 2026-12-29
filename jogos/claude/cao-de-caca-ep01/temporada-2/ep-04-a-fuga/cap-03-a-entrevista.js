const DIALOGUE_STEPS = [
  {
    "id": 0,
    "fala17": "O que perguntar?",
    "decisiva": false,
    "opcoes": [
      {
        "texto": "Por que a equipe 7 era diferente?",
        "resposta": "Vocês desenvolveram algo que a CCA não esperava: personalidade e vontade própria.",
        "pts": 0
      },
      {
        "texto": "O que vocês esperavam de nós?",
        "resposta": "Obediência absoluta. Mas a equipe 7 contrariou nossas expectativas.",
        "pts": 0
      }
    ]
  },
  {
    "id": 1,
    "fala17": "O que perguntar?",
    "decisiva": true,
    "opcoes": [
      {
        "texto": "Por que eliminaram meus companheiros?",
        "resposta": "A CCA temia que vocês se voltassem contra a própria organização.",
        "pts": 1
      },
      {
        "texto": "Não me interessa o destino dos outros.",
        "resposta": "Então talvez você ainda pense como eles ensinaram.",
        "pts": 0
      },
      {
        "texto": "Quem autorizou as eliminações?",
        "resposta": "Não posso confirmar quem tomou essa decisão.",
        "pts": 0
      }
    ]
  },
  {
    "id": 2,
    "fala17": "O que perguntar?",
    "decisiva": false,
    "opcoes": [
      {
        "texto": "Por que eu e o 02 éramos diferentes?",
        "resposta": "Vocês dois demonstravam a obediência que a organização desejava.",
        "pts": 0
      },
      {
        "texto": "Todos estavam na lista de eliminação?",
        "resposta": "Até mesmo aqueles considerados obedientes.",
        "pts": 0
      }
    ]
  },
  {
    "id": 3,
    "fala17": "O que perguntar?",
    "decisiva": false,
    "opcoes": [
      {
        "texto": "Brayan estava dizendo a verdade?",
        "resposta": "Ele descobriu informações que jamais deveria ter visto.",
        "pts": 0
      },
      {
        "texto": "Por que Brayan abandonou a CCA?",
        "resposta": "Ele percebeu que a organização havia se voltado contra a própria equipe.",
        "pts": 0
      },
      {
        "texto": "O que aconteceu com os outros?",
        "resposta": "Alguns foram eliminados pela CCA. Sobre os demais, não tenho certeza.",
        "pts": 0
      }
    ]
  },
  {
    "id": 4,
    "fala17": "O que perguntar?",
    "decisiva": true,
    "opcoes": [
      {
        "texto": "Quero impedir que outras crianças passem pelo mesmo.",
        "resposta": "Talvez você realmente tenha mudado desde aquela época.",
        "pts": 1
      },
      {
        "texto": "Só quero encontrar a CCA.",
        "resposta": "Entendo. Mas não conheço suas verdadeiras intenções.",
        "pts": 0
      },
      {
        "texto": "Não preciso que confie em mim.",
        "resposta": "Nesse caso, também não espere que eu conte tudo.",
        "pts": 0
      }
    ]
  },
  {
    "id": 5,
    "fala17": "O que perguntar?",
    "decisiva": false,
    "opcoes": [
      {
        "texto": "Você conhece alguém que possa me ajudar?",
        "resposta": "Existe alguém que talvez tenha as respostas que procura.",
        "pts": 0
      },
      {
        "texto": "Onde posso continuar minha investigação?",
        "resposta": "Há uma pessoa que você precisa encontrar.",
        "pts": 0
      }
    ]
  }
];

function* entrevista17() {
  const [amb, eu, edgar] = yield* bibliotecaFuga17();
  let pontos = 0;
  const escolhas = [];
  for (const [i, etapa] of DIALOGUE_STEPS.entries()) {
    const escolha = yield falaInterior16(amb, eu, etapa.fala17, etapa.opcoes.map(o => o.texto));
    escolhas.push(escolha);
    yield falaInterior16(amb, eu, etapa.opcoes[escolha].texto);
    yield falaInterior16(amb, edgar, etapa.opcoes[escolha].resposta);
    if (i === 1 || i === 4) pontos += etapa.opcoes[escolha].pts;
  }
  const final = ['desconfianca','negocios','confianca'][pontos];
  if (!REVER) {
    estadoFuga17().dialogo = { escolhas, resultado: final };
    salva();
  }
  const finais = {
    confianca: ['edgar16', 'Aurora vive em Nova York. Frequentava o salão de xadrez no Village. Entre 21h e 23h. Diga que procura o jogador de branco das blusas de xadrez. Ele detesta perder.'],
    negocios: ['edgar16', 'Existe um homem. Michael. Vive em Nova York, no Brooklyn. Se ele souber onde a organização está, será por procuração. Não confie em primeira mão.'],
    desconfianca: ['edgar16', 'Não sei se posso confiar em você. Se quer respostas, procure Michael. Nova York. É tudo que digo.'],
  };

  const f = finais[final];
  yield falaInterior16(amb, edgar, f[1]);

  // Última pergunta obrigatória
  yield falaInterior16(amb, eu, 'Só mais uma pergunta... Por que a equipe 7 era chamada de Equipe Perfeita?');

  // Resposta de Edgar depende do final
  const respostas = {
    confianca: 'Michael responderá a todas as suas perguntas.',
    negocios: 'Talvez Michael saiba te responder.',
    desconfianca: 'Não sei te responder isso.',
  };
  yield falaInterior16(amb, edgar, respostas[final]);
  yield some2(.5);
}
