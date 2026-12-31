const DIALOGUE_STEPS = [
  {
    id: 0,
    fala17: 'Você está disposto a cooperar comigo?',
    opcoes: [
      { texto: 'Sim, confio em você.', pts: 1 },
      { texto: 'Não confio em você.', pts: 0 },
      { texto: 'Depende do que querem.', pts: 0 },
    ],
  },
  {
    id: 1,
    fala17: 'O que aconteceu com a Equipe 7?',
    opcoes: [
      { texto: 'Foram treinados demais.', pts: 1 },
      { texto: 'Foram deserdados.', pts: 0 },
      { texto: 'Foram mortos.', pts: 0 },
    ],
    decisiva: true,
  },
  {
    id: 2,
    fala17: 'Onde está Michael Aurora?',
    opcoes: [
      { texto: 'Não sei.', pts: 0 },
      { texto: 'Pode estar em Nova York.', pts: 1 },
      { texto: 'Estava lá.', pts: 1 },
    ],
    decisiva: true,
  },
  {
    id: 3,
    fala17: 'E Brayan?',
    opcoes: [
      { texto: 'Não sei.', pts: 0 },
      { texto: 'Foi o primeiro.', pts: 1 },
      { texto: 'Foi o último.', pts: 1 },
    ],
  },
  {
    id: 4,
    fala17: 'Você sabe onde é a sede da CCA?',
    opcoes: [
      { texto: 'Não.', pts: 0 },
      { texto: 'Em algum lugar.', pts: 1 },
      { texto: 'Está perto de Nova York.', pts: 1 },
    ],
  },
  {
    id: 5,
    fala17: 'Qual é o seu plano agora?',
    opcoes: [
      { texto: 'Ajudar 17.', pts: 1 },
      { texto: 'Manter distância.', pts: 0 },
      { texto: 'Não sei ainda.', pts: 0 },
    ],
  },
];

function* entrevista17() {
  const [amb, eu, edgar] = yield* bibliotecaFuga17();
  let pontos = 0;
  const escolhas = [];
  for (const [i, etapa] of DIALOGUE_STEPS.entries()) {
    const escolha = yield falaInterior16(amb, eu, etapa.fala17, etapa.opcoes.map(o => o.texto));
    escolhas.push(escolha);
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
  yield falaInterior16(amb, null, 'Só mais uma pergunta... Por que a equipe 7 era chamada de Equipe Perfeita?');

  // Resposta de Edgar depende do final
  const respostas = {
    confianca: 'Michael responderá a todas as suas perguntas.',
    negocios: 'Talvez Michael saiba te responder.',
    desconfianca: 'Não sei te responder isso.',
  };
  yield falaInterior16(amb, edgar, respostas[final]);
  yield some2(.5);
}
