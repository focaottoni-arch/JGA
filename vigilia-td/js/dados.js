"use strict";

const DADOS = (() => {
  const raridades = [
    {nome:"Inicial",cor:"#91e2c5",peso:0}, {nome:"Raro",cor:"#85d2ff",peso:54},
    {nome:"Épico",cor:"#d9a9ff",peso:29}, {nome:"Lendário",cor:"#ffc779",peso:14},
    {nome:"Mítico",cor:"#ff91ae",peso:3}
  ];
  const ataques = {
    corte:{nome:"Corte",forma:"corte",n:1,raio:0,f:.98,v:900},
    leque:{nome:"Leque",forma:"lamina",n:3,raio:0,f:.70,v:730},
    fogo:{nome:"Esfera de fogo",forma:"fogo",n:5,raio:37,f:.89,v:540,queima:.14},
    raio:{nome:"Descarga",forma:"raio",n:1,raio:0,f:1.26,v:1180},
    cadeia:{nome:"Corrente elétrica",forma:"raio",n:4,raio:51,f:.83,v:1050},
    flecha:{nome:"Disparo perfurante",forma:"flecha",n:3,raio:0,f:.90,v:830},
    chuva:{nome:"Chuva de projéteis",forma:"pena",n:6,raio:49,f:.70,v:600},
    eco:{nome:"Marca pulsante",forma:"eco",n:4,raio:42,f:.84,v:630,marca:.13},
    sombra:{nome:"Chama sombria",forma:"sombra",n:3,raio:28,f:.85,v:700,queima:.50},
    gelo:{nome:"Estilhaço",forma:"gelo",n:4,raio:31,f:.69,v:680,lento:.27},
    nevoa:{nome:"Campo lento",forma:"gelo",n:8,raio:64,f:.62,v:650,lento:.38},
    martelo:{nome:"Impacto",forma:"impacto",n:5,raio:42,f:1.03,v:760},
    onda:{nome:"Onda",forma:"agua",n:7,raio:49,f:.84,v:680},
    cometa:{nome:"Cometa",forma:"fogo",n:9,raio:63,f:1.09,v:480},
    broca:{nome:"Rompe-armadura",forma:"broca",n:2,raio:0,f:1.14,v:790,perfurante:true},
    jardim:{nome:"Armadilha",forma:"flor",n:6,raio:47,f:.73,v:620,queima:.30},
    pulso:{nome:"Pulso de apoio",forma:"eco",n:4,raio:32,f:.56,v:780,marca:.22},
    sabre:{nome:"Arco espectral",forma:"sabre",n:8,raio:54,f:1.06,v:870},
    credito:{nome:"Produção",forma:"credito",n:0,raio:0,f:0,v:0,renda:55},
    tesouro:{nome:"Mina de ouro",forma:"credito",n:0,raio:0,f:0,v:0,renda:78},
    prisma:{nome:"Luz refratada",forma:"prisma",n:5,raio:42,f:.83,v:760,perfurante:true},
    corvos:{nome:"Revoada",forma:"pena",n:5,raio:47,f:.81,v:650,marca:.25},
    espinho:{nome:"Espinhos",forma:"flor",n:6,raio:42,f:.92,v:780,perfurante:true},
    tsuki:{nome:"Selo ilusório",forma:"sombra",n:7,raio:56,f:.90,v:780,marca:.21,lento:.22}
  };

  const passivas = {
    arranque:["Impulso","O primeiro golpe de cada onda tem +45% de dano."],
    chefia:["Duelo","Causa +35% de dano em chefes."],
    filo:["Finalizador","Causa +38% de dano em alvos abaixo de 30% de vida."],
    rastro:["Vento contrário","Golpes reduzem a velocidade em 13% por 1,2 s."],
    quebra:["Quebra-guarda","Ignora 60% da redução de dano da armadura."],
    cinza:["Brasa teimosa","Golpes aplicam queima durante 2 s."],
    eco:["Ressonância","Cada quarto ataque ganha +65% de dano."],
    frente:["Primeira linha","Causa +28% de dano a alvos na metade final do trajeto."],
    atra:["Sentinela","Causa +30% de dano na metade inicial do trajeto."],
    calma:["Ritmo longo","A partir do quarto ataque da onda, recarrega 18% mais rápido."],
    neve:["Estilhaça","Causa +28% de dano a alvos já lentos."],
    laço:["Olho da equipe","Alvos atingidos recebem +14% de dano da equipe por 2 s."],
    ferida:["Corte aberto","Causa +30% de dano a alvos já marcados."],
    premio:["Caçador","Ganha 3 moedas por eliminação."],
    guarda:["Mão firme","Golpes contra inimigos rápidos causam +30% de dano."],
    centelha:["Descarga extra","Cada terceiro disparo alcança até dois alvos adicionais."],
    sol:["Última luz","Ganha +30% de dano enquanto a base está com meia vida ou menos."],
    bolsa:["Bons negócios","Gera 40 moedas extras no fim de cada onda."],
    vizinho:["Guia de campo","Aliados dentro do alcance recarregam 12% mais rápido."],
    alcance:["Vista longa","Golpes a mais de 75% do alcance causam +32% de dano."],
    perto:["Ponto cego","Golpes a menos de metade do alcance causam +35% de dano."],
    duelo:["Leitura","Após atingir o mesmo líder três vezes, ganha +32% de dano nele."],
    vacina:["Marca solar","Inimigos queimando recebem +26% de dano desta unidade."],
    divida:["Coincidência","Na primeira eliminação de cada onda, ganha 22 moedas."]
  };

  // Cada ficha descreve quatro ataques, um papel de combate e sua silhueta.
  const fichas = [
    ["sasuke","Sasuke",0,"espadachim","24233d 7784a7 b88dfa eab994",310,116,1.10,20,"arranque",["corte","fogo","raio","sabre"],["Corte do Cedro","Katon: Leque Rubro","Chidori: Nó Celeste","Susanoo: Arco da Noite"]],
    ["itachi","Itachi",0,"manto","221e31 46324f f66e84 ecc4a8",350,127,1.44,24,"laço",["leque","corvos","sombra","tsuki"],["Lâminas da Penumbra","Círculo dos Corvos","Amaterasu: Jardim Negro","Tsukuyomi: Véu Escarlate"]],
    ["mina","Mina",0,"lanterna","50445c 356553 94e2a9 d49a72",225,104,1.35,13,"rastro",["gelo","eco","nevoa","prisma"],["Brisa Guardiã","Farol Verde","Pátio de Névoa","Aurora de Vidro"]],
    ["aki","Akari",1,"rabo","633347 624766 ffba8b e8b994",265,107,.96,16,"frente",["corte","leque","fogo","sabre"],["Risco de Âmbar","Passo Rubro","Corda de Brasa","Corte do Retorno"]],
    ["mako","Mako",1,"capuz","4a3c59 384878 9ce1e9 c29172",250,126,1.24,17,"alcance",["flecha","leque","prisma","chuva"],["Agulha do Rio","Agulhas Gêmeas","Passagem de Safira","Chuva de Agulhas"]],
    ["rei","Rei",1,"monge","393040 8b6849 f8d586 ebbb8e",235,99,1.23,18,"perto",["martelo","onda","eco","cometa"],["Sino de Bronze","Onda do Claustro","Campana Partida","Sétimo Badalo"]],
    ["iro","Iro",1,"arco","71534a 326e75 f1d38d e2ad87",260,140,1.40,19,"guarda",["flecha","chuva","broca","prisma"],["Flecha de Junco","Telhado de Flechas","Junco de Aço","Horizonte Polido"]],
    ["tama","Tama",1,"mascara","465674 633454 f79abb d4a587",255,110,1.49,19,"ferida",["eco","sombra","corvos","tsuki"],["Sussurro","Vela Vazia","Chuva de Cinza","Salão das Máscaras"]],
    ["jiro","Jiro",1,"punhos","352f3b 82634f ffb183 c98d66",245,89,.94,18,"quebra",["corte","martelo","broca","sabre"],["Punho de Pedra","Coluna de Barro","Fenda Rápida","Muralha ao Meio"]],
    ["sora","Sora",1,"gorro","647084 516585 a2dfff ebc1ac",255,118,1.37,18,"neve",["gelo","flecha","nevoa","onda"],["Frio Manso","Agulha de Geada","Estação Branca","Maré Ártica"]],
    ["lino","Lino",1,"chapeu","4c554a 786344 f7d490 cc986e",290,77,2.10,4,"bolsa",["credito","tesouro","credito","tesouro"],["Barraca","Caixa de Troca","Feira Noturna","Armazém da Liga"]],
    ["hana","Hana",1,"flor","78445c 713c5c ffadc0 f5c4a1",260,112,1.51,18,"cinza",["jardim","fogo","espinho","cometa"],["Flor de Sal","Pétala Incandescente","Jardim de Lâminas","Florescer do Sol"]],
    ["noa","Noa",1,"oculos","54435d 42566d f8d296 d5a38b",255,129,1.22,16,"calma",["flecha","prisma","raio","cadeia"],["Dardo Raso","Visor Prismático","Linha Cobre","Circuito de Rua"]],
    ["rui","Rui",1,"gorro","543c35 654450 ffa68e e0a17c",238,105,1.28,14,"premio",["leque","corte","flecha","sabre"],["Dobradura","Tesoura Baixa","Papel de Corte","Mil Dobras"]],
    ["emi","Emi",1,"leque","453750 81445e f6a3bc efc0a7",278,123,1.38,18,"eco",["leque","onda","corvos","chuva"],["Leque de Seda","Dança do Vento","Leque do Bando","Palco Celeste"]],
    ["gael","Gael",1,"monge","664d46 52606b a4e3c6 bc885d",263,101,1.31,19,"divida",["martelo","broca","fogo","sabre"],["Bastão de Sal","Racha-Mina","Carvão Aberto","Montanha Cindida"]],
    ["ves","Véspera",2,"manto","2a2b45 494969 c1b1ff e1b293",335,136,1.56,26,"atra",["sombra","eco","tsuki","prisma"],["Vela da Vigília","Reflexo Vesgo","Anel da Meia-Noite","Último Vitral"]],
    ["nami","Nami",2,"arco","516277 346569 91d9e4 f2c49c",325,146,1.42,24,"chefia",["flecha","onda","prisma","broca"],["Flecha de Espuma","Enseada","Arco da Lua D'água","Arpão do Fundo"]],
    ["ren","Ren",2,"espadachim","453449 625074 ff9988 b58370",300,102,.92,19,"duelo",["corte","leque","sabre","raio"],["Linha em Branco","Três Riscos","Marca da Bainha","Ruptura de Um Instante"]],
    ["yuna","Yuna",2,"lanterna","4a4f64 594975 f0da96 e5b082",300,135,1.65,20,"vizinho",["pulso","prisma","eco","corvos"],["Lanterna de Seda","Rosa Prismática","Beco de Ecos","Vigília do Bando"]],
    ["torg","Torg",2,"armadura","4d3f45 61546a e49b7f a66a5d",380,107,1.69,32,"quebra",["martelo","broca","onda","cometa"],["Marreta Amarela","Pino de Cerco","Batida Sísmica","Forja na Lua"]],
    ["fuu","Fuu",2,"rabo","684361 525789 eed18e f3bda0",310,113,1.15,22,"centelha",["raio","leque","cadeia","prisma"],["Estalo","Trevo Rápido","Relâmpago Azul","Trilho da Tempestade"]],
    ["mira","Mira",2,"oculos","605164 567a79 c2f3bc e3b090",335,145,1.61,25,"alcance",["flecha","broca","chuva","prisma"],["Olho do Trilho","Munição de Prata","Cerco Linear","Foco do Horizonte"]],
    ["izumi","Izumi",2,"flor","734369 4c5873 f2abd7 b4846e",325,117,1.46,23,"vacina",["jardim","fogo","sombra","espinho"],["Semente Guiada","Jasmim Rubro","Terra da Cinza","Raiz do Dragão"]],
    ["kuo","Kuo",2,"chapeu","5d4d41 3e6863 fbd686 e7aa78",375,83,2.25,4,"bolsa",["tesouro","credito","tesouro","credito"],["Correio da Feira","Bolsa de Fibra","Carrinho da Meia-Lua","Banco do Distrito"]],
    ["sae","Sae",2,"leque","5f4673 5b4168 ffabca f4c4a6",339,126,1.44,24,"frente",["leque","eco","onda","tsuki"],["Ondulação","Leque de Ecos","Tsunami de Seda","Mares de Sonho"]],
    ["rozen","Rozen",3,"mascara","3c2d4a 4a3c68 bdf2db d4a084",420,125,1.22,28,"ferida",["sombra","corvos","tsuki","sabre"],["Vidro Fumê","Ninho Invisível","Anel do Abismo","Galho da Noite"]],
    ["astrid","Astrid",3,"armadura","576078 4e537d ece2b9 dcb18f",425,122,1.66,35,"sol",["martelo","prisma","cometa","sabre"],["Clava Estelar","Comando de Cristal","Aurora em Chamas","Gume da Última Luz"]],
    ["aoi","Aoi",3,"rabo","41616c 47617a a1eae8 edb8a3",415,133,1.32,28,"neve",["gelo","onda","nevoa","prisma"],["Cascata Selada","Braço do Rio","Praça Congelada","Trono de Gelo"]],
    ["ken","Ken",3,"espadachim","4a3542 754545 ff925c c38969",405,111,.96,25,"filo",["corte","sabre","broca","fogo"],["Corte do Amanhã","Oito Passos","Espada de Cobre","Forja do Alvorecer"]],
    ["yori","Yori",3,"monge","676777 5b5673 ffddaf cba986",410,122,1.58,29,"vizinho",["pulso","eco","chuva","cometa"],["Batida Coral","Câmara Sonora","Nuvem de Sinos","Templo no Céu"]],
    ["ani","Ani",3,"flor","6e4868 754d6a ebd4a0 a9755c",420,130,1.47,28,"cinza",["fogo","jardim","espinho","cometa"],["Facho da Estrada","Flores Candentes","Espinhos de Lótus","Bosque Vulcânico"]],
    ["nyx","Nyx",3,"capuz","37334a 464067 f6a5d6 ecb894",430,141,1.48,28,"eco",["corvos","sombra","tsuki","cadeia"],["Pena de Prata","Véu Escuro","A Fenda","Constelação Errante"]],
    ["tetsu","Tetsu",3,"oculos","4a3f45 4b6669 f6b180 bd8768",436,121,1.46,31,"divida",["broca","martelo","raio","prisma"],["Broca Veloz","Bigorna Azul","Disparo de Metal","Aurora Mecânica"]],
    ["uren","Uren",4,"manto","4f416b 4c5482 d6adff d2a58f",500,151,1.63,37,"laço",["eco","cadeia","tsuki","cometa"],["Anel do Vazio","Reverso do Relâmpago","Leitura do Firmamento","Estrela do Retorno"]],
    ["kaori","Kaori",4,"arco","624443 854857 ffb888 e7b88c",480,157,1.36,34,"chefia",["flecha","fogo","chuva","sabre"],["Flecha do Alvorecer","Sol Cortado","Mil Sóis de Papel","Escadaria Solar"]],
    ["niru","Niru",4,"mascara","3a4560 425969 9fe8cd c98e75",490,142,1.52,35,"centelha",["raio","cadeia","prisma","onda"],["Descarga de Jade","Espiral da Tormenta","Mil Facetas","Ciclone de Verão"]],
    ["momo","Momo",4,"leque","75506a 725789 ffa0be f2bd9f",475,132,1.48,35,"sol",["leque","jardim","corvos","tsuki"],["Abanico de Lua","Pomar Onírico","Jardim Itinerante","Cortejo das Estrelas"]],
    ["kaeru","Kaeru",4,"punhos","36343f 5c4160 a4e1dd a36d5a",470,108,1.01,32,"duelo",["corte","martelo","sabre","cadeia"],["Pulso Íntegro","Torre Desfeita","Arco de Tempestade","Impacto do Trovão"]],
    ["luz","Luz",4,"lanterna","686177 676882 fce1a0 f0c2a7",490,145,1.51,31,"vizinho",["pulso","prisma","cometa","onda"],["Vela de Três Chamas","Farol dos Bairros","Raio de Sol","Maré Luminosa"]]
  ];
  const unidades = fichas.map(([id,nome,raridade,visual,cores,preco,alcance,intervalo,dano,passiva,sequencia,nomes],ordem) => ({
    id,nome,raridade,visual,cores:cores.split(" ").map(c=>"#"+c),preco,alcance,intervalo,dano,passiva,ordem,
    formas:sequencia.map((ataque,nivel)=>({ataque,nome:nomes[nivel]}))
  }));
  const porId = Object.fromEntries(unidades.map(u=>[u.id,u]));
  const mapas = [
    {id:"jade",nome:"Jardins do Eclipse",texto:"Curvas juntas dão espaço para ataques em área.",cor:"#9df0cd",fundo:"#203544",chao:"#37575e",chao2:"#2c4754",caminho:"#79717b",sombra:"#53485f",agua:"#225e6b",nomeChefe:"Guardião de Argila",modo:0,
      rota:[[-35,112],[145,112],[188,130],[196,245],[232,277],[422,277],[472,247],[473,113],[514,83],[664,83],[706,116],[713,294],[749,326],[935,326]]},
    {id:"doca",nome:"Doca dos Sinos",texto:"A linha do cais favorece perfuração e alcance.",cor:"#96dfff",fundo:"#293e5e",chao:"#425771",chao2:"#344769",caminho:"#847a82",sombra:"#51455e",agua:"#2c607d",nomeChefe:"Sentinela de Âncora",modo:1,
      rota:[[-35,322],[122,322],[160,282],[160,129],[198,91],[352,91],[387,123],[388,202],[438,235],[595,235],[636,196],[636,120],[680,82],[936,82]]},
    {id:"brasa",nome:"Santuário da Brasa",texto:"Dois braços convergem perto do portão. Cubra ambos.",cor:"#ffd2a0",fundo:"#4e334a",chao:"#6e4952",chao2:"#503648",caminho:"#a28180",sombra:"#674d63",agua:"#5a405e",nomeChefe:"Titã do Eclipse",modo:2,
      rota:[[-35,105],[174,105],[227,151],[227,214],[274,251],[435,251],[494,286],[494,340],[536,372],[703,372],[751,332],[751,220],[797,190],[936,190]],
      rota2:[[-35,342],[135,342],[185,304],[257,304],[310,273],[443,273],[494,304],[494,340],[536,372],[703,372],[751,332],[751,220],[797,190],[936,190]]}
  ];
  const inimigos = {
    nevoa:{nome:"Espectro",hp:23,v:57,cor:"#aad4d8",r:13,moeda:5,dano:1},
    corre:{nome:"Fagulha",hp:26,v:103,cor:"#ffb290",r:10,moeda:6,dano:1},
    ferro:{nome:"Carapaça",hp:72,v:43,cor:"#e9d1ac",r:16,moeda:10,dano:2,arm:.48},
    dupla:{nome:"Gêmeo",hp:65,v:53,cor:"#bca6e0",r:16,moeda:9,dano:2,filhos:true},
    eter:{nome:"Fenda",hp:119,v:66,cor:"#e7a5ca",r:16,moeda:12,dano:2,arm:.22},
    guarda:{nome:"Guardião",hp:680,v:39,cor:"#ffd09e",r:25,moeda:55,dano:7,arm:.2,boss:true},
    chefe:{nome:"Colosso",hp:1660,v:32,cor:"#f195bd",r:32,moeda:115,dano:12,arm:.25,boss:true}
  };
  const ondas = [
    [["nevoa",10,.61]], [["nevoa",6,.52],["corre",7,.47]],
    [["corre",8,.30],["nevoa",10,.36]], [["ferro",4,.76],["corre",8,.28]],
    [["dupla",6,.56],["nevoa",12,.31]], [["corre",16,.26],["ferro",7,.56]],
    [["nevoa",10,.24],["guarda",1,1],["dupla",7,.46]],
    [["dupla",10,.36],["corre",13,.24]], [["ferro",10,.38],["eter",7,.47]],
    [["corre",18,.23],["eter",10,.40],["nevoa",8,.20]],
    [["guarda",2,1.5],["ferro",11,.35],["dupla",9,.36]],
    [["eter",12,.35],["corre",15,.22],["dupla",10,.30]],
    [["ferro",12,.34],["eter",16,.32],["corre",12,.23]],
    [["guarda",3,1.25],["dupla",14,.29],["eter",13,.28]],
    [["ferro",10,.32],["chefe",1,1],["eter",15,.27],["corre",16,.19],["guarda",2,1.25]]
  ];
  return {raridades,ataques,passivas,unidades,porId,mapas,inimigos,ondas};
})();
if(typeof module!=="undefined")module.exports=DADOS;
