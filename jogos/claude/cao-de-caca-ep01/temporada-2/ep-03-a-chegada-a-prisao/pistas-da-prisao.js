// Quatro atividades de investigação, cada uma com um jeito próprio. A quinta pista vem da quadra (basquete-cenas.js).
// Todas podem ser largadas e tentadas de novo; errar não fecha nada.

function moldura16(titulo, ajuda, sai) {
  cx.fillStyle = 'rgba(8,9,15,.86)';
  cx.fillRect(0, 0, VW, VH);
  txt(titulo, 18, 62, { t: 23, c: '#f2e6c4' });
  txt(ajuda, 18, 82, { t: 16, c: '#b4c2ba', w: VW - 150 });
  bot(VW - 112, 52, 98, 32, 'DEIXAR', sai, { t: 19, id: 'deixaPista' });
  pausa16();
}
// Parte jogável de uma pista: pinta por cima do cenário e termina quando `fim()` devolve algo.
function atividade16(amb, pinta, pronto) {
  const q = jogando(dt => { MODO = 'pista16'; animaInterior16(amb, dt); return pronto() ? 1 : 0; });
  q.ini = () => { cena.frente = pinta; };
  return q;
}

// 1. Conversa: Ivo só conta para quem dá um motivo que faça sentido.
function* conversaIvo16(amb, busca, a) {
  const I = (t, op) => falaInterior16(amb, a, t, op), E = t => falaInterior16(amb, { e: 'u16' }, t);
  const r = yield I('Se veio pela colher, ela já estava torta.', ['Procuro o Dr. Edgar', 'Que caldo é esse?']);
  if (r === 1) {
    yield E('Que caldo é esse?');
    yield I('Do tipo que ninguém pergunta. Fala logo o que você quer.');
  }
  yield E('Estou procurando o Dr. Edgar.');
  const m = yield I('E pra que um guarda quer saber dele?', ['Achei um livro que é dele', 'Não é da sua conta', 'Só responde']);
  if (m !== 0) {
    yield E(m === 1 ? 'Não é da sua conta.' : 'Só responde.');
    yield I('Então o que eu vi também não é da sua. Bom apetite pra você.');
    return false;
  }
  yield E('Achei um livro que é dele. Quero devolver.');
  yield I('O Edgar saiu apressado. Um caderno verde debaixo do braço, como sempre.');
  yield E('Ele anda sempre com esse caderno?');
  yield I('Nem pra comer ele solta. Senta, escreve, fecha e vai embora.');
  return true;
}

