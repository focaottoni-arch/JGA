"use strict";

const HISTORIA = (() => {
  const voz = (pessoa, texto, tons = ["quieta", "quieta"]) => ({ pessoa, texto, tons });
  const escolhas = (texto, chave, opcoes) => ({ ...voz("Lia", texto), chave, opcoes });
  const final = {
    microfone: "Lia voltou na quinta seguinte. Dessa vez, escreveu seu nome antes de escolher a primeira nota.",
    fita: "Na semana seguinte, Lia levou outra gravação. Desta vez deixou o botão vermelho ligado até o silêncio."
  };

  return {
    titulo: "Até o Último Ruído",
    final,
    capitulos: [
      {
        nome: "Frequência",
        fundo: "01",
        elenco: ["lia"],
        cenas: () => [
          voz("Lia", "Rádio três. O conserto era no botão de volume. Agora ele só toca quando está no máximo."),
          voz("Lia", "Pelo menos alguém aqui aprendeu a se fazer ouvir.", ["sorriso"]),
          voz("Narração", "No fundo da gaveta, embaixo dos parafusos, uma fita. Na etiqueta, escrita à mão: para a Lia de depois."),
          voz("Fita", "Teste. Um, dois. Se eu deixar o gravador ligado, será que a Lia mais velha responde?"),
          voz("Lia", "Oi.", ["decidida"]),
          voz("Narração", "A campainha da oficina tocou. Lia parou a fita antes de ouvir o resto."),
          { ...voz("Iara", "Voltei pelo rádio. E pelo seu nome, que sumiu da lista de quinta.", ["quieta", "sorriso"]), elenco: ["lia", "iara"] },
          { ...voz("Lia", "A lista ficou mais organizada sem mim."), elenco: ["lia", "iara"] },
          { ...voz("Iara", "Ficou com um buraco. Posso te mostrar uma coisa lá na rádio amanhã? Quinze minutos.", ["quieta", "atenta"]), elenco: ["lia", "iara"] },
          { ...voz("Lia", "Quinze. E só se você ouvir o meu rádio no volume máximo.", ["sorriso", "sorriso"]), elenco: ["lia", "iara"] }
        ]
      },
      {
        nome: "Ensaio",
        fundo: "02",
        elenco: ["lia", "iara"],
        cenas: s => [
          voz("Iara", "A gente precisa de uma vinheta pra chamar o programa. Eu fiz uma com quatro notas. A quarta parece a buzina de um pato."),
          voz("Lia", "Deixa só três. O pato pode ter o próprio programa.", ["sorriso", "sorriso"]),
          voz("Narração", "Iara abriu espaço no banco. Lia sentou perto o bastante para ler as anotações de cabeça para baixo."),
          voz("Iara", "Sua mão tremeu quando eu falei da lista. Quer me dizer o que aconteceu?", ["quieta", "atenta"]),
          escolhas("Lia passou o polegar pela borda da fita.", "abertura", [
            ["contou", "Contar por que tirou o nome"],
            ["ensaiou", "Pedir pra ensaiar primeiro"]
          ]),
          s.abertura === "contou"
            ? voz("Lia", "Na última vez, perdi a entrada e fingi que o microfone tinha falhado. Eu ainda lembro da cara de quem estava esperando.")
            : voz("Lia", "Eu ainda não sei contar isso. Pode ficar aqui comigo enquanto eu tento as três notas?"),
          s.abertura === "contou"
            ? voz("Iara", "Eu lembro que você ficou até o fim pra me ajudar a enrolar os cabos. Se perder a entrada outra vez, eu te dou o sinal de novo.", ["quieta", "atenta"])
            : voz("Iara", "Posso. Você quer que eu conte até três ou quer me dar o sinal?", ["quieta", "atenta"]),
          { ...voz("Lia", "Lá vai. Ré, lá, mi.", ["decidida", "sorriso"]), notas: ["Ré", "Lá", "Mi"] },
          voz("Narração", "A última nota ficou no ar um pouco mais. Iara tinha batido o pé no ritmo e encostado o tênis no de Lia."),
          voz("Iara", "Quer ensaiar mais um pouco amanhã? Podemos ir tomar um café depois.", ["sorriso", "sorriso"]),
          voz("Lia", "Quero. Mas amanhã eu só tenho tempo pro café. O ensaio pode ser hoje, mais uma vez.", ["sorriso", "sorriso"])
        ]
      },
      {
        nome: "No ar",
        fundo: "03",
        elenco: ["lia", "iara"],
        cenas: s => [
          voz("Narração", "Chegou quinta. Faltavam quatro minutos. Lia trouxe a fita no bolso da jaqueta."),
          s.abertura === "contou"
            ? voz("Iara", "Combinei o sinal com você. Vou estar do outro lado do vidro. Se quiser outra entrada, faz assim com a mão.", ["quieta", "atenta"])
            : voz("Iara", "Trouxe duas cadeiras. Se quiser repetir o que fez no ensaio, você dá o sinal e eu fico aqui.", ["quieta", "atenta"]),
          voz("Lia", "Tem uma coisa que eu queria ouvir antes. Até o fim, dessa vez.", ["decidida"]),
          voz("Fita", "Eu parei de tocar quando apertei a tecla errada. Agora vou tentar outra vez sem apagar o que já gravei."),
          voz("Fita", "Se ainda tiver vergonha de mostrar, pode deixar baixinho. Mas deixa seu nome. Eu queria saber se era a gente."),
          voz("Narração", "Vinham três notas. A segunda era diferente. A Lia de antes continuou tocando. A de agora deixou a fita acabar."),
          escolhas("O retorno apitou. Lia pegou a folha onde tinha apagado seu nome.", "transmissao", [
            ["microfone", "Tocar ao vivo e dizer meu nome"],
            ["fita", "Transmitir a gravação com meu nome"]
          ]),
          s.transmissao === "microfone"
            ? voz("Lia", "Meu nome é Lia. A primeira nota pode sair torta. Deixem o volume onde está.", ["decidida", "sorriso"])
            : voz("Lia", "O áudio de hoje é meu. Pode apertar o botão, Iara. Eu vou ficar pra ouvir.", ["decidida", "sorriso"]),
          s.transmissao === "microfone"
            ? voz("Narração", "A mão tremeu no ré. Iara levantou a mão do outro lado do vidro. Lia respirou e tocou o lá.")
            : voz("Narração", "O rádio tocou a versão do ensaio. No fim do mi, ainda se ouvia a risada baixinha das duas."),
          voz("Narração", "Quando a luz apagou, Lia escreveu o nome na lista da semana que vem.")
        ]
      },
      {
        nome: "Depois",
        fundo: "04",
        elenco: ["lia", "iara"],
        cenas: s => [
          voz("Narração", "Do lado de fora, Iara dividiu com Lia um café que já tinha esfriado."),
          s.abertura === "contou"
            ? voz("Lia", "Você se lembrava de mim enrolando os cabos. Eu só me lembrava da entrada que perdi.")
            : voz("Lia", "Quero te contar agora por que eu tirei meu nome. Pode ser andando?"),
          s.abertura === "contou"
            ? voz("Iara", "E hoje vou me lembrar da sua cara quando a luz apagou. Você ficou olhando pra folha e sorrindo.", ["quieta", "sorriso"])
            : voz("Iara", "Pode. O café já esfriou mesmo. A gente vai devagar.", ["quieta", "sorriso"]),
          voz("Lia", "Amanhã você quer me ver fora daqui? Tipo um encontro mesmo.", ["decidida", "atenta"]),
          voz("Iara", "Quero. E vou pedir um café quente dessa vez.", ["sorriso", "sorriso"]),
          voz("Narração", "Lia deixou a mão perto da de Iara no banco. Iara virou a palma. Ficaram lá até a rua começar a clarear."),
          voz("Lia", "Uma nota saiu errada quando gravei aquela fita. Eu queria mandar uma resposta. Hoje, enfim, mandei.", ["sorriso", "sorriso"])
        ]
      }
    ]
  };
})();
