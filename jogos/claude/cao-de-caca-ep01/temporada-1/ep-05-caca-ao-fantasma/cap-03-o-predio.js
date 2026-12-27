// EP 05 · Capítulo 3: O prédio
// ---- CENA 02 · o prédio ----
function* oPredio() {
  Som.musica('caca'); HEROI = 'det'; cenario('escadaria', 200, 1040, 1); preto = 1; let F = ator('d17b', 110, 1090, 2); yield junto(abre(.3), vai(F, 196, 1080, 240)); F.z = 0; let z = 0; yield junto(vai(F, 262, 1050, 220), { p(dt) { z += dt / .4; F.z = 24 * Math.sin(Math.PI * Math.min(1, z)); return z >= 1; }, fim() { F.z = 0; } }); yield junto(vai(F, 325, 1000, 220), vai(ator('det', 60, 1092, 2), 110, 1080, 150)); cena.at = [F];
  const q = preparaCaca('escadaria', F); q.pol = ator('pol', 70, 1086, 2); q.i = 2; F.x = 325; F.y = 1000; q.i = 3; dica('Suba! Não o deixe sumir de vista.', 3.5); yield cacada(() => { L.j.x = 230; L.j.y = 140; }); som('porta'); yield some2(.25);
}
