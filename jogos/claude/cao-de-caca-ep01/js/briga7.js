// EPs 07 e 08 — brigas de rua: homens comuns com quatro jeitos de lutar, o Bêbado e os golpes do Brayan. Ninguém morre: quem perde fica no chão, reclamando.
const homem7 = (f, hp, v, d, pre, o = {}) => ({ hp, v, d, pre, al: { A: 40, B: 48, C: 38, D: 42 }[f], f7: f, ...o });  // A boxe, B chutes, C agarra e empurra, D de qualquer jeito
Object.assign(TIPO, { a1: homem7('A', 134, 66, 10, .46), a2: homem7('C', 210, 52, 14, .62, { soco: 1, peso: .5 }), a3: homem7('B', 146, 62, 11, .5), a4: homem7('D', 162, 60, 11, .54),
  h1: homem7('D', 172, 62, 10, .52), h2: homem7('A', 134, 70, 9, .44), h3: homem7('C', 218, 50, 13, .64, { soco: 1, peso: .45 }), h4: homem7('B', 122, 74, 9, .46), h5: homem7('D', 134, 64, 9, .52), h6: homem7('A', 128, 68, 9, .46), h7: homem7('C', 198, 52, 13, .62, { soco: 1, peso: .55 }), h8: homem7('B', 124, 72, 9, .48), beb: { hp: 840, v: 64, al: 48, chefe: 1, ia: 1, r: 11, fases: [.5] } });
function defende7(L, e, d, cai, ux, uy) {  // guarda alta contra soco; chute abre a guarda
  if (e.st === 'bloq7') { if (L.j.g && L.j.g[0] === 'c' || cai) { muda(e, 'tonto'); e.dur = .9; aviso(L, 'abriu', { x: e.x, y: e.y }); return 0; } e.t = Math.min(e.t, .16); aviso(L, 'bloqueou', { x: e.x - ux * 10, y: e.y - uy * 8, e }); L.para = .04; e.hp = Math.max(1, e.hp - Math.round(d * .15)); return 1; }
  if (e.st !== 'anda' || cai || (e.gd7 || 0) > L.t || Math.random() > .24) return 0; e.gd7 = L.t + 3; muda(e, 'bloq7'); olha(e, -ux, -uy); aviso(L, 'bloqueou', { x: e.x - ux * 10, y: e.y - uy * 8, e }); L.para = .04; return 1;
}
function roda7(L) {  // quem está longe espera a vez: só quatro cercam de perto
  const v = L.ini.filter(e => e.T.f7 && e.hp > 0); if (v.length < 5) { v.forEach(e => { e.longe = 0; }); return; } v.map(e => [ate(e, L.j) - (e.longe ? 0 : 26), e]).sort((a, b) => a[0] - b[0]).forEach(([, e], i) => { e.longe = i > 3 ? 116 + i * 6 : 0; });
}
function pose7(e) {
  const t = e.t, g = e.gp || 0; switch (e.st) { case 'entra': case 'anda': return e.mov > 88 ? correP(e.an) : e.mov > 30 ? passoP(e.an, 8) : e.longe && (tempo * .7 + e.gira) % 3 < 1 ? 'go' : (tempo * 2.6 + e.gira * .3) % 1 < .5 ? 'gd0' : 'gd1'; case 'prepara': return 'wi' + g; case 'ataca': return 'at' + g; case 'bloq7': return 'bl'; case 'dor': return t < .16 ? 'hu' : 'hu2'; case 'voa': return 'q'; case 'tonto': return t % .5 < .25 ? 'to0' : 'to1'; case 'chao': return t < .5 ? 'ca' : 'jo'; case 'caido': return t < 3.2 || e.gira < 0 ? 'ca' : 'cho'; } return 'gd0';
}
// ---- o Bêbado: ninguém sabe o que ele vai fazer, nem ele ----
DADOS6.beb = { nome: 'O BÊBADO', arte: 'ESTILO NENHUM', dif: 2, cor: '#c09a48', mus: 'bebado7' };
MOV6.beb = {
  tropeca: [{ p: 's0', q: ['tp0', 'tp1', 'tp2', 'tp1', 'tp2'], pre: .62, at: .52, pos: .2, t: 'linha', al: 150, lar: 17, d: 12, v: 270, f: 1, erra: 1.6, s: 'corre' }], giro: [{ p: 'so0', q: ['gi0', 'gi1', 'gi2', 'gi3', 'gi0', 'gi1', 'gi2', 'gi3'], pre: .58, at: .74, pos: .1, t: 'circ', al: 58, d: 11, f: 1, cansa: 1.5, s: 'gira' }],
  barriga: [{ p: 'ba0', q: 'ba1', pre: .44, at: .18, pos: .42, t: 'arco', al: 50, d: 12, v: 170, f: 1 }], soco: [{ p: 'so0', q: 'so1', pre: .56, at: .16, pos: .5, t: 'arco', al: 54, d: 13, v: 130, f: 1 }], dois: [{ p: 'gr1', q: 'le', pre: .4, at: .13, pos: .1, t: 'arco', al: 46, d: 7, v: 90 }, { p: 'so0', q: 'so1', pre: .34, at: .16, pos: .46, t: 'arco', al: 54, d: 12, v: 120, f: 1 }],
  cochilo: [{ p: ['do0', 'do2', 'do0', 'do2'], q: 'do1', pre: 1.05, at: .2, pos: .5, t: 'arco', al: 50, d: 14, v: 150, f: 1 }], chinelo: [{ p: ['ch0', 'ch0', 'ch1'], q: 'ch2', pre: .74, at: .12, pos: .34, t: 'nada', lanca: 1 }], chinelos: [{ p: ['ch0', 'ch1'], q: 'ch2', pre: .7, at: .12, pos: .1, t: 'nada', lanca: 1 }, { p: ['ch0', 'ch1'], q: 'ch2', pre: .4, at: .12, pos: .3, t: 'nada', lanca: 1 }] };
