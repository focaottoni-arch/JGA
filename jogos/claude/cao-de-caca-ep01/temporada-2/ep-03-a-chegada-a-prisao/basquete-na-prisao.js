// A partida jogável: desenho dos jogadores e da bola, placar, medidor e botões. As regras vêm de basquete-regras.js.
SPRITES16.inst16.parado = SPRITES16.inst16.drible;
SPRITES16.q16.parado = SPRITES16.q16.segura;
const FOLHAS_X1 = ['17-basquete-ataque16', '17-basquete-defesa16', 'presidiario-basquete-ataque16', 'presidiario-basquete-defesa16', 'presidiario16', 'bola16'];

// Quadro da ação de cada jogador. Devolve [ação, quadro com fração].
function poseBasquete16(Q, p) {
  const com = Q.dono === p.q, v = Math.hypot(p.vx || 0, p.vy || 0), t = p.t;
  const S16 = SPRITES16[p.q === 'a' ? 'q16' : 'preso16'], tot = a => S16[a][1];
  const uma = (a, dur) => [a, Math.min(tot(a) - .01, t / dur * tot(a))], gira = (a, fps) => [a, (Q.tempo * fps) % tot(a)];
  if (p.ac === 'finta') {
    const [a, k] = uma(p.finta, .44);
    return [a, p.maoAntes < 0 && a !== 'giro' ? tot(a) - 1 - Math.min(tot(a) - 1, k) : k];   // da esquerda para a direita, a mesma troca de trás para a frente
  }
  if (p.ac === 'arma') return ['arremesso', Math.min(4.9, p.barra * 5.4)];
  if (p.ac === 'solta') return ['arremesso', Math.min(7.9, 5 + t / .4 * 3)];
  if (p.ac === 'bandeja') return ['bandeja', Math.min(7.9, t < .49 ? t / .49 * 5 : 5 + (t - .49) / .35 * 3)];
  if (p.ac === 'enterrada') return ['enterrada', t < .16 ? t / .16 : t < .56 ? 1 + (t - .16) / .4 * 4 : t < .92 ? Math.min(7.9, 5 + (t - .56) / .36 * 3) : 8];
  if (p.ac === 'bloqueio') return ['bloqueio', Math.min(7.9, t / .66 * 8)];
  if (p.ac === 'roubo') return uma('roubo', .42);
  if (p.ac === 'festa') return gira('comemora', 9);
  if (p.ac === 'triste') return uma('derrota', .9);
  if (p.ac === 'passe') return ['passe', cl((Q.t - .3) / .55, 0, 1) * 6.9];
  if (com) { const e = p.mao < 0 ? 'E' : ''; return v > 14 ? gira('corrida' + e, 7 + v * .06) : gira('drible' + e, 13); }
  if (v < 10) return gira('guarda', 5);
  return p.corre ? gira('corre', 12) : gira('desloca', 9);
}

const dir16 = (x, y) => (Math.abs(x) > Math.abs(y) * .9 ? (x > 0 ? 2 : 3) : y > 0 ? 0 : 1);

// Lugar da bola na mão, com passagem suave entre os quadros.
function bolaNaMao16(e, acao, dir, k) {
  const l = BOLA_NA_MAO16[e][acao]?.[dir];
  if (!l || Math.floor(k) >= l.length) return null;
  const i = Math.floor(k), a = l[i], b = l[i + 1] || (/drible|corrida|segura/.test(acao) ? l[0] : a), f = k - i;
  return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2]];
}

// Bola parada debaixo do braço, para as conversas.
function bolaNoBraco16(a) {
  const s = a.d === 2 ? -1 : 1;
  return [a.y + .3, (g, ox) => { if (!a.oculto && cena.at.includes(a) && a.bolaNoBraco) pintaBola16(g, a.x + s * 8 - ox, a.y - 24, 0); }];
}

function pintaBola16(g, x, y, giro, grande = 0) {
  const im = IMG.bola16, q = ((Math.floor(giro) % 4) + 4) % 4;
  if (grande) g.drawImage(im, q * 25, 11, 25, 25, Math.round(x - 12.5 * grande), Math.round(y - 12.5 * grande), 25 * grande, 25 * grande);
  else g.drawImage(im, q * 11, 0, 11, 11, Math.round(x) - 5, Math.round(y) - 5, 11, 11);
}

