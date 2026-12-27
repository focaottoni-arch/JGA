// A direção da temporada 2: três faixas (-1, 0, 1) e distâncias em metros. O carro do 17 fica a PISTA14.eu metros da câmera.
const PISTA14 = { eu: 6, faixa: 2.5, longe: 100, dura: 75, foco: 300, alt: 2.4, hor: 92, casa: 5.7 };
function novaDirecao14() {
  return { faixa: 0, x: 0, carros: [], tempo: 0, proximo: 1.4, pontos: 0, viagem: 0, vel: 24, lentidao: 0, aviso: 0, frase: '', batidas: 0, ultrapassagens: 0, raspao: 0, treme: 0, fim: 0, sai: 0, acabou: 0, eu: PISTA14.eu, fag: [] };
}
function faixa14(p, lado) {
  if (p.fim) return; const f = Math.max(-1, Math.min(1, p.faixa + lado)); if (f === p.faixa) return;
  for (const c of p.carros) if (c.faixa === p.faixa && !c.ok && c.d > 7 && c.d < 17) c.raspa = 1;  // desviou em cima da hora
  p.faixa = f;
}
function passoDirecao14(p, dt, sorte = Math.random) {  // devolve 'bate', 'raspa' ou ''
  let r = ''; p.tempo += dt; p.aviso = Math.max(0, p.aviso - dt); p.lentidao = Math.max(0, p.lentidao - dt); p.treme = Math.max(0, p.treme - dt * 2.4);
  const quer = (24 + Math.min(11, p.tempo * .2)) * (p.lentidao ? .55 : 1); p.vel += (quer - p.vel) * Math.min(1, dt * (p.lentidao ? 9 : 1.6)); p.viagem += p.vel * dt; if (!p.fim) p.pontos += p.vel * dt * .42;
  p.x += (p.faixa - p.x) * Math.min(1, dt * 7.5);
  if (p.tempo >= PISTA14.dura) p.fim += dt; else if ((p.proximo -= dt * (p.lentidao ? .5 : 1)) <= 0) {
    const livre = Math.floor(sorte() * 3) - 1, dupla = p.tempo > 14 && sorte() < Math.min(.55, p.tempo / 90);
    for (const f of dupla ? [-1, 0, 1].filter(k => k !== livre) : [livre]) p.carros.push({ faixa: f, d: PISTA14.longe, v: 9.4 + sorte() * .8, cor: 1 + Math.floor(sorte() * 5) });
    p.proximo = 1.22 - Math.min(.3, p.tempo * .005) + sorte() * .42;
  }
  for (const c of p.carros) {
    c.d -= (p.vel - c.v) * dt; if (c.lado) { c.faixa += c.lado * dt * 2.6 * cl(1.75 - Math.abs(c.faixa), 0, 1); c.gira = c.lado * Math.min(.16, Math.abs(c.gira || 0) + dt * .5); }  // o carro batido escapa para o lado
    if (c.ok) continue;
    if (Math.abs(c.d - PISTA14.eu) < 2.3 && Math.abs(c.faixa - p.x) < .56) {
      c.ok = 1; c.v = p.vel * .55 + 1; c.d += 1.6; c.lado = c.faixa || (p.x > 0 ? -1 : p.x < 0 ? 1 : p.carros.some(o => o !== c && o.faixa === 1 && o.d < 20) ? -1 : 1); if (p.lentidao) continue; p.batidas++; p.pontos = Math.max(0, p.pontos - 90); p.lentidao = 1.2; p.treme = 1; p.aviso = 1.1; p.frase = 'COLISÃO  −90'; r = 'bate';
      for (let i = 0; i < 16; i++) p.fag.push({ x: (sorte() - .5) * 60, y: -20 - sorte() * 26, vx: (sorte() - .5) * 190, vy: -40 - sorte() * 110, t: .35 + sorte() * .4 });
    } else if (c.d < PISTA14.eu - 2.3) { c.ok = 1; p.ultrapassagens++; p.pontos += 35; if (c.raspa) { p.raspao++; p.pontos += 40; p.aviso = .9; p.frase = 'POR POUCO  +40'; r = r || 'raspa'; } }
  }
  p.carros = p.carros.filter(c => c.d > 1.6); p.fag = p.fag.filter(f => (f.t -= dt) > 0); for (const f of p.fag) { f.x += f.vx * dt; f.y += f.vy * dt; f.vy += 330 * dt; }
  if (p.fim > 1 && (p.fim > 4.5 || !p.carros.some(c => c.d > 5))) { p.faixa = 0; p.sai += dt; p.eu = PISTA14.eu + 110 * Math.min(1, p.sai / 4.2) ** 2.2; if (p.sai > 4.2) p.acabou = 1; }  // some na cidade
  return r;
}
