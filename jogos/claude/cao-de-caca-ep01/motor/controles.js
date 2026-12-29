// Entrada: um lugar só para toque, controle físico, teclado e mouse.
// O jogo pede AÇÕES (soco, ok, bqDrible...). Quem sabe qual botão faz cada ação é este arquivo.
//   Entrada.passo(dt)   lê os aparelhos uma vez por quadro, no começo de quadro0
//   Entrada.segura(a)   a ação está apertada agora        Entrada.nova(a)   foi apertada neste quadro
//   Entrada.toque()     true quando os botões virtuais devem aparecer
// Controle físico chega por dois caminhos: Gamepad API do navegador e, no Android, a ponte de Principal.java (window.padNativo).
// Os dois viram o mesmo formato: 17 botões na ordem padrão da Gamepad API e 4 eixos.

// ---- ações e perfis ----
// Códigos: b0..b16 botões do controle · a0- a0+ a1- ... eixos · KeyW, Space... teclado · m0 m1 m2 mouse.
// Botões: 0 X/A · 1 círculo/B · 2 quadrado/X · 3 triângulo/Y · 4 L1 · 5 R1 · 6 L2 · 7 R2 · 8 Share/View · 9 Options/Menu · 10 L3 · 11 R3 · 12-15 direcional
// g separa ações que nunca valem ao mesmo tempo (ataque e defesa do basquete): podem dividir o mesmo botão.
const PERFIS = {
  geral: { nome: 'MOVIMENTO E GERAL', l: [
    ['cima', 'Andar para cima', ['b12'], ['KeyW', 'ArrowUp']], ['baixo', 'Andar para baixo', ['b13'], ['KeyS', 'ArrowDown']],
    ['esquerda', 'Andar para a esquerda', ['b14'], ['KeyA', 'ArrowLeft']], ['direita', 'Andar para a direita', ['b15'], ['KeyD', 'ArrowRight']],
    ['ok', 'Interagir', ['b2'], ['KeyE']], ['inventario', 'Investigação', ['b3'], ['Tab']],
    ['relogio', 'Ver o relógio', ['b4'], ['KeyR']], ['pular', 'Pular cena', ['b8'], ['KeyP']], ['pausa', 'Pausar', ['b9'], ['Escape']]] },
  luta: { nome: 'LUTA', l: [
    ['soco', 'Ataque principal', ['b7'], ['m0', 'KeyJ']], ['chute', 'Ataque secundário', ['b6'], ['m2', 'KeyK']],
    ['esq', 'Esquiva', ['b1'], ['ControlLeft', 'Space', 'KeyL']], ['def', 'Defesa', ['b4'], ['KeyQ', 'KeyI']],
    ['foco', 'Foco (especial)', ['b3'], ['KeyF', 'KeyU']], ['tiro', 'Atirar', ['b5'], ['KeyH']]] },
  caca: { nome: 'PERSEGUIÇÃO', l: [['esq', 'Pular', ['b0'], ['Space']], ['pique', 'Correr', ['b10', 'b7'], ['ShiftLeft', 'KeyK']]] },
  ilha: { nome: 'INFILTRAÇÃO', l: [['esq', 'Abaixar, mergulhar, motor', ['b1'], ['ControlLeft', 'Space', 'KeyL']], ['chute', 'Jogar pedra', ['b6'], ['m2', 'KeyK']]] },
  escalada: { nome: 'ESCALADA', l: [['maoA', 'Mão A', ['b0'], ['KeyA', 'm0']], ['maoB', 'Mão B', ['b1'], ['KeyB', 'm2']]] },
  direcao: { nome: 'DIREÇÃO', l: [['faixaE', 'Faixa da esquerda', ['b14', 'b4'], ['KeyA', 'ArrowLeft']], ['faixaD', 'Faixa da direita', ['b15', 'b5'], ['KeyD', 'ArrowRight']]] },
  basquete: { nome: 'BASQUETE', l: [
    ['bqArremesso', 'Arremesso', ['b0'], ['m0'], 1], ['bqDrible', 'Drible', ['b2'], ['KeyQ'], 1], ['bqEnterrada', 'Enterrada', ['b3'], ['Space'], 1], ['bqCorrer', 'Correr', ['b7'], ['ShiftLeft']],
    ['bqRoubar', 'Roubar a bola', ['b2'], ['KeyQ'], 2], ['bqBloquear', 'Bloqueio', ['b0'], ['Space'], 2], ['bqMarcar', 'Marcação', ['b6'], ['m2'], 2]] },
};
const PASSOS_CTL = ['cima', 'baixo', 'esquerda', 'direita'];

// ---- nomes e símbolos ----
const MARCA_CTL = { ps: 'PlayStation', xbox: 'Xbox', generico: 'genérico' };
const ROTULO_CTL = {
  ps: ['×', '○', '□', '△', 'L1', 'R1', 'L2', 'R2', 'SHARE', 'OPTIONS', 'L3', 'R3', '↑', '↓', '←', '→', 'PS'],
  xbox: ['A', 'B', 'X', 'Y', 'LB', 'RB', 'LT', 'RT', 'VIEW', 'MENU', 'LS', 'RS', '↑', '↓', '←', '→', 'XBOX'],
  generico: ['1', '2', '3', '4', 'L1', 'R1', 'L2', 'R2', 'SELECT', 'START', 'L3', 'R3', '↑', '↓', '←', '→', 'HOME'],
};
const COR_CTL = { ps: ['#8fb4ea', '#ee8088', '#e59ccf', '#7fd8b0'], xbox: ['#8fd07a', '#ee7a6e', '#7fb0ee', '#ecc95c'], generico: ['#e6e0ea', '#e6e0ea', '#e6e0ea', '#e6e0ea'] };
const TECLA_CTL = { Space: 'ESPAÇO', Escape: 'ESC', Enter: 'ENTER', Tab: 'TAB', ShiftLeft: 'SHIFT', ShiftRight: 'SHIFT DIR.', ControlLeft: 'CTRL', ControlRight: 'CTRL DIR.', AltLeft: 'ALT', AltRight: 'ALT GR', Backspace: 'APAGAR', ArrowUp: '↑', ArrowDown: '↓', ArrowLeft: '←', ArrowRight: '→', m0: 'CLIQUE', m1: 'CLIQUE DO MEIO', m2: 'CLIQUE DIREITO' };
const nomeTecla = c => TECLA_CTL[c] || c.replace(/^(Key|Digit)/, '').replace('Numpad', 'NUM ').toUpperCase();