// Coloca a partida no cenário do pátio. Devolve o desenho, que a cutscene final também usa.
function palcoBasquete16(amb) {
  const p17 = ator('q16', 0, 0, 1, { an: 'guarda:0' }), preso = ator('preso16', 0, 0, 0, { an: 'guarda:0' });
  const P = { p17, preso, bola: { x: 804, y: 760, z: 5, giro: 0, ver: 1 }, rede: 0, tabela: PREDIO16.moveis.find(m => m[6] === 'tabela') };
  P.item = [0, (g, ox) => { if (P.bola.ver) pintaBola16(g, P.bola.x - ox, P.bola.y - P.bola.z, P.bola.giro); }];
  P.sombra = [0, (g, ox) => { if (P.bola.ver) sombra(g, P.bola.x - ox, P.bola.y, P.bola.z > 40 ? 4 : 6); }];
  cena.mais.push(P.sombra, P.item);
  P.fecha = () => { cena.mais = cena.mais?.filter(m => m !== P.item && m !== P.sombra); cena.at = cena.at.filter(a => a !== p17 && a !== preso); P.tabela[5] = 0; };
  P.anima = dt => { P.rede = Math.max(0, P.rede - dt); P.tabela[5] = P.rede <= 0 ? 0 : (P.forte ? [6, 5, 4, 3, 2, 1] : [3, 2, 1])[Math.min(P.forte ? 5 : 2, Math.floor(P.rede * (P.forte ? 6 : 7)))]; };
  P.balanca = forte => { P.forte = forte; P.rede = forte ? .95 : .42; };
  // Uma pose com a bola na mão, para as cenas.
  P.com = (a, acao, k, giro = 0) => {
    a.an = acao + ':' + Math.floor(k);
    const m = bolaNaMao16(a.e, acao, a.d, k);
    if (m) { Object.assign(P.bola, { x: a.x + m[0], y: a.y, z: a.z + m[1], giro, ver: 1 }); P.item[0] = a.y + (m[2] ? .4 : -.4); P.sombra[0] = a.y - 2; }
    return m;
  };
  return P;
}

function sincroniza16(P, Q) {
  for (const [a, p] of [[P.p17, Q.a], [P.preso, Q.b]]) {
    [a.x, a.y] = telaQuadra16(p.x, p.y);
    a.z = p.z;
    a.d = p.ac === 'festa' || p.ac === 'triste' ? 0 : dir16(p.ux, p.uy);
    const [acao, k] = poseBasquete16(Q, p);
    a.an = acao + ':' + Math.floor(k);
    if (Q.dono === p.q) {
      const m = bolaNaMao16(a.e, acao, a.d, k);
      if (m) {
        const alt = a.z + m[1];
        if (acao.startsWith('drible') || acao.startsWith('corrida')) { if (P.alt > 5.4 && alt <= 5.4) som('quica16', .8); }
        P.alt = alt;
        Object.assign(P.bola, { x: a.x + m[0], y: a.y, z: alt, giro: Q.tempo * 7 });
        P.item[0] = a.y + (m[2] ? .4 : -.4);
        P.sombra[0] = a.y - 2;
      }
    }
  }
  if (!Q.dono) {
    const b = Q.bola, [x, y] = telaQuadra16(b.x, b.y);
    Object.assign(P.bola, { x, y, z: b.z, giro: b.giro });
    // Dentro do aro a bola passa por trás da rede.
    P.item[0] = b.rede > 0 || (b.contou && b.z > 30) ? 712 : b.y < QUADRA16.tabY ? 700 : Math.max(715, y);
    P.sombra[0] = y - 30;
  }
}

function placarBasquete16(Q) {
  const w = Math.min(246, VW / 2 - 78), x = 12;
  caixa(x, 6, w, 36, '#202b31', { a: .95 });
  const cx0 = x + w / 2 - 26;
  txt('17', cx0 - 48, 24, { t: 21, a: 'center', c: '#d7e6ea' });
  txt(Q.placar.a, cx0 - 18, 24, { t: 30, a: 'center', c: '#fff4d2' });
  txt('×', cx0, 25, { t: 18, a: 'center', c: '#8c98a0' });
  txt(Q.placar.b, cx0 + 18, 24, { t: 30, a: 'center', c: '#fff4d2' });
  txt('PRESIDIÁRIO', cx0 + 34, 24, { t: 17, c: '#e0b48c', w: w / 2 - 14 });
  const px = Q.posse === 'a' ? cx0 - 48 : cx0 + 34 + Math.min(w / 2 - 14, larg('PRESIDIÁRIO', 17)) / 2;   // de quem é a bola
  ret16(px - 11, 36, 22, 3, '#e08a48');
  txt('ATÉ 7', x + 4, 51, { t: 14, c: '#9fb0b8' });
  // fôlego
  barra(x + 44, 48, 96, 6, Q.a.folego / 100, Q.a.cansou ? '#c0573e' : '#86b89c');
  txt('FÔLEGO', x + 146, 51, { t: 14, c: '#9fb0b8' });
}

