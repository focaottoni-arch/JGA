// Temporada 2 · EP 01 · Capítulo 3: A preparação
function* preparo14() {
  const feito = {}, estado = { armario: 0, abriu: false }; Som.clima(.3); Som.musica('preparo12'); quarto14(feito, estado); const j = J(343, 215, 1); L.cam12 = c => { c.ax = j.x; c.ay = j.y - 58; c.az = 1.12; }; let acao = null, ativa = null, mostra = 0;
  j.desenha = (g, ox) => { sombra(g, j.x - ox, j.y, 10); boneco(g, feito.troca ? 'l14fantasma' : 'l14casa', j.dir, ativa || (j.mov > 8 ? passoP(j.an, 8) : 'id'), j.x - ox, j.y); return true; };
  cena.frente = () => { if (!mostra) lista14(feito, acao); }; ROT.semPular = 1; yield abre(.6); MODO = 'anda';
  yield jogando(dt => {
    if (mostra) { j.x = 106; j.y = 187; j.mov = 0; if ((mostra -= dt) <= 0) { mostra = 0; MODO = 'anda'; cena.tela = null; TJ = null; } return false; }
    if (acao) {
      const a = acao.alvo, k = Math.min(1, (acao.t += dt) / a.dur); j.x = acao.x; j.y = acao.y; j.dir = a.d; j.mov = 0; ativa = a.id + Math.min(4, Math.floor(k * 5)); if (a.id === 'troca') estado.armario = suave(Math.min(1, k * 1.7));
      if (k >= .57 && !feito[a.id] && a.id !== 'troca') { feito[a.id] = true; if (a.id === 'porta') estado.abriu = true; som(a.id === 'porta' ? 'porta' : 'metal', .82); }
      if (k < 1) return false; ativa = acao = null;
      if (a.id === 'troca') { feito.troca = true; estado.armario = 0; mostra = 3.4; MODO = 'cut'; som('tecido', .9); cena.tela = traje14(); return false; }
      if (a.id === 'porta') return true;
    }
    const alvos = ALVOS14.filter((a, i) => !feito[a.id] && (i === 0 || (feito.troca && (i < 4 || feito.direita && feito.esquerda && feito.katana)))), perto = alvos.find(a => Math.hypot(j.x - a.x, j.y - a.y) < 31), guia = perto || alvos[0]; cena.seta = guia && { x: guia.x, y: guia.y - 36 };
    cena.acao = perto ? { s: perto.s, f: () => { acao = { alvo: perto, x: j.x, y: j.y, t: 0 }; if (perto.id === 'troca') som('porta', .4); cena.acao = cena.seta = null; } } : null; if (!perto) C.ok = 0; return false;
  });
  MODO = 'cut'; cena.frente = null; cena.seta = cena.acao = null; const sai = jAtor(); sai.e = 'l14fantasma'; yield vai(sai, 602, 137, 68); yield some2(.5);
}