const Entrada = (() => {
  // geral: valor de cada código no quadro atual e no anterior
  let vivo = 'toque', familia = 'generico', chaveCtl = '', agora = new Set(), antes = new Set(), acoes = new Set(), novas = new Set(), usaDir = 0, ctxAnt = '', eixo = [0, 0, 0, 0];
  const teclas = new Set(), pulsos = new Set(), mouse = { x: 0, y: 0, mexeu: 0 }, nativos = new Map(), conhecidos = new Map(), presos = new Map(), AVISOS = [], DICAS = [];
  let captura = null, foco = null, repete = 0, ultDir = '', dedoFoco = null, cursor = null, trocou = 0, perdido = '';
  const gastos = new Set();

  // ---- configuração salva, uma por aparelho ----
  const padrao = () => ({ mapa: {}, sens: 5, morta: 2, invX: 0, invY: 0, vibra: 1, mouse: 5 });
  const conf = k => { S.ctl ||= {}; return S.ctl[k] ||= padrao(); };
  const chave = tipo => (tipo === 'teclado' ? 'teclado' : chaveCtl || 'controle');
  function codigos(perfil, acao, tipo) {
    const meu = conf(chave(tipo)).mapa[perfil + '.' + acao];
    if (meu) return meu;
    const l = PERFIS[perfil].l.find(q => q[0] === acao);
    return l ? l[tipo === 'teclado' ? 3 : 2] : [];
  }
  // Troca o botão de uma ação. Se outra ação do mesmo momento já usa esse botão, as duas trocam entre si.
  function remapeia(perfil, acao, tipo, cod) {
    const c = conf(chave(tipo)), meu = PERFIS[perfil].l.find(q => q[0] === acao), velho = codigos(perfil, acao, tipo);
    let trocada = null;
    for (const p of perfil === 'geral' ? Object.keys(PERFIS) : [perfil, 'geral']) for (const q of PERFIS[p].l) {
      if ((p === perfil && q[0] === acao) || (meu[4] && q[4] && meu[4] !== q[4])) continue;
      const l = codigos(p, q[0], tipo);
      if (!l.includes(cod)) continue;
      const sobra = l.filter(x => x !== cod), novo = velho.find(x => !sobra.includes(x) && x !== cod);
      if (p !== perfil && p !== 'geral') { c.mapa[p + '.' + q[0]] = sobra.length ? sobra : [novo || velho[0]]; continue; }
      c.mapa[p + '.' + q[0]] = sobra.length ? sobra : [novo || velho[0]];
      trocada = [q[1], sobra.length ? 'livre' : 'troca'];
    }
    c.mapa[perfil + '.' + acao] = [cod];
    salva();
    return trocada;
  }

  // ---- avisos de aparelho ----
  function avisa(s) { AVISOS[0] = { s, t: 0 }; }   // o mais novo toma o lugar do anterior
  const fixo = () => S.op.entrada && S.op.entrada !== 'auto' ? S.op.entrada : null;
  function usou(tipo) {
    const f = fixo();
    if (f && f !== tipo && !(f === 'controle' && !temControle())) return;
    if (vivo === tipo) return;
    limpaComandos();
    vivo = tipo;
    trocou = 1;   // o primeiro aperto num aparelho novo só acorda o menu; não escolhe nada às cegas
    if (tipo === 'teclado' && !conhecidos.has('teclado')) { conhecidos.set('teclado', 1); avisa('Teclado e mouse detectados'); }
    if (tipo !== 'toque') STK = null;
  }
  function limpaComandos() {
    teclas.clear(); pulsos.clear(); agora = new Set(); antes = new Set(); acoes = new Set(); novas = new Set();
    for (const k in TEC) TEC[k] = 0;
    DEDOS.clear(); dedoFoco = null; STK = null;
    for (const k in C) C[k] = 0;
  }

  // ---- controles ----
  // O fabricante vem pelo número USB/Bluetooth; o nome só ajuda quando o número falta. Sem nenhum dos dois, perfil genérico.
  function familiaDe(nome, fab) {
    const n = String(nome || ''), v = fab || parseInt((n.match(/(?:vendor:?\s*|^)([0-9a-f]{4})\b/i) || [])[1] || '0', 16);
    if (v === 0x054c || /dualshock|dualsense|playstation|sony|wireless controller/i.test(n) && !/xbox/i.test(n)) return 'ps';
    if (v === 0x045e || /xbox|xinput|x-box|microsoft/i.test(n)) return 'xbox';
    return 'generico';
  }
  function registra(id, nome, fab, prod) {
    if (conhecidos.has(id)) return conhecidos.get(id);
    const f = familiaDe(nome, fab), c = { id, nome, f, chave: 'ctl:' + (fab || prod ? (fab || 0).toString(16) + ':' + (prod || 0).toString(16) : f + ':' + String(nome || '').replace(/[^\w ]/g, '').slice(0, 24)), parado: 1 };
    conhecidos.set(id, c);
    perdido = '';
    avisa(f === 'generico' ? 'Controle genérico conectado' : 'Controle ' + MARCA_CTL[f] + ' conectado');
    return c;
  }
  function saiu(id) {
    const c = conhecidos.get(id);
    if (!c) return;
    conhecidos.delete(id);
    presos.delete(id);
    avisa('Controle desconectado');
    if (vivo !== 'controle' || temControle()) return;
    limpaComandos();
    vivo = telaDeToque() ? 'toque' : 'teclado';
    if (MODO !== 'menu') {
      perdido = c.f === 'generico' ? 'O controle' : 'O controle ' + MARCA_CTL[c.f];
      pausaAuto(); if (!PAUSA && !REVER) PAUSA = 'pausa';   // a partida espera a pessoa reconectar ou escolher outro jeito
    }
  }
  const temControle = () => [...conhecidos.keys()].some(k => k !== 'teclado');
  const telaDeToque = () => navigator.maxTouchPoints > 0 || 'ontouchstart' in window;

  // Controles sem o mapa padrão do navegador: ordem comum dos controles DirectInput, com o direcional num eixo só.
  const SEM_PADRAO = { ps: [0, 1, 3, 2, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 10], generico: [2, 1, 3, 0, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16], xbox: [0, 1, 2, 3, 4, 5, 98, 99, 6, 7, 9, 10, 12, 13, 14, 15, 8] };
  function normaliza(p, f) {
    const b = Array(17).fill(0), val = i => { const q = p.buttons[i]; return q ? (typeof q === 'object' ? (q.pressed ? Math.max(q.value, .6) : q.value) : q) : 0; };
    let ax = [0, 1, 2, 3].map(i => p.axes[i] || 0);
    if (p.mapping === 'standard') for (let i = 0; i < 17; i++) b[i] = val(i);
    else {
      SEM_PADRAO[f].forEach((de, para) => { b[para] = val(de); });
      if (p.axes.length >= 8 && f !== 'generico') ax = [p.axes[0], p.axes[1], p.axes[3], p.axes[4]];   // eixos 2 e 5 são os gatilhos
      else if (p.axes.length > 5) ax = [p.axes[0], p.axes[1], p.axes[2], p.axes[5]];
      const h = p.axes[9];
      if (h !== undefined && h >= -1.01 && h <= 1.01) { const d = Math.round((h + 1) * 3.5); b[12] = d === 7 || d <= 1 ? 1 : 0; b[15] = d >= 1 && d <= 3 ? 1 : 0; b[13] = d >= 3 && d <= 5 ? 1 : 0; b[14] = d >= 5 && d <= 7 ? 1 : 0; }
      else if (p.axes.length >= 8) { b[14] = p.axes[6] < -.5 ? 1 : b[14]; b[15] = p.axes[6] > .5 ? 1 : b[15]; b[12] = p.axes[7] < -.5 ? 1 : b[12]; b[13] = p.axes[7] > .5 ? 1 : b[13]; }
    }
    return { b, ax };
  }
  // Zona morta em círculo e sensibilidade. Depois da zona morta o valor recomeça do zero, sem salto.
  function analogico(x, y, c) {
    const m = .06 + c.morta * .05, n = Math.hypot(x, y);
    if (n <= m) return [0, 0];
    const k = Math.min(1, (n - m) / (1 - m) * (.5 + c.sens * .16)) / n;
    return [x * k, y * k];
  }

  function leControles(dt) {
    let lista = [];
    if (nativos.size) for (const [id, p] of nativos) lista.push([id, p, p.nome, p.fab, p.prod]);
    else {
      let gp = [];
      try { gp = navigator.getGamepads ? [...navigator.getGamepads()] : []; } catch (e) { /* bloqueado pelo navegador */ }
      for (const p of gp) if (p && p.connected && p.buttons.length > 3) { const m = p.id.match(/vendor:?\s*([0-9a-f]{4}).*product:?\s*([0-9a-f]{4})/i) || p.id.match(/^([0-9a-f]{4})-([0-9a-f]{4})/i); lista.push(['w' + p.index, p, p.id, m ? parseInt(m[1], 16) : 0, m ? parseInt(m[2], 16) : 0]); }
      for (const id of [...conhecidos.keys()]) if (id !== 'teclado' && id[0] === 'w' && !lista.some(l => l[0] === id)) saiu(id);
    }
    const cods = new Set();
    eixo = [0, 0, 0, 0];
    for (const [id, p, nome, fab, prod] of lista) {
      const c = registra(id, nome, fab, prod), { b, ax } = p.nativo ? { b: p.b, ax: p.ax } : normaliza(p, c.f), cf = conf(c.chave);
      // Um botão que já estava apertado (ou emperrado) quando o controle entrou só vale depois de solto.
      let pr = presos.get(id);
      if (!pr) presos.set(id, pr = { b: new Set(b.map((v, i) => v > .35 ? i : -1).filter(i => i >= 0)), z: ax.map(v => Math.abs(v) < .5 ? v : 0), t: 0 });
      const dela = [];
      b.forEach((v, i) => { const on = v > (antes.has('b' + i) ? .3 : .42); if (!on) pr.b.delete(i); else if (!pr.b.has(i)) dela.push('b' + i); });
      const e = [...analogico(ax[0] - pr.z[0] * (Math.abs(pr.z[0]) < .2 ? 1 : 0), ax[1] - pr.z[1] * (Math.abs(pr.z[1]) < .2 ? 1 : 0), cf), ...analogico(ax[2], ax[3], cf)];
      if (dela.length || e.some(v => Math.abs(v) > .35)) { if (chaveCtl !== c.chave || familia !== c.f) { chaveCtl = c.chave; familia = c.f; } usou('controle'); }
      if (c.chave === chaveCtl || lista.length === 1) { dela.forEach(d => cods.add(d)); eixo = e; if (!chaveCtl) { chaveCtl = c.chave; familia = c.f; } }
    }
    return cods;
  }

  // ---- contexto: qual perfil vale agora ----
  function contexto() {
    if (PAUSA || MODO === 'menu' || REVER) return 'menu';
    if (VOZ.atual) return VOZ.atual.op ? 'menu' : 'fala';
    if (MODO === 'basquete16') return 'basquete';
    if (MODO === 'escalada16' || MODO === 'ritmo17') return 'escalada';
    if (MODO === 'direcao14' && usaDir > 0) return 'direcao';
    if (usaDir > 0) return { luta: 'luta', caca: 'caca', ilha: 'ilha', anda: 'anda' }[MODO] || 'anda';
    return 'menu';
  }
  const tipoDe = c => (c[0] === 'b' || c[0] === 'a') && c.length < 4 && !/^(ba|al)/i.test(c) ? 'controle' : 'teclado';

  // ---- navegação dos menus por foco ----
  const VOLTA = ['VOLTAR', 'deixaPista', 'fechaInvestigacao', 'gvolta', 'fsai'];
  const FORA = ['nada', 'PULAR', 'voz', 'pausa', 'pausa16', 'pausa-missao16'], cheia = h => h.w >= VW * .9 && h.h >= VH * .9;
  const navegaveis = () => HIT.filter(h => !h.stick && !h.ja && !FORA.includes(h.id) && !cheia(h));
  const meio = h => [h.x + h.w / 2, h.y + h.h / 2];
  function moveFoco(dx, dy) {
    const l = navegaveis(), f = l.find(h => h.id === foco?.id);
    if (!f) return;
    const [x, y] = meio(f);
    let m = null, dm = 1e9, volta = null, dv = -1e9;
    for (const h of l) {
      if (h === f) continue;
      const [a, b] = meio(h), p = (a - x) * dx + (b - y) * dy, s = Math.abs((a - x) * dy) + Math.abs((b - y) * dx);
      // distância entre as bordas na direção pedida: botão largo não atrapalha o vizinho
      const sob = dx ? Math.max(0, Math.abs(b - y) - (h.h + f.h) / 2) : Math.max(0, Math.abs(a - x) - (h.w + f.w) / 2);
      if (p > 4) { const d = p + s * .35 + sob * 2.4; if (d < dm) { dm = d; m = h; } } else if (p < -4 && sob < 4 && -p > dv) { dv = -p; volta = h; }
    }
    m ||= volta;   // passou do último: volta para o primeiro
    if (m) { foco = { id: m.id, x: meio(m)[0], y: meio(m)[1] }; cursor = null; som('tique', .7); }
  }
  function arrumaFoco() {
    const l = navegaveis();
    if (!l.length) return null;
    let f = foco && l.find(h => h.id === foco.id);
    if (!f && foco && tempoFoco < .4) { let dm = 1e9; for (const h of l) { const [a, b] = meio(h), d = Math.hypot(a - foco.x, b - foco.y); if (d < dm) { dm = d; f = h; } } if (dm > 60) f = null; }
    f ||= l.find(h => ['epnovo', 'prox', 'CONTINUAR'].includes(h.id)) || l.find(h => h.id !== 'temporada' && !/^aba/.test(h.id)) || l[0];
    foco = { id: f.id, x: meio(f)[0], y: meio(f)[1] };
    tempoFoco = 0;
    return f;
  }
  let tempoFoco = 9;
  function aperta() {   // o foco (ou o cursor) vira um dedo: pressionado enquanto o botão estiver apertado
    let x, y, h;
    if (cursor) { [x, y] = [cursor.x, cursor.y]; h = acha(x, y); } else { h = navegaveis().find(q => q.id === foco?.id); if (!h) return; [x, y] = meio(h); }
    dedoFoco = { id: h?.id, x, y, x0: x, y0: y };
    DEDOS.set('foco', dedoFoco);
  }
  // Igual ao dedo: a opção vale ao soltar, e só se ainda estiver em cima do mesmo botão.
  function soltaFoco(vale) {
    const d = dedoFoco;
    if (!d) return;
    DEDOS.delete('foco'); dedoFoco = null;
    const h = vale && acha(d.x, d.y);
    if (h && h.id === d.id && !h.ja && !h.stick) h.f(d.x, d.y);
  }

  function menu(dt, ini) {
    C.dx = C.dy = 0;
    tempoFoco += dt;
    const f = arrumaFoco(), tem = c => agora.has(c), nov = c => agora.has(c) && !antes.has(c);
    // cursor livre no analógico direito, para lupa, fotos e pedaços de papel
    if (Math.hypot(eixo[2], eixo[3]) > .12) { cursor ||= { x: foco?.x ?? VW / 2, y: foco?.y ?? VH / 2 }; cursor.x = cl(cursor.x + eixo[2] * 330 * dt, 4, VW - 4); cursor.y = cl(cursor.y + eixo[3] * 330 * dt, 4, VH - 4); }
    if (dedoFoco && cursor) { dedoFoco.x = cursor.x; dedoFoco.y = cursor.y; }
    const x = eixo[0], y = eixo[1], ac = a => codigos('geral', a, 'controle').some(tem) || codigos('geral', a, 'teclado').some(tem);
    const d = ac('cima') || tem('b12') || tem('ArrowUp') || y < -.55 ? 'c' : ac('baixo') || tem('b13') || tem('ArrowDown') || y > .55 ? 'b' : ac('esquerda') || tem('b14') || tem('ArrowLeft') || x < -.55 ? 'e' : ac('direita') || tem('b15') || tem('ArrowRight') || x > .55 ? 'd' : '';
    if (dedoFoco) {   // segurando uma peça: as direções arrastam em vez de trocar de opção
      const gx = (d === 'd') - (d === 'e') || x, gy = (d === 'b') - (d === 'c') || y;
      if (gx || gy) { cursor ||= { x: dedoFoco.x, y: dedoFoco.y }; dedoFoco.x = cursor.x = cl(cursor.x + gx * 260 * dt, 4, VW - 4); dedoFoco.y = cursor.y = cl(cursor.y + gy * 260 * dt, 4, VH - 4); }
      ultDir = 'x';
    } else if (d !== ultDir) { ultDir = d; repete = .36; if (d) anda(d); } else if (d && (repete -= dt) < 0) { repete = .12; anda(d); }
    function anda(q) { moveFoco(q === 'd' ? 1 : q === 'e' ? -1 : 0, q === 'b' ? 1 : q === 'c' ? -1 : 0); }
    if (ini) return;   // quem acabou de abrir a tela não confirma com o mesmo aperto
    // Confirmar e voltar são fixos de propósito: nenhum remapeamento consegue trancar a pessoa fora do menu.
    for (const i of [1, 2, 3]) if (nov('Digit' + i)) HIT.find(h => h.id === 'op' + (i - 1))?.f();   // escolhas de conversa também pelo número
    if (nov('b0') || nov('Enter') || nov('Space')) {
      if (f || cursor) aperta();
      else { const h = [...HIT].reverse().find(q => cheia(q) && q.id !== 'nada'); if (h) h.f(VW / 2, VH / 2); else C.ok = 1; }
    } else if (dedoFoco && !tem('b0') && !tem('Enter') && !tem('Space')) soltaFoco(1);
    if (nov('b1') || nov('Backspace')) { const h = navegaveis().find(q => VOLTA.includes(q.id)); if (h) h.f(); else if (PAUSA || REVER) voltarAndroid(); }
    return f;
  }

  // ---- um passo por quadro ----
  const TOQUE_UNICO = ['soco', 'chute', 'esq', 'foco', 'ok'];
  function passo(dt) {
    antes = agora;
    const cods = leControles(dt);
    for (const k of teclas) cods.add(k);
    for (const k of pulsos) cods.add(k);   // tecla apertada e solta entre dois quadros também conta
    pulsos.clear();
    agora = cods;
    if (usaDir > 0) usaDir--;
    if (captura) { capta(dt); return; }
    const ctx = contexto(), mudou = ctx !== ctxAnt || (trocou && ctx === 'menu');
    trocou = 0;
    // O aperto que abriu ou fechou uma tela não vale também como golpe ou pulo na tela seguinte.
    if (mudou) for (const c of agora) if (!['geral'].some(p => PASSOS_CTL.some(a => [...codigos(p, a, 'controle'), ...codigos(p, a, 'teclado')].includes(c)))) gastos.add(c);
    for (const c of gastos) if (!agora.has(c)) gastos.delete(c);
    if (mudou) { soltaFoco(); for (const k of TOQUE_UNICO) C[k] = 0; ultDir = 'x'; if (ctx !== 'menu') foco = cursor = null; ctxAnt = ctx; }
    const f = fixo(), vale = c => !f || tipoDe(c) === f, perfis = ['geral', ...(PERFIS[ctx] ? [ctx] : [])], ant = acoes;
    acoes = new Set();
    for (const p of perfis) for (const [a] of PERFIS[p].l) for (const t of ['controle', 'teclado']) if (codigos(p, a, t).some(c => agora.has(c) && !gastos.has(c) && (ctx === 'menu' || vale(c)))) acoes.add(a);
    novas = new Set([...acoes].filter(a => !ant.has(a)));
    if (!PAUSA) perdido = '';
    if (vivo === 'toque') return;
    if (novas.has('pausa')) { if (MODO === 'menu' && !PAUSA) { /* já está na abertura */ } else voltarAndroid(); return; }
    if (ctx === 'menu') { menu(dt, mudou); if (novas.has('pular')) pulaCena(); return; }
    // andar
    if (!STK) {
      let x = (acoes.has('direita') ? 1 : 0) - (acoes.has('esquerda') ? 1 : 0), y = (acoes.has('baixo') ? 1 : 0) - (acoes.has('cima') ? 1 : 0);
      const n = Math.hypot(x, y) || 1;
      x /= n; y /= n;
      if (!x && !y && (!f || f === 'controle')) [x, y] = eixo;
      if (ctx === 'direcao') { x = acoes.has('faixaD') ? 1 : acoes.has('faixaE') ? -1 : Math.abs(eixo[0]) > .5 ? Math.sign(eixo[0]) : 0; y = 0; }
      C.dx = x; C.dy = y;
    }
    if (novas.has('pular')) pulaCena();
    if (ctx === 'fala') { if (novas.has('ok') || ['b0', 'Enter', 'Space', 'm0'].some(c => agora.has(c) && !antes.has(c) && !mudou)) C.ok = 1; return; }
    if (novas.has('ok') && (ctx === 'anda' || ctx === 'ilha')) C.ok = 1;
    if (ctx === 'escalada') { for (const l of 'AB') if (novas.has('mao' + l)) ROT?.q?.pulsa?.(l); return; }
    for (const k of TOQUE_UNICO) if (k !== 'ok' && novas.has(k)) C[k] = 1;
    if (ctx === 'anda' || ctx === 'ilha') {
      if (novas.has('inventario')) HIT.find(h => h.id === 'investigacao16')?.f();
      if (novas.has('relogio')) HIT.find(h => h.id === 'pulso16')?.f();
    }
  }
  function pulaCena() { const h = HIT.find(q => q.id === 'PULAR'); if (h) h.f(); }

  // ---- captura de um botão novo (tela Controles) ----
  function pedeBotao(tipo, fim) { soltaFoco(); captura = { tipo, fim, t: 6, solto: 0 }; }
  function capta(dt) {
    const c = captura;
    c.t -= dt;
    if (!agora.size) c.solto = 1;
    const novo = [...agora].find(k => !antes.has(k) && tipoDe(k) === c.tipo && k !== 'b16');
    if (c.solto && agora.has('Escape') && !antes.has('Escape') && !c.aceitaEsc) { captura = null; c.fim(null); } else if (c.solto && novo) { captura = null; c.fim(novo); } else if (c.t <= 0) { captura = null; c.fim(null); }
    if (!captura) { ultDir = 'x'; antes = agora; dedoFoco = null; ctxAnt = ''; }
  }

  // ---- desenho ----
  function rotulo(cod) {
    if (!cod) return '?';
    if (tipoDe(cod) === 'teclado') return nomeTecla(cod);
    return ROTULO_CTL[familia][+cod.slice(1)] || cod;
  }
  // Símbolo do botão. Devolve a largura usada.
  function glifo(cod, x, y, t = 20, centro = 0) {
    const pad = tipoDe(cod) === 'controle', i = +cod.slice(1), s = rotulo(cod);
    if (pad && i < 4) {
      const c = COR_CTL[familia][i], r = t * .56;
      if (!centro) x += r;
      cx.fillStyle = '#0c0a12'; cx.beginPath(); cx.arc(x, y, r + 1.5, 0, 7); cx.fill();
      cx.fillStyle = '#2c2a36'; cx.beginPath(); cx.arc(x, y, r, 0, 7); cx.fill();
      cx.strokeStyle = c; cx.lineWidth = Math.max(1.5, t * .1);
      if (familia === 'ps') {   // os quatro desenhos são traçados: a fonte do jogo não tem esses sinais
        const q = r * .46; cx.beginPath();
        if (i === 0) { cx.moveTo(x - q, y - q); cx.lineTo(x + q, y + q); cx.moveTo(x + q, y - q); cx.lineTo(x - q, y + q); } else if (i === 1) cx.arc(x, y, q * 1.12, 0, 7); else if (i === 2) cx.rect(x - q, y - q, q * 2, q * 2); else { cx.moveTo(x, y - q * 1.2); cx.lineTo(x + q * 1.15, y + q * .8); cx.lineTo(x - q * 1.15, y + q * .8); cx.closePath(); }
        cx.stroke();
      } else txt(s, x, y, { t: Math.round(t * .9), a: 'center', c, o: null });
      return r * 2;
    }
    const seta = { '↑': [0, -1], '↓': [0, 1], '←': [-1, 0], '→': [1, 0] }[s], w = seta ? t * 1.05 : Math.max(t * 1.05, larg(s, Math.round(t * .8)) + 10), X = centro ? x - w / 2 : x;
    cx.fillStyle = '#0c0a12'; cx.fillRect(X, y - t * .56, w, t * 1.12);
    cx.fillStyle = '#5a5668'; cx.fillRect(X + 1.5, y - t * .56 + 1.5, w - 3, t * 1.12 - 3);
    cx.fillStyle = '#2c2a36'; cx.fillRect(X + 1.5, y - t * .56 + 3, w - 3, t * 1.12 - 6);
    if (seta) { const [a, b] = seta, m = X + w / 2, q = t * .26; cx.fillStyle = '#f4eef0'; cx.beginPath(); cx.moveTo(m + a * q, y + b * q); cx.lineTo(m - a * q + b * q, y - b * q + a * q); cx.lineTo(m - a * q - b * q, y - b * q - a * q); cx.fill(); } else txt(s, X + w / 2, y, { t: Math.round(t * .8), a: 'center', c: '#f4eef0', o: null });
    return w;
  }
  const acha1 = acao => { const t = vivo === 'controle' ? 'controle' : 'teclado', p = PERFIS[ctxAnt]?.l.some(q => q[0] === acao) ? ctxAnt : Object.keys(PERFIS).find(k => PERFIS[k].l.some(q => q[0] === acao)); return codigos(p, acao, t)[0]; };
  // Botão da ação fora do toque: nada de círculo na tela, só a dica na barra de baixo.
  function botao(acao, nome, { off = 0, segura = 0, cheio = 0 } = {}) {
    const cod = acha1(acao);
    DICAS.push({ cod, nome, off, on: acoes.has(acao), cheio });
    return acoes.has(acao) ? 1 : 0;
  }
  function pinta(dt) {
    // dicas das ações, no canto de baixo
    if (DICAS.length && !PAUSA) {
      let x = VW - 14;
      const y = VH - 18;
      for (const d of [...DICAS].reverse()) {
        const w = larg(d.nome, 17), g = tipoDe(d.cod) === 'controle' && +d.cod.slice(1) < 4 ? 22 : Math.max(21, larg(rotulo(d.cod), 16) + 10);
        x -= w;
        cx.globalAlpha = d.off ? .42 : .95;
        txt(d.nome, x, y, { t: 17, c: d.on ? '#ffe08c' : d.cheio >= 1 ? '#ff8090' : '#e8e2ec' });
        x -= g + 5;
        glifo(d.cod, x, y, 20);
        x -= 13;
        cx.globalAlpha = 1;
      }
    }
    DICAS.length = 0;
    if (vivo !== 'toque' && !captura) {
      const h = ctxAnt === 'menu' && navegaveis().find(q => q.id === foco?.id);
      if (h && !cursor) {   // destaque da opção escolhida
        const p = 2 + Math.sin(performance.now() / 170), x = h.x - p, y = h.y - p, w = h.w + p * 2, a = h.h + p * 2;
        cx.strokeStyle = '#0c0a12'; cx.lineWidth = 5; cx.strokeRect(x, y, w, a);
        cx.strokeStyle = '#ffd76a'; cx.lineWidth = 2.5; cx.strokeRect(x, y, w, a);
      }
      // quebra-cabeça de apontar ou arrastar: explica como se faz sem o dedo
      if (ctxAnt === 'menu' && !PAUSA && HIT.some(q => /^(ft\d|lente|arr$|lg|frag)/.test(q.id))) { const m = vivo === 'controle' ? 'Analógico direito: cursor' : 'Use o mouse, ou segure ENTER e mexa com as setas', W = larg(m, 15) + 18; cx.globalAlpha = .9; caixa(VW / 2 - W / 2, VH - 21, W, 19, '#24222c'); txt(m, VW / 2, VH - 12, { t: 15, a: 'center', c: '#d8d0dc' }); cx.globalAlpha = 1; }
      if (cursor && ctxAnt === 'menu') { cx.fillStyle = '#0c0a12'; cx.beginPath(); cx.arc(cursor.x, cursor.y, 8, 0, 7); cx.fill(); cx.fillStyle = dedoFoco ? '#ffd76a' : '#f4eef0'; cx.beginPath(); cx.arc(cursor.x, cursor.y, 5.5, 0, 7); cx.fill(); }
      const pu = HIT.find(q => q.id === 'PULAR');
      if (pu) glifo(acha1('pular'), pu.x - 16, pu.y + pu.h / 2, 19, 1);
    }
    const a = AVISOS[0];
    if (a) {
      a.t += dt;
      if (a.t > 2.8) AVISOS.shift();
      else { const w = larg(a.s, 18) + 42, k = cl(Math.min(a.t * 6, (2.8 - a.t) * 5), 0, 1), x = VW - w - 10, y = 48 - (1 - k) * 12; cx.globalAlpha = k; caixa(x, y, w, 30, '#22303a'); cx.fillStyle = /descon/.test(a.s) ? '#e0705c' : '#8fd07a'; cx.fillRect(x + 11, y + 10, 9, 9); txt(a.s, x + 28, y + 15, { t: 18 }); cx.globalAlpha = 1; }
    }
  }

  // Câmera: o analógico direito (ou o mouse perto da borda) olha um pouco adiante.
  function camera(c) {
    if (vivo === 'toque' || PAUSA) return;
    let x = 0, y = 0;
    const cf = conf(chave(vivo));
    if (vivo === 'controle') [x, y] = [eixo[2], eixo[3]];
    else if (mouse.mexeu && cf.mouse) { const f = v => Math.sign(v) * Math.max(0, Math.abs(v) - .6) / .4; x = f(mouse.x / VW * 2 - 1) * cf.mouse / 5; y = f(mouse.y / VH * 2 - 1) * cf.mouse / 5; }
    c.ax += cl(x, -1.6, 1.6) * 62 * (cf.invX ? -1 : 1);
    c.ay += cl(y, -1.6, 1.6) * 44 * (cf.invY ? -1 : 1);
  }
  function vibra(forca = .5, ms = 120) {
    if (vivo !== 'controle' || !conf(chave('controle')).vibra) return;
    try {
      if (nativos.size) { window.Ponte?.vibra?.(Math.round(ms), Math.round(forca * 255)); return; }
      for (const p of navigator.getGamepads()) p?.vibrationActuator?.playEffect?.('dual-rumble', { duration: ms, strongMagnitude: forca, weakMagnitude: forca * .6 })?.catch?.(() => 0);
    } catch (e) { /* controle sem motor */ }
  }

  // ---- eventos ----
  const mexeTeclas = ['Tab', 'Space', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Backspace', 'AltLeft', 'ControlLeft'];
  addEventListener('keydown', e => {
    if (e.code === 'Escape' && fixo() && fixo() !== 'teclado') voltarAndroid();   // pausar com Esc funciona até no modo só toque
    if (mexeTeclas.includes(e.code)) e.preventDefault();
    if (!e.code || e.repeat) return;
    Som.acordar();
    usou('teclado');
    TEC[e.code] = 1;
    teclas.add(e.code); pulsos.add(e.code);
  });
  addEventListener('keyup', e => { TEC[e.code] = 0; teclas.delete(e.code); });
  addEventListener('blur', () => { teclas.clear(); pulsos.clear(); for (const k in TEC) TEC[k] = 0; });
  // Ctrl é a esquiva; com W apertado o navegador do computador tentaria fechar a aba.
  addEventListener('beforeunload', e => { if (MODO !== 'menu' && TEC.ControlLeft) { e.preventDefault(); e.returnValue = ''; } });
  cv.addEventListener('pointerdown', e => {
    if (captura) {   // esperando um botão novo: o clique é a resposta, ou o toque desiste
      e.stopImmediatePropagation(); e.preventDefault();
      if (e.pointerType === 'mouse' && captura.tipo === 'teclado') { teclas.add('m' + e.button); pulsos.add('m' + e.button); } else captura.t = 0;
      return;
    }
    if (e.pointerType !== 'mouse') { usou('toque'); return; }
    if (fixo() === 'toque' || (vivo === 'toque' && !fixo() && telaDeToque() && HIT.some(h => h.stick || h.ja) && acha(...ponto(e))?.ja)) return;   // clicou num botão virtual: vale como toque
    usou('teclado');
    const h = acha(...ponto(e));
    if (h && !h.stick && !h.ja) return;   // botão de menu: o clique normal resolve
    teclas.add('m' + e.button); pulsos.add('m' + e.button);
  }, true);
  addEventListener('pointerup', e => { if (e.pointerType === 'mouse') for (const b of [0, 1, 2]) teclas.delete('m' + b); });
  cv.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { [mouse.x, mouse.y] = ponto(e); mouse.mexeu = 1; } });
  addEventListener('gamepadconnected', () => { });   // só de existir, este evento faz alguns navegadores entregarem os controles
  // Ponte do Android: Principal.java chama window.padNativo(tipo, id, ...)
  window.padNativo = (tipo, id, ...v) => {
    const k = 'n' + id;
    if (tipo === 'liga') { nativos.set(k, { nativo: 1, nome: v[0], fab: v[1], prod: v[2], b: Array(17).fill(0), ax: [0, 0, 0, 0], dir: [0, 0, 0, 0] }); registra(k, v[0], v[1], v[2]); presos.set(k, { b: new Set(), z: [0, 0, 0, 0] }); return true; }
    if (tipo === 'sai') { nativos.delete(k); saiu(k); return true; }
    const p = nativos.get(k);
    if (!p) return false;
    if (tipo === 'b') { p.b[v[0]] = v[1]; if (v[1]) { const c = conhecidos.get(k); chaveCtl = c.chave; familia = c.f; usou('controle'); pulsos.add('b' + v[0]); } }
    else { const [x, y, z, w, l, r, hx, hy] = v; p.ax = [x, y, z, w]; if (l > .02 || p.gl) { p.b[6] = l; p.gl = l > .02; } if (r > .02 || p.gr) { p.b[7] = r; p.gr = r > .02; } p.dir = [hy < -.5, hy > .5, hx < -.5, hx > .5]; p.dir.forEach((q, i) => { if (q !== !!p['h' + i]) { p['h' + i] = q; p.b[12 + i] = q ? 1 : 0; } }); }
    return true;
  };
  if (!telaDeToque()) vivo = 'teclado';

  return { passo, pinta, botao, glifo, rotulo, camera, vibra, conf, codigos, remapeia, pedeBotao, avisa, limpaComandos, temControle, navegaveis,
    toque: () => vivo === 'toque', codigo: a => acha1(a), segura: a => acoes.has(a), nova: a => novas.has(a), usaDirecao() { usaDir = 2; },
    get vivo() { return vivo; }, get familia() { return familia; }, get captura() { return captura; }, get foco() { return foco; }, get perdido() { return perdido; }, get contexto() { return ctxAnt; }, get chaveControle() { return chaveCtl || 'controle'; },
    muda(t) { S.op.entrada = t; if (t !== 'auto') { if (t !== 'controle' || temControle()) { limpaComandos(); vivo = t; } } salva(); } };
})();