function medidor16(Q, P) {
  const p = Q.a;
  if (p.ac !== 'arma' && !(Q.nota && Q.nota.t > 0)) return;
  const [sx, sy] = naTela(P.p17.x, P.p17.y - 62), x = cl(sx + 40, 40, VW - 40), y = cl(sy, 62, VH - 120), h = 86;
  const j = p.ac === 'arma' ? (Q.jan = janela16(Q, p)) : Q.jan || .15, v = p.ac === 'arma' ? p.barra : Q.nota.v;
  caixa(x - 8, y - 4, 17, h + 8, '#141c26', { a: .93 });
  ret16(x - 4, y, 9, h, '#2b3946');
  const py = q => y + h * (1 - q / 1.1);
  ret16(x - 4, py(IDEAL_X1 + j / 2), 9, h * j / 1.1, '#5fae7c');
  ret16(x - 4, py(IDEAL_X1) - 1, 9, 2, '#d6f2cf');
  ret16(x - 7, py(cl(v, 0, 1.1)) - 1, 15, 3, '#fff4d2');
  if (Q.nota && Q.nota.t > 0 && Q.nota.s) txt(Q.nota.s, x + 1, y - 14, { t: 18, a: 'center', c: Q.nota.fora ? '#f0a184' : '#b6ecc0' });
}

function pausa16() {
  const p = area(VW - 48, 4, 44, 40, () => { PAUSA = 'pausa'; salva(); som('menu'); }, 'pausa16');
  caixa(VW - 44, 8, 34, 32, '#3c3848', { press: p ? 2 : 0 });
  ret16(VW - 33, 16, 4, 14, '#fff');
  ret16(VW - 25, 16, 4, 14, '#fff');
}

function botoesBasquete16(Q, ant) {
  const X = VW - 62, Y = VH - 62, ataque = Q.posse === 'a', c = {};
  direcional();
  if (ataque) {
    c.arremesso = botaoG(X, Y, 42, 'ARREMESSO', 'bqArremesso', { c: '#7c4824', segura: 1 });
    c.drible = botaoG(X - 88, Y + 18, 32, 'DRIBLE', 'bqDrible', { c: '#2c4c64', segura: 1 });
    c.correr = botaoG(X - 66, Y - 62, 31, 'CORRER', 'bqCorrer', { c: '#3f5a4a', segura: 1 });
    if (Q.dono === 'a' && podeEnterrar16(Q.a)) c.enterrada = botaoG(X + 6, Y - 90, 34, 'ENTERRAR', 'bqEnterrada', { c: '#9c2c40', segura: 1 });
  } else {
    c.roubar = botaoG(X, Y, 42, 'ROUBAR', 'bqRoubar', { c: '#7c2434', segura: 1 });
    c.bloquear = botaoG(X - 88, Y + 18, 32, 'BLOQUEAR', 'bqBloquear', { c: '#2c4c64', segura: 1 });
    c.marcar = botaoG(X - 66, Y - 62, 31, 'MARCAR', 'bqMarcar', { c: '#4c4c64', segura: 1 });
    c.correr = botaoG(X + 8, Y - 88, 29, 'CORRER', 'bqCorrer', { c: '#3f5a4a', segura: 1 });
  }
  // Os toques valem uma vez; arremesso, corrida e marcação valem enquanto o dedo estiver na tela.
  const novo = k => !!c[k] && !ant[k];
  const cmd = { arremesso: !!c.arremesso, arremessar: novo('arremesso'), correr: !!c.correr, marcar: !!c.marcar, drible: novo('drible'), enterrada: novo('enterrada'), roubar: novo('roubar'), bloquear: novo('bloquear') };
  Object.assign(ant, { arremesso: 0, drible: 0, enterrada: 0, roubar: 0, bloquear: 0 }, c);
  return cmd;
}