// 2. Ambiente: examinar a mesa. Três marcas contam que alguém a usou agora há pouco.
const COISAS_MESA16 = [
  { id: 'caneca', r: [58, 54, 54, 54], serve: 1, texto: 'Ainda está morna. Quem bebeu isso saiu faz pouco tempo.' },
  { id: 'marca', r: [116, 82, 70, 50], serve: 1, texto: 'Poeira em volta, madeira limpa no meio. O tamanho é de um caderno.' },
  { id: 'pano', r: [200, 94, 60, 44], serve: 1, texto: 'Um pano de limpar lente. Quem senta aqui usa óculos.' },
  { id: 'livro', r: [20, 124, 80, 48], texto: 'Um atlas de marés da biblioteca. Qualquer um pode ter deixado aqui.' },
  { id: 'luz', r: [222, 0, 58, 60], texto: 'A luminária fica virada para baixo, para a luz não bater no rosto.' },
  { id: 'papel', r: [276, 80, 36, 46], texto: 'Uma lista de livros atrasados. Nada sobre o Edgar.' },
];
function* examinaMesa16(amb) {
  const vistas = new Set();
  let nota = 'Toque no que chamar atenção.', sai = 0, brilha = '', tb = 0;
  amb.extras = ['mesa-de-perto16'];
  amb.espera = 0;
  const falta = () => COISAS_MESA16.filter(c => c.serve && !vistas.has(c.id)).length;
  let espera16 = 0;
  yield atividade16(amb, dt => {
    moldura16('A MESA DO FUNDO', 'Descubra quem usa este lugar. Sinais: ' + (3 - falta()) + '/3', () => { sai = 1; });
    const h = 212, w = h * 320 / 180, k = w / 320, x = (VW - w) / 2, y = 90;
    cx.imageSmoothingEnabled = false;
    ret16(x - 3, y - 3, w + 6, h + 6, '#0c0a12');
    cx.drawImage(IMG['mesa-de-perto16'], x, y, w, h);
    tb -= dt;
    for (const c of COISAS_MESA16) {
      const [a, b, l, m] = c.r, X = x + a * k, Y = y + b * k;
      const ap = area(X, Y, l * k, m * k, () => { nota = c.texto; vistas.add(c.id); brilha = c.id; tb = .5; som(c.serve ? 'ok' : 'paginaInterna16'); }, 'mesa-' + c.id);
      if (ap || vistas.has(c.id) || (brilha === c.id && tb > 0)) {
        cx.strokeStyle = c.serve ? '#ffe09a' : '#93a0a8'; cx.lineWidth = 2; const q = 9;
        for (const [u, v, su, sv] of [[X, Y, 1, 1], [X + l * k, Y, -1, 1], [X, Y + m * k, 1, -1], [X + l * k, Y + m * k, -1, -1]]) { cx.beginPath(); cx.moveTo(u + su * q, v); cx.lineTo(u, v); cx.lineTo(u, v + sv * q); cx.stroke(); }
      }
    }
    caixa(VW / 2 - 260, 310, 520, 34, '#1c2529');
    txt(nota, VW / 2, 326, { t: 19, a: 'center', c: '#efe8d0', w: 500 });
    if (!falta()) espera16 += dt;
  }, () => sai || espera16 > 1.9);
  cena.frente = null;
  MODO = 'cut';
  amb.extras = [];
  if (falta()) return false;
  yield falaInterior16(amb, { e: 'u16' }, 'Óculos, caderno e uma caneca morna. Ele senta aqui e volta para cá.');
  return true;
}