// Instruções escritas para o toque, trocadas pelo botão certo do aparelho em uso: "Toque em SOCO" vira "Aperte SOCO (R2)".
const NOME_ACAO = { SOCO: 'soco', CORTE: 'soco', CHUTE: 'chute', SAQUE: 'chute', ESQUIVA: 'esq', PASSO: 'esq', DEFESA: 'def', GUARDA: 'def', FOCO: 'foco', TIRO: 'tiro', PULAR: 'esq', PIQUE: 'pique', ARREMESSO: 'bqArremesso', DRIBLE: 'bqDrible', ENTERRAR: 'bqEnterrada', ROUBAR: 'bqRoubar', BLOQUEAR: 'bqBloquear', MARCAR: 'bqMarcar', CORRER: 'bqCorrer' };
const BOLA_PS = ['X', 'CÍRCULO', 'QUADRADO', 'TRIÂNGULO'];
function comoFaz(s) {
  if (typeof s !== 'string' || Entrada.toque() || !/toque|arraste|segure|use as setas/i.test(s)) return s;
  const pad = Entrada.vivo === 'controle';
  s = s.replace(/Arraste o dedo no lado esquerdo para|Use as setas para/, pad ? 'Use o analógico esquerdo para' : 'Use W, A, S e D para').replace(/Toque várias vezes em/i, 'Aperte várias vezes').replace(/Toque rápido/, 'Aperte rápido').replace(/toque rápido/, 'aperte rápido').replace(/Toque em/, 'Aperte').replace(/toque em/, 'aperte').replace(/^Toque /, 'Aperte ').replace(/^toque para/, 'aperte para');
  return s.replace(/(^|[^A-ZÀ-Ü])([A-Z]{4,9})(?![A-ZÀ-Ü])/g, (t, a, n) => { const c = NOME_ACAO[n] && Entrada.codigo(NOME_ACAO[n]); return c ? a + n + ' (' + (pad && Entrada.familia === 'ps' && /^b[0-3]$/.test(c) ? BOLA_PS[c[1]] : Entrada.rotulo(c)) + ')' : t; });
}