IA6.beb = { espera: [.5, 1.05], anda(L, e, dx, dy, d, dt) { const s = Math.sin(e.t * 2.3 + e.an0), a = Math.atan2(dy, dx) + s * (d > 70 ? .8 : 1.6), v = e.T.v * (e.fase ? 1.3 : 1) * (.6 + Math.abs(Math.cos(e.t * 2.3)) * .7); if (d > 44) vaiPara(L, e, e.x + Math.cos(a) * 40, e.y + Math.sin(a) * 34, v, dt); e.po = 'b' + Math.floor(e.t * 4.6) % 4; if ((e.hic = (e.hic ?? 2) - dt) < 0) { e.hic = rnd(2.6, 4.6); grita(L, e, sorteia(['Hic!', 'Hic...', 'Ô!', 'Cadê?'])); } },
  decide(L, e, d) { const o = d < 60 ? ['barriga', 'soco', 'giro', 'cochilo', 'dois'] : d < 130 ? ['tropeca', 'chinelo', 'giro'] : ['chinelo', 'tropeca']; if (e.fase) o.push(d < 60 ? 'dois' : 'chinelos'); return sorteia(o.filter(q => q !== e.ult)); }, provoca: ['Cê sabe quem eu SOU?!', 'Fica parado, loirinho!', 'Tem DOIS de você!', 'Eu luto... hic... caratê!', 'Meu cunhado é SÍNDICO!'], pp: ['gr0', 'gr1'] };