// 3. Quebra-cabeça: o bilhete rasgado em seis pedaços.
const BILHETE16 = { w: 288, h: 156, cols: 3, lins: 2, texto: ['deixei o caderno', 'verde na mesa', 'do fundo'] };
function pedacosBilhete16() {
  const { w, h, cols, lins, texto } = BILHETE16, k = 2, folha = document.createElement('canvas');
  folha.width = w * k; folha.height = h * k;
  const g = folha.getContext('2d');
  g.scale(k, k);
  g.fillStyle = '#d8caa2'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 260; i++) { g.fillStyle = i % 2 ? '#cbbb91' : '#e4d8b4'; g.fillRect((i * 97) % w, (i * 53) % h, 3 + i % 5, 1); }
  g.fillStyle = '#a9b4b8'; for (let y = 34; y < h; y += 22) g.fillRect(8, y, w - 16, 1);
  g.fillStyle = 'rgba(120,90,60,.28)'; g.beginPath(); g.ellipse(238, 124, 24, 17, 0, 0, 7); g.fill();
  g.fillStyle = '#2b3550'; g.font = '34px "Jersey 10", sans-serif'; g.textBaseline = 'alphabetic';
  texto.forEach((l, i) => g.fillText(l, 20 + i * 12, 46 + i * 44));
  // Cortes irregulares, os mesmos dos dois lados de cada rasgo.
  const rasgo = (n, s) => Array.from({ length: 9 }, (_, i) => [i / 8, i % 8 ? Math.sin(i * 2.7 + s * 3.1) * 7 + Math.cos(i * 5.3 + s) * 3 : 0]);
  const V = [rasgo(8, 1), rasgo(8, 2)], H0 = [rasgo(8, 3), rasgo(8, 4), rasgo(8, 5)], pw = w / cols, ph = h / lins, o = [];
  for (let l = 0; l < lins; l++) for (let c = 0; c < cols; c++) {
    const pts = [], x0 = c * pw, y0 = l * ph;
    const hor = (y, borda, idx, vai) => { const q = borda ? [[0, 0], [1, 0]] : H0[idx]; (vai ? q : [...q].reverse()).forEach(([a, d]) => pts.push([x0 + a * pw, y + d])); };
    const ver = (x, borda, vai) => { const q = borda ? [[0, 0], [1, 0]] : V[x < pw * 1.5 ? 0 : 1].map(([a, d]) => [(a * h - y0) / ph, d]).filter(([a]) => a >= -.01 && a <= 1.01); (vai ? q : [...q].reverse()).forEach(([a, d]) => pts.push([x + d, y0 + a * ph])); };
    hor(y0, l === 0, c, 1); ver(x0 + pw, c === cols - 1, 1); hor(y0 + ph, l === lins - 1, c, 0); ver(x0, c === 0, 0);
    const m = 14, cv0 = document.createElement('canvas');
    cv0.width = (pw + m * 2) * k; cv0.height = (ph + m * 2) * k;
    const q = cv0.getContext('2d');
    q.scale(k, k); q.translate(m - x0, m - y0);
    q.beginPath(); pts.forEach(([a, b], i) => (i ? q.lineTo(a, b) : q.moveTo(a, b))); q.closePath();
    q.save(); q.clip(); q.drawImage(folha, 0, 0, w, h); q.restore();
    q.strokeStyle = '#f6eed6'; q.lineWidth = 1.4; q.stroke();
    o.push({ i: l * cols + c, cv: cv0, m, pw, ph });
  }
  return o;
}
function* montaBilhete16(amb) {
  const pecas = pedacosBilhete16(), ordem = [4, 0, 5, 2, 1, 3], casa = {};   // casa[lugar] = pedaço
  let mao = null, sai = 0, fim16 = 0, solto = null;
  const certo = () => pecas.every(p => casa[p.i] === p.i);
  yield falaInterior16(amb, { e: 'u16' }, 'Um bilhete rasgado, misturado com os livros devolvidos.');
  yield atividade16(amb, dt => {
    moldura16('BILHETE RASGADO', 'Leve cada pedaço para o lugar. Também dá para tocar no pedaço e depois no espaço.', () => { sai = 1; });
    const { w, h, cols, lins } = BILHETE16, pw = w / cols, ph = h / lins, x0 = Math.round(VW / 2 - w / 2 + Math.min(120, VW * .15)), y0 = 112;
    ret16(x0 - 5, y0 - 5, w + 10, h + 10, '#241d22');
    const lugar = i => [x0 + (i % cols) * pw, y0 + Math.floor(i / cols) * ph];
    const passoX = pw + 10, colX = Math.max(16, x0 - 24 - 2 * passoX);
    const banco = n => [colX + (n % 2) * passoX, 98 + Math.floor(n / 2) * 86];
    const dedo = [...DEDOS.values()].find(d => String(d.id).startsWith('frag'));
    for (let i = 0; i < 6; i++) {
      const [a, b] = lugar(i);
      ret16(a + 2, b + 2, pw - 4, ph - 4, '#322a30');
      area(a, b, pw, ph, () => { if (mao != null && !fim16) { poe(mao, i); mao = null; } }, 'vaga' + i);
    }
    const poe = (p, i) => { for (const k in casa) if (casa[k] === p) delete casa[k]; const antes16 = casa[i]; if (antes16 != null && antes16 !== p) delete casa[i]; casa[i] = p; som(i === p ? 'ok' : 'paginaInterna16'); };
    const pinta = (p, x, y, al = 1) => { cx.globalAlpha = al; cx.drawImage(pecas[p].cv, x - pecas[p].m, y - pecas[p].m, pw + 28, ph + 28); cx.globalAlpha = 1; };
    let arrasta = null;
    ordem.forEach((p, n) => {
      const vaga = Object.keys(casa).find(k => casa[k] === p), [a, b] = vaga != null ? lugar(+vaga) : banco(n);
      const preso16 = vaga != null && +vaga === p;
      const id = 'frag' + p;
      if (!preso16 && !fim16) area(a, b, pw, ph, () => { mao = mao === p ? null : p; som('paginaInterna16'); }, id);
      if (dedo?.id === id) { arrasta = [p, dedo.x - pw / 2, dedo.y - ph / 2, Math.hypot(dedo.x - dedo.x0, dedo.y - dedo.y0)]; }
      if (!(arrasta && arrasta[0] === p && arrasta[3] > 6)) { pinta(p, a, b - (mao === p ? 4 : 0)); if (mao === p) { cx.strokeStyle = '#ffe09a'; cx.lineWidth = 2; cx.strokeRect(a - 1, b - 5, pw + 2, ph + 2); } }
    });
    if (arrasta && arrasta[3] > 6) { pinta(...arrasta.slice(0, 3)); solto = [arrasta[0], dedo]; mao = null; }
    else if (solto && !dedo) {   // soltou o dedo: encaixa na vaga mais perto
      const [p, d0] = solto, x = d0.x - pw / 2, y = d0.y - ph / 2;   // última posição do dedo, mesmo se ela chegou junto com o soltar
      let m = null, dm = 46;
      for (let i = 0; i < 6; i++) { const [a, b] = lugar(i), d = Math.hypot(a - x, b - y); if (d < dm) { dm = d; m = i; } }
      if (m != null) poe(p, m);
      solto = null; mao = null;
    }
    if (certo()) { if (!fim16) som('memoria16'); fim16 += dt; }
  }, () => sai || fim16 > 1.6);
  cena.frente = null;
  MODO = 'cut';
  if (!certo()) return false;
  yield falaInterior16(amb, { e: 'u16' }, '“deixei o caderno verde na mesa do fundo”.');
  yield falaInterior16(amb, { e: 'u16' }, 'Quem escreveu rasgou depois. Não queria que qualquer um lesse.');
  return true;
}