// ---- tela AJUSTES > CONTROLES ----
const TELA_CTL = { aba: '', perfil: 'geral', pag: 0, aviso: '', cor: '#c8c0cc', opcoes: 0 };
function pintaControles(x, w, m, fecha) {
  const T = TELA_CTL, E = Entrada;
  if (!T.aba) T.aba = E.vivo;
  txt('CONTROLES', x + 18, 34, { t: 26 });
  const lw = (w - 180) / 3;
  [['toque', 'TOQUE'], ['controle', 'CONTROLE'], ['teclado', 'TECLADO E MOUSE']].forEach(([k, n], i) => bot(x + 160 + i * lw, 20, lw - 6, 30, n, () => { T.aba = k; T.pag = 0; T.aviso = ''; }, { c: T.aba === k ? '#9c2c40' : '#3c3848', t: 17, id: 'ctl-' + k }));
  const modo = S.op.entrada || 'auto', nomes = { auto: 'automático', toque: 'só toque', controle: 'só controle', teclado: 'só teclado e mouse' }, ordem = Object.keys(nomes);
  const rodape = b => {
    bot(x + 14, VH - 55, 170, 34, 'Jogar com: ' + nomes[modo], () => { E.muda(ordem[(ordem.indexOf(modo) + 1) % 4]); }, { t: 16, id: 'ctl-modo' });
    if (b) bot(x + 190, VH - 55, 150, 34, 'RESTAURAR PADRÃO', () => { const c = E.conf(T.aba === 'teclado' ? 'teclado' : E.chaveControle); Object.assign(c, { mapa: {}, sens: 5, morta: 2, invX: 0, invY: 0, vibra: 1, mouse: 5 }); T.aviso = 'Tudo voltou ao padrão neste aparelho.'; T.cor = '#b6ecc0'; salva(); }, { t: 16, id: 'ctl-padrao' });
    bot(x + w - 134, VH - 55, 120, 34, 'VOLTAR', () => { T.aba = ''; T.opcoes = 0; T.aviso = ''; fecha(); }, { c: '#9c2c40', t: 19 });
  };
  if (T.aba === 'toque') {
    const b2 = (w - 36) / 2;
    bot(x + 14, 66, b2, 40, 'Direção: ' + (S.op.setas ? 'setas' : 'analógico'), () => { S.op.setas = S.op.setas ? 0 : 1; }, { t: 19, id: 'ctl-setas' });
    bot(x + 22 + b2, 66, b2, 40, 'Analógico: ' + (S.op.trava ? 'travado' : 'solto'), () => { S.op.trava = S.op.trava ? 0 : 1; }, { off: S.op.setas, t: 19, id: 'ctl-trava' });
    linhas('Os botões da tela somem sozinhos quando você usa um controle ou um teclado, e voltam quando você toca na tela.', w - 60, 19).forEach((l, i) => txt(l, x + 24, 142 + i * 24, { t: 19, c: '#d8d0dc' }));
    txt(E.temControle() ? 'Controle conectado: ' + MARCA_CTL[E.familia] : 'Nenhum controle conectado agora.', x + 24, 226, { t: 18, c: E.temControle() ? '#b6ecc0' : '#a8a0b0' });
    rodape();
    return;
  }
  const cf = E.conf(T.aba === 'teclado' ? 'teclado' : E.chaveControle), ks = Object.keys(PERFIS), pi = ks.indexOf(T.perfil), P = PERFIS[T.perfil];
  bot(x + 14, 58, 38, 32, '<', () => { T.perfil = ks[(pi + ks.length - 1) % ks.length]; T.pag = 0; T.aviso = ''; T.opcoes = 0; }, { t: 22, id: 'ctl-antes' });
  txt(T.opcoes ? 'SENSIBILIDADE E EIXOS' : P.nome, x + 60 + (w - 262) / 2, 74, { t: 20, a: 'center', c: '#e8c890', w: w - 270 });
  bot(x + w - 196, 58, 38, 32, '>', () => { T.perfil = ks[(pi + 1) % ks.length]; T.pag = 0; T.aviso = ''; T.opcoes = 0; }, { t: 22, id: 'ctl-depois' });
  bot(x + w - 150, 58, 136, 32, T.opcoes ? 'BOTÕES' : 'SENSIBILIDADE', () => { T.opcoes = T.opcoes ? 0 : 1; T.aviso = ''; }, { t: 17, c: '#2c4c64', id: 'ctl-opcoes' });
  const b2 = (w - 36) / 2;
  if (T.opcoes) {
    const passo = (n, k, min, max, i) => { const X = x + 14 + (i % 2) * (b2 + 8), Y = 102 + (i >> 1) * 48; txt(n, X + 4, Y + 17, { t: 18, w: b2 - 152 }); bot(X + b2 - 142, Y, 34, 34, '-', () => { cf[k] = cl(cf[k] - 1, min, max); }, { id: k + '-' }); txt(cf[k], X + b2 - 74, Y + 17, { t: 22, a: 'center', c: '#ffe08c' }); bot(X + b2 - 38, Y, 34, 34, '+', () => { cf[k] = cl(cf[k] + 1, min, max); }, { id: k + '+' }); };
    const liga = (n, k, i) => bot(x + 14 + (i % 2) * (b2 + 8), 102 + (i >> 1) * 48, b2, 36, n + ': ' + (cf[k] ? 'sim' : 'não'), () => { cf[k] = cf[k] ? 0 : 1; if (k === 'vibra' && cf[k]) E.vibra(.7, 220); }, { t: 18, c: cf[k] ? '#7c2434' : '#3c3848', id: 'ctl-' + k });
    if (T.aba === 'controle') { passo('Sensibilidade', 'sens', 1, 10, 0); passo('Zona morta', 'morta', 0, 8, 1); liga('Vibração', 'vibra', 4); } else passo('Sensibilidade do mouse', 'mouse', 0, 10, 0);
    liga('Inverter câmera na horizontal', 'invX', 2); liga('Inverter câmera na vertical', 'invY', 3);
    rodape(1);
    return;
  }
  const por = 8, n = Math.ceil(P.l.length / por), alt = 43;
  P.l.slice(T.pag * por, T.pag * por + por).forEach(([a, nome], i) => {
    const X = x + 14 + (i % 2) * (b2 + 8), Y = 98 + (i >> 1) * alt, cod = E.codigos(T.perfil, a, T.aba), esp = E.captura?.acao === a;
    bot(X, Y, b2, alt - 6, '', () => { T.aviso = ''; E.pedeBotao(T.aba, c => { if (!c) { T.aviso = 'Nada foi trocado.'; T.cor = '#c8c0cc'; return; } const t = E.remapeia(T.perfil, a, T.aba, c); som('ok'); T.aviso = !t ? nome + ' agora é ' + E.rotulo(c) + '.' : t[1] === 'troca' ? E.rotulo(c) + ' já era ' + t[0] + '. Os dois foram trocados.' : E.rotulo(c) + ' também era ' + t[0] + ', que ficou com o outro botão dela.'; T.cor = t ? '#ffd76a' : '#b6ecc0'; }); if (E.captura) E.captura.acao = a; }, { id: 'ctl-a-' + a, c: esp ? '#7c4824' : '#34303e' });
    txt(nome, X + 12, Y + 17, { t: 18, w: b2 - 122 });
    if (esp) txt(Math.ceil(E.captura.t) + '...', X + b2 - 30, Y + 17, { t: 20, a: 'center', c: '#ffe08c' });
    else { let g = X + b2 - 12; for (const c of cod.slice(0, 2).reverse()) { const l = /^b[0-3]$/.test(c) ? 22 : Math.max(21, larg(E.rotulo(c), 16) + 10); g -= l; E.glifo(c, g, Y + 17, 20); g -= 6; } }
  });
  if (n > 1) bot(x + w - 134, 98 + 4 * alt, 120, 28, 'MAIS AÇÕES', () => { T.pag = (T.pag + 1) % n; }, { t: 16, id: 'ctl-mais' });
  txt(E.captura ? (T.aba === 'controle' ? 'Aperte o botão novo no controle. Esc cancela.' : 'Aperte a tecla ou o botão do mouse. Esc cancela.') : T.aviso || (T.aba === 'controle' && !E.temControle() ? 'Conecte um controle por Bluetooth ou cabo para trocar os botões.' : 'Escolha uma ação para trocar o botão.'), x + 18, 98 + 4 * alt + 14, { t: 16, c: E.captura ? '#ffe08c' : T.aviso ? T.cor : '#a8a0b0', w: w - 170 });
  rodape(1);
}