function lanca7(L, e) { const j = L.j, n = ate(e, j) || 1, v = 190 + e.fase * 26; L.proj.push({ x: e.x + e.ux * 14, y: e.y + e.uy * 10, z: 24, vx: (j.x - e.x) / n * v, vy: (j.y - e.y) / n * v, d: 9, t: 0, n: 'chinelo7' }); aviso(L, 'lanca'); }
// ---- Brayan: aprendeu com os mesmos professores do 17, mas briga com raiva e com pressa ----
const ARTES7 = [['CRUZADO', 'cz'], ['CABEÇADA', 'cb'], ['JOELHADA', 'jo1'], ['GANCHO', 'gn'], ['VOADORA', 'vo'], ['BICUDA', 'pi1']], PBR = { s1: ['g1', 'jb', .03], s2: ['cz0', 'cz', .03], s3: ['gn0', 'gn', .03], s4: ['up0', 'up', .08], c1: ['jo0', 'jo1', .06], c2: ['pi0', 'pi1', .07] };
function poseBra(j) {
  const lut = MODO === 'luta'; if (cena.pB && cena.pB[1] > tempo) return cena.pB[0]; if (j.st === 'livre') { if (j.mov > 8) { j.par = 0; return lut ? (j.mov > 62 ? correP(j.an * .95) : passoP(j.an, 8)) : (cena.tel ? 'wt' : 'wp') + Math.floor(j.an * 8) % 4; } j.par = (j.par || 0) + 1 / 60; if (lut) return tempo * 3 % 1 < .5 ? 'g0' : 'g1'; if (cena.tel) return tempo % 5 > 4 ? 'tl2' : 'tel'; const q = j.par % 9; return q < 3.4 ? 'bo' : q < 7 ? (tempo * 2.6 % 1 < .5 ? 'im0' : 'im1') : q < 8 ? 'mc' : 'bo'; }  // parado: mãos no bolso, depois bate o pé de impaciência
  if (j.st === 'golpe') { const p = PBR[j.g]; return j.t < p[2] ? p[0] : p[1]; } if (j.st === 'foco') return j.pose || 'g0'; return { defesa: 'bl', esquiva: j.t < .2 ? 'es0' : 'es1', dor: j.t < .2 ? 'hu' : 'hu2', voa: 'hu', chao: 'ca', caiu: j.z > 0 ? 'hu' : 'ca' }[j.st] || 'bo';
}
// ---- avisos e painel fora do octógono ----
function aviso7(v) {
  const e = v.e; switch (v.k) { case 'grita': fx('num', { x: e.x, y: e.y, z: 62, d: 1.5, s: v.s, t2: 23, c: '#ffe0a0' }); Voz.som(e.k); break; case 'aberto6': dizer({ 'ABERTO!': 'ELE CAIU SOZINHO!', 'SEM FÔLEGO!': 'TONTO DE TANTO GIRAR!' }[v.s] || v.s); som('mola'); fx('anel', { x: e.x, y: e.y, z: 20, r: 34, d: .4, c: '#ffe070' }); break;
    case 'fase6': NOTA.t = 0; brilho = .25; treme(4, .4); som('louco'); fx('anel', { x: e.x, y: e.y, z: 14, r: 90, d: .6, c: DADOS6[e.k].cor }); fx('num', { x: e.x, y: e.y, z: 66, d: 2.4, s: 'AGORA EU FIQUEI SÓBRIO!', t2: 24, c: '#fff0c8' }); break; }
}
function conta7() {  // quantos já caíram
  const n = L.conta, k = L.ini.filter(e => e.hp <= 0).length; if (k !== L.contK) { if (L.contK != null && k) L.contT = tempo; L.contK = k; } const p = Math.max(0, 1 - (tempo - (L.contT ?? -9)) * 3), x = VW - 62; txt(k + ' / ' + n, x, 18, { t: p > .1 ? 30 : 26, a: 'right', c: p > .1 ? '#ffd860' : '#fff' }); txt('DERROTADOS', x - 62, 19, { t: 16, a: 'right', c: '#c8c0cc' }); for (let i = 0; i < n; i++) { const X = x - n * 13 + i * 13; cx.fillStyle = '#0c0a12'; cx.fillRect(X, 34, 11, 8); cx.fillStyle = i < k ? '#c02c44' : '#4c4654'; cx.fillRect(X + 1, 35, 9, 6); }
}
const cairam7 = () => L.ini.map(e => ({ e: e.k, x: e.x, y: e.y, d: e.dir, g: e.gira }));