// Tarefa jogável. Termina quando alguém chega a sete ou quando a cesta decisiva do 17 está garantida.
function partida16(amb, quadra) {
  const P = palcoBasquete16(amb), Q = novaPartida16(quadra, S.op.dif), ant = {}, AVISO = { s: '', t: 0, c: '#fff4d2' };
  const pendente = {};
  const avisa = (s, t = 1.1, c = '#fff4d2') => Object.assign(AVISO, { s, t, c });
  const guarda = () => { quadra.a = Q.placar.a; quadra.b = Q.placar.b; salva(); };
  ALTURA_MUNDO = 270;
  medir();
  corta(QUADRA16.cx, 767, 1);
  amb.fixo = 1;
  let vez = Q.posse, aviso1 = 0;
  const trata = e => {
    const [k, q, x, f] = e;
    if (k === 'saida') { vez = q; avisa(q === 'a' ? 'SUA BOLA' : 'BOLA DELE', 1.3, q === 'a' ? '#cfe6ea' : '#e8bd96'); quadra.posse = q; }
    else if (k === 'vivo') { som('passeBola16'); if (q === 'a' && !quadra.dica1) { quadra.dica1 = 1; dica('Segure ARREMESSO e solte na faixa verde', 4); } if (q === 'b' && !quadra.dica2) { quadra.dica2 = 1; dica('Segure MARCAR para fechar o caminho. Pule na hora que ele soltar a bola', 4.5); } }
    else if (k === 'finta') { som('tenis16'); poeira(...(q === 'a' ? [P.p17.x, P.p17.y] : [P.preso.x, P.preso.y]), 3); }
    else if (k === 'quebrou') { som('tenis16', 1.3); fx('num', { x: P.preso.x, y: P.preso.y, z: 56, d: .7, s: 'FICOU PARA TRÁS', c: '#cfe6ea', t2: 17 }); }
    else if (k === 'salto') { som('tenis16'); }
    else if (k === 'bote') som('tenis16', .7);
    else if (k === 'solta') { som('arremesso16'); if (q === 'a') Q.nota = { s: x, t: .75, fora: f > 0, v: Q.a.barra }; }
    else if (k === 'aro') som('aro16'); else if (k === 'tabela') som('tabela16'); else if (k === 'chao') som('quica16', .7);
    else if (k === 'toco') { som('tapa16'); avisa(q === 'a' ? 'BLOQUEOU!' : 'BLOQUEADO', .9); treme(2, .12); }
    else if (k === 'roubo') { som('tapa16'); avisa(q === 'a' ? 'ROUBOU A BOLA!' : 'PERDEU A BOLA', 1.2); }
    else if (k === 'rebote') { som('passeBola16'); if (Q.dono) avisa('REBOTE', .7); else avisa(q === 'a' ? 'REBOTE SEU' : 'REBOTE DELE', 1.2); }
    else if (k === 'cesta') { som('rede16'); P.balanca(0); avisa((q === 'a' ? '17' : 'PRESIDIÁRIO') + '  +' + x, 1.3, q === 'a' ? '#cfe6ea' : '#e8bd96'); guarda(); }
    else if (k === 'enterrada') { som('enterrada16'); P.balanca(1); treme(3, .2); }
    else if (k === 'semFolego' && q === 'a') dica('Sem fôlego para o drible', 1.2);
  };
  const tarefa = jogando(dt => {
    MODO = 'basquete16';
    animaInterior16(amb, dt);
    const cmd = { dx: C.dx, dy: C.dy, ...pendente };
    for (const k of ['arremessar', 'drible', 'enterrada', 'roubar', 'bloquear']) pendente[k] = 0;
    let falta = Math.min(dt, .05);
    while (falta > 1e-4) {   // passo curto e fixo: a física não muda com a velocidade do aparelho
      const h = Math.min(1 / 60, falta);
      falta -= h;
      passoPartida16(Q, cmd, h);
      for (const k of ['arremessar', 'drible', 'enterrada', 'roubar', 'bloquear']) cmd[k] = 0;
    }
    for (const e of Q.ev.splice(0)) trata(e);
    sincroniza16(P, Q);
    P.anima(dt);
    if (Q.nota) Q.nota.t -= dt;
    AVISO.t -= dt;
    // A câmera fica parada na quadra e só acompanha de leve, para nada importante sair da tela.
    cam(QUADRA16.cx + (P.bola.x - QUADRA16.cx) * .22, 767, 1, 3);
    amb.foco = { x: QUADRA16.cx, y: 800 };
    if (Q.placar.a >= QUADRA16.alvo - 2 && !tarefa.pediu) { tarefa.pediu = 1; FOLHAS_DECISIVA.forEach(abreImg); }   // as cenas decisivas já ficam prontas
    if (Q.fase === 'final') { tarefa.r = 'final'; guarda(); return 1; }
    if (Q.fase === 'fim') { tarefa.r = Q.placar.a > Q.placar.b ? 'a' : 'b'; return 1; }
  });
  cena.frente = () => {
    if (MODO !== 'basquete16') return;
    placarBasquete16(Q);
    medidor16(Q, P);
    if (AVISO.t > 0) txt(AVISO.s, VW / 2, VH - (Entrada.toque() ? 64 : 88), { t: 27, a: 'center', c: AVISO.c });
    Object.assign(pendente, ((c, p) => { for (const k of ['arremessar', 'drible', 'enterrada', 'roubar', 'bloquear']) c[k] = c[k] || p[k]; return c; })(botoesBasquete16(Q, ant), pendente));
    pausa16();
  };
  tarefa.Q = Q;
  tarefa.P = P;
  return tarefa;
}
