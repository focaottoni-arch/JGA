// EP 03 · Capítulo 5: Um contra um
function* umContraUm() {
  ringue(0); Som.musica('careca'); corta(1500, 262, 1.2); J(1440, 270, 2); const b = poe(L, 'careca', 1560, 262); b.dir = 3; b.piso = b.max * .75; b.cd = 1; yield apresenta('HOMEM CARECA', 'UM CONTRA UM'); yield* lutaCareca(['Ele defende e desvia. Varie SOCO e CHUTE!', 'Quando ele levantar a guarda, termine o combo para abrir', 'Ficou vermelho? ESQUIVA! Depois ele fica aberto', 'Se ele parar para provocar, aproveite']); ROT.semPular = 0; yield .25;
}
