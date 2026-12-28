// Gerado por ferramentas/pastas.py: em que pasta está cada imagem.
const PASTAS = {
  'motor/img/': 'ala arena arena6 armaz12 atores atores2 balcao6 bar6 barco14 beco8 bonecos bonecos2 bonecos3 bonecos4 bonecos5 bunker bustos11 bustos11r bustos14 bustos14r bustos6 bustos6r bustos7 bustos7r bustos8 bustos8r bustos9 bustos9r camera carros14 cartucho ceu ceu14 corte6 costas escadaria escola estudio fabrica fone7 fundoarena fundoarm12 fundobar fundobeco fundomar14 gaivota14 galpao gente14m gente6 gente7 grade60 grade61 homens8 jornal jornal2 lut_b12 lut_bcc lut_bra lut_imp lut_impr lut_l12 lut_l17 lut_l8 lut_sam lut_tit mao6 mesa objetos objetos10 objetos12 objetos2 objetos3 objetos4 objetos5 objetos6 objetos7 objetos9 oculos6 patio12 pistola policia policia2 popa14 praca9 predios0 predios1 quarto roda14 rua rua7 rua8 ruafab sala torcida viatura',
  'temporada-1/ep-01-o-piloto/img/': 'cozinha restaurante servico',
  'temporada-1/ep-03-primeiro-o-trafico/img/': 'atores3 cabeca17 entrada frente17 frentefab sentado',
  'temporada-1/ep-04-marcas-do-passado/img/': 'fundoarm fundorec salarec',
  'temporada-1/ep-05-caca-ao-fantasma/img/': 'cabecas17 cima17 fundorua gesto17 lado17 ladodet percurso percurso2 perfil poente queda sapato telhados',
  'temporada-1/ep-06-o-preco-da-informacao/img/': 'fundonoite lut_des lut_man lut_mar lut_ver luva6 mascara6 punho6 rua6 sala6 sapato6',
  'temporada-1/ep-07-o-outro-lado-da-moeda/img/': 'fundoreun homens7 lut_beb mesa7 reun7',
  'temporada-1/ep-08-uma-nova-aparencia/img/': 'barb8 fundobarb fundodia maquina8 tesoura8',
  'temporada-1/ep-09-o-projeto-de-eliminacao/img/': 'adm9 fundoarq9 fundoilha9 fundomar9 fundopraca galp9 ilha9 ilha9g ilha9h',
  'temporada-1/ep-10-o-cao-de-caca/img/': 'ap10 bustos10 bustos10r foto10a foto10b fundoap10 fundovia10 homens10 homens10b via10',
  'temporada-1/ep-11-samurai/img/': 'agua11 cabine11 cach11 ceu11 corte11 costas11 fundocach11 fundorua11 fundotopo janela11 jato11 lut_impx monte11a monte11b monte11c nuvem11 poltrona11 rua11 topo11',
  'temporada-1/ep-12-lealdade-e-traicao/img/': 'adm12 carga12 dep12 estrada12 lut_lid12 mala12 sede12a sede12b',
  'temporada-1/ep-13-o-terceiro-cao/img/': 'bustos13 bustos13r casa13 deleg13 fundocasa13 fundodel13 fundoint13 fundoquin13 fundosag13 gente13 interr13 lut_l13 objetos13 palma13 punhos13 saguao13',
  'temporada-2/ep-01-introducao/img/': 'armas14 bustosdan bustosdanr cabine14 carlado14 costas14 escrit14 fachadas14 fundoesc14 fundoporto14 fundosala14 gente14 mesa14 mirante14 painel14 porto14 sala14 volante14 xicara14',
  'temporada-2/ep-02-quem-e-daniel/img/': 'avenida15 bustos15 bustos15r carlado15 carta15 cela15 esgoto15 fundoesg15 fundolav15 fundomanha15 fundopraca15 fundopris15 fundorua15 gente15 gente15b objetos15 praca15 prisao15 prisao15g rua15d rua15n',
  'temporada-2/ep-03-a-chegada-a-prisao/img/': '17-andando16 17-basquete-ataque16 17-basquete-defesa16 17-borda16 17-bracos16 17-chute16 17-correndo16 17-defesa16 17-escalando16 17-esquiva16 17-nadando16 17-no_barco16 17-observando_relogio16 17-parado16 17-pausa16 17-pernas16 17-pulando16 17-reacao16 17-saindo_da_agua16 17-treino16 17-vigia16 agentes-treino16 aro-treino16 barco16 bola16 cais16 espuma-016 espuma-116 espuma-216 espuma-316 guarda-andando16 guarda-combate16 guarda-correndo16 guarda-inconsciente16 guarda-nocaute16 guarda-parado16 guarda-reacao16 guarda-surpresa16 instrutor-treino16 janela-da-muralha16 mesa-de-perto16 moveis16 muralha16 ondas16 pessoa-17-uniformizado16 pessoa-bento16 pessoa-dario16 pessoa-dr-edgar16 pessoa-ines16 pessoa-ivo16 pessoa-lidia16 pessoa-nilo16 pessoa-omar16 pessoa-ramos16 pessoa-rui16 pessoa-vicente16 predio16 presidiario-basquete-ataque16 presidiario-basquete-defesa16 presidiario16 prisao-do-mar16 relogio16 terraco16 treino-futebol16 treino-piscina16 treino-quadra16 treino-tenis16'
}, PASTA = {};
for (const d in PASTAS) for (const n of PASTAS[d].split(' ')) PASTA[n] = d;