// 4. Documentos: o nome borrou. Sobra cruzar o que já se sabe do Edgar com o que está escrito.
const FICHAS16 = [
  { n: '0388', setor: 'COZINHA', linhas: ['Óculos: sim', 'Objeto autorizado: avental', 'Saída: manhã'], erro: 'Usa óculos, mas o carimbo é da cozinha.' },
  { n: '0402', setor: 'BIBLIOTECA', linhas: ['Óculos: não', 'Objeto autorizado: caderno, capa preta', 'Saída: noite'], erro: 'Biblioteca, mas sem óculos. E o caderno é preto.' },
  { n: '0409', setor: 'ACADEMIA', linhas: ['Óculos: não', 'Objeto autorizado: toalha', 'Saída: tarde'], erro: 'Academia. Não é quem eu procuro.' },
  { n: '0417', setor: 'BIBLIOTECA', linhas: ['Óculos: sim', 'Objeto autorizado: caderno, capa verde', 'Saída: noite'], certo: 1 },
  { n: '0421', setor: 'BIBLIOTECA', linhas: ['Óculos: sim', 'Objeto autorizado: revistas', 'Saída: tarde'], erro: 'Biblioteca e óculos. Mas nada de caderno.' },
];
function* procuraFicha16(amb) {
  yield falaInterior16(amb, amb.gente.find(a => a.e === 'ines16') || null, 'O fichário pegou umidade e os nomes borraram. Se achar a do Edgar, me avisa.');
  let i = 0, sai = 0, nota = 'Os nomes sumiram. O resto ainda dá para ler.', vira = 0, achou = 0;
  yield atividade16(amb, dt => {
    moldura16('FICHAS DE CIRCULAÇÃO', 'O Edgar usa óculos, lê na biblioteca e não larga o caderno verde. Qual é a ficha dele?', () => { sai = 1; });
    vira = Math.max(0, vira - dt * 5);
    const w = 300, h = 174, x = VW / 2 - w / 2, y = 104, f = FICHAS16[i], s = Math.max(.04, Math.abs(1 - vira));
    for (let k = 3; k > 0; k--) ret16(x + k * 5, y - k * 5, w, h, ['#6d6552', '#7c735d', '#8b8168'][3 - k]);
    cx.save();
    cx.translate(VW / 2, 0); cx.scale(s, 1); cx.translate(-VW / 2, 0);
    ret16(x, y, w, h, '#d6c9a2');
    ret16(x, y, w, 24, '#8d5a4a');
    txt0('UNIDADE 7  ·  CIRCULAÇÃO', x + 12, y + 13, { t: 17, c: '#f4ead0', o: null });
    txt0('Nº ' + f.n, x + w - 12, y + 13, { t: 18, a: 'right', c: '#f4ead0', o: null });
    ret16(x + 14, y + 36, 62, 74, '#a99c7a'); ret16(x + 28, y + 48, 34, 30, '#7d7360'); ret16(x + 20, y + 82, 50, 28, '#7d7360');   // foto apagada
    txt0('Nome:', x + 90, y + 44, { t: 18, c: '#3a3038', o: null });
    for (let k = 0; k < 9; k++) ret16(x + 130 + k * 15, y + 37 + (k * 7) % 5, 17, 11, ['#5d6470', '#737a80', '#666d78'][k % 3]);   // borrão
    f.linhas.forEach((l, k) => txt0(l, x + 90, y + 68 + k * 20, { t: 18, c: '#3a3038', o: null, w: w - 100 }));
    cx.save(); cx.translate(x + w - 74, y + h - 30); cx.rotate(-.1); cx.strokeStyle = '#8a3038'; cx.lineWidth = 2; cx.strokeRect(-60, -13, 120, 26); txt0(f.setor, 0, 0, { t: 20, a: 'center', c: '#8a3038', o: null }); cx.restore();
    if (achou) { cx.save(); cx.translate(x + 60, y + h - 32); cx.rotate(.12); txt0('É ESTA', 0, 0, { t: 30, a: 'center', c: '#3c6a48', o: null }); cx.restore(); }
    cx.restore();
    const passa = d => { if (achou) return; i = (i + d + FICHAS16.length) % FICHAS16.length; vira = 1; som('paginaInterna16'); };
    bot(x - 70, y + 60, 54, 54, '<', () => passa(-1), { t: 30, id: 'fichaAntes' });
    bot(x + w + 16, y + 60, 54, 54, '>', () => passa(1), { t: 30, id: 'fichaDepois' });
    txt((i + 1) + '/' + FICHAS16.length, x + w + 43, y + 128, { t: 16, a: 'center', c: '#9fb0b0' });
    bot(VW / 2 - 90, 286, 180, 34, 'É ESTA', () => { if (achou) return; if (f.certo) { achou = .01; nota = 'Biblioteca, óculos e caderno de capa verde.'; som('ok'); } else { nota = f.erro; som('nao'); } }, { t: 21, c: '#7c4824', id: 'fichaEsta' });
    txt(nota, VW / 2, 336, { t: 18, a: 'center', c: '#efe8d0', w: VW - 60 });
    if (achou) achou += dt;
  }, () => sai || achou > 1.7);
  cena.frente = null;
  MODO = 'cut';
  if (!achou) return false;
  yield falaInterior16(amb, { e: 'u16' }, 'Ficha 0417. Saída à noite, sempre para a biblioteca.');
  return true;
}
const ATIVIDADES16 = { ivo: ['caderno', conversaIvo16], mesa: ['mesa', examinaMesa16], bilhete: ['bilhete', montaBilhete16], documentos: ['documentos', procuraFicha16], quadra: ['quadra', quadraDaPrisao16] };
