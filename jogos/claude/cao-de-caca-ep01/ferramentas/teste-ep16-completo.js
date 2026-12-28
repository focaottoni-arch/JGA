// Joga o EP 03 da Temporada 2 inteiro (menu, cheat, 5 capítulos) e guarda fotos na pasta temporária.
// Uso: node ferramentas/teste-ep16-completo.js [largura] [pasta com index.html, por exemplo os assets extraídos do APK]
// Variáveis: DE=0..4 capítulo de partida · ORDEM=quadra,mesa,... ordem das pistas (sem ela, sorteia) · CESTAS=5 começa a partida de basquete com esse placar · MAX segundos de jogo
const {chromium}=require('playwright'),fs=require('fs');const W=+process.argv[2]||800,PASTA=require('path').resolve(process.argv[3]||__dirname+'/..'),out=require('path').join(require('os').tmpdir(),'ep16-'+W);fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:W,height:360},hasTouch:true}),er=[];p.on('pageerror',x=>er.push(x.stack.slice(0,500)));p.on('console',m=>m.type()==='error'&&er.push(m.text()));p.on('requestfailed',r=>er.push('falhou '+r.url()));
await p.addInitScript(()=>{window.requestAnimationFrame=()=>1});await p.goto('file://'+PASTA+'/index.html');await p.waitForTimeout(2500);
let n=0;const foto=async s=>p.screenshot({path:`${out}/${String(n++).padStart(2,'0')}-${s}.jpg`,type:'jpeg',quality:80});
const anda=k=>p.evaluate(k=>{window.T??=performance.now();for(let i=0;i<k;i++){window.bot0&&bot0();T+=1000/30;quadro(T)}return{k:ROT?ROT.k:'menu',m:MODO,r:S.eps[16]?.relogio,b:S.eps[16]?.busca}},k);
await anda(30);await foto('menu');const hits=()=>p.evaluate(()=>HIT.map(h=>h.id+''));console.log('menu',await hits());
const toca=async id=>{const r=await p.evaluate(id=>{const h=HIT.find(h=>h.id===id);return h&&[(h.x+h.w/2)*innerHeight/360,(h.y+h.h/2)*innerHeight/360]},id);if(!r)throw Error('sem botão '+id+' em '+await hits());await p.touchscreen.tap(...r);await anda(10);await p.waitForTimeout(100);await anda(10)};
await toca('AJUSTES');await foto('ajustes');await toca('lib');await foto('liberado');await toca('VOLTAR');await foto('menu2');console.log('depois',await hits());
if(process.argv[4])return b.close();
await p.evaluate(({de,cestas,ordem})=>{window.bt={q:0,ordem,cestas};const i=EPISODIOS.findIndex(e=>e.n===16);if(de>2)S.eps[16]={...S.eps[16],parte01:1,relogio:PRAZO16,relogioV:3,max:4};abreEp(i,de);
window.bot0=()=>{const t=window.bt;t.q++;C.dx=C.dy=0;STK={cx:84,cy:280};
if(VOZ.atual){const v=VOZ.atual;if(v.op&&v.n>=v.s.length&&v.r==null){v.r=t.alvo==='caderno'&&(t.iv=(t.iv||0)+1)===1?1:0;v.fim=1}else if(!v.tv&&!v.op&&v.n>=v.s.length&&t.q%6===0)v.fim=1;return}
if(MODO==='escalada16'){const r=ROT.q&&ROT.q.ritmo;if(r&&!r.resolvido&&!r.fim&&Math.abs(r.t-r.alvo)<.04)ROT.q.pulsa(r.espera);return}
if(MODO==='luta'&&L){const j=L.j,e=L.ini.find(i=>i.hp>0);if(!e)return;const m=Math.hypot(e.x-j.x,e.y-j.y)||1;if(m>42){C.dx=(e.x-j.x)/m;C.dy=(e.y-j.y)/m}if((e.tel||e.st==='prepara')&&Math.random()<.12)C.esq=1;else if(t.q%7===0)C.soco=1;return}
const B=S.eps[16]?.busca;t.alvo=!B?'':t.ordem.find(i=>!B.pistas[i])||'edgar16';
const usa=id=>{const h=HIT.findLast(h=>h.id===id);if(h)h.f(h.x+h.w/2,h.y+h.h/2);return!!h};
if(MODO==='pista16'){if(t.q%12)return;t.p=(t.p||0)+1;const A={mesa:['mesa-livro','mesa-caneca','mesa-marca','mesa-pano'],documentos:['fichaDepois','fichaDepois','fichaDepois','fichaEsta'],bilhete:[0,1,2,3,4,5].flatMap(i=>['frag'+i,'vaga'+i])}[t.alvo]||[];const id=A[t.p-1];if(id&&!usa(id))t.p--;return}t.p=0;
if(MODO==='basquete16'){const Q=ROT.q?.Q;if(!Q)return;const{a,b}=Q,n=(x,y)=>{const k=Math.hypot(x,y)||1;if(k>4){C.dx=x/k;C.dy=y/k}},on={};
 if(Q.dono==='a'){const d=Math.hypot(a.x,a.y),m=marcacao16(Q,a);if(a.ac==='arma')on.gbqArremesso=a.barra<t.sol;else{if(Q.t<.05)t.lado=Math.random()<.5?-1:1;n(t.lado*(m>.3?70:20)-a.x,70-a.y);on.gbqCorrer=1;if(m>.6&&Math.random()<.08)on.gbqDrible=1;if(podeEnterrar16(a)&&Math.random()<.2)on.gbqEnterrada=1;if((d<115&&m<.5&&Math.random()<.15)||Q.t>5){on.gbqArremesso=1;t.sol=IDEAL_X1+(Math.random()-.5)*.08}}}
 else if(Q.dono==='b'){const d=Math.hypot(b.x,b.y)||1;n(b.x-b.x/d*24-a.x,b.y-b.y/d*24-a.y);on.gbqMarcar=1;if(b.ac==='arma'&&b.barra>.55&&Math.random()<.08)on.gbqBloquear=1;if(Math.random()<.01)on.gbqRoubar=1}else{n(Q.bola.x-a.x,Q.bola.y-a.y);on.gbqCorrer=1}
 for(const id of['gbqArremesso','gbqCorrer','gbqDrible','gbqEnterrada','gbqMarcar','gbqBloquear','gbqRoubar']){const h=on[id]&&HIT.find(h=>h.id===id);if(h)DEDOS.set('f'+id,{id,x:h.x+h.w/2,y:h.y+h.h/2});else DEDOS.delete('f'+id)}return}
if(MODO==='anda'&&L&&ROT.k==='16.4'){for(const k of[...DEDOS.keys()])if(String(k)[0]==='f')DEDOS.delete(k);const j=L.j,g=e=>cena.at.find(x=>x.e===e),q=t.alvo,at=q==='quadra'?g('preso16'):q==='edgar16'?g('edgar16'):0;
 if(q==='quadra'&&+t.cestas&&!t.ja){t.ja=1;B.quadra={...(B.quadra||{}),a:+t.cestas,b:0,posse:'a',derrotas:0}}
 const a=at?(q==='edgar16'?[at.x-43,at.y+22]:[at.x,at.y+22]):{mesa:[1359,712],bilhete:[1284,640],documentos:[624,482],caderno:[184,744],quadra:[862,840],edgar16:[1359,712]}[q];
 const d0=Math.hypot(a[0]-j.x,a[1]-j.y);if(cena.acao&&d0<24&&t.q%10===0)C.ok=1;if(t.cam&&t.q%10&&t.alvo===t.ant){}else{t.ant=t.alvo;const portas=new Set(PREDIO16.portas.map(p=>p.s.join())),sol=L.sol;L.sol=sol.filter(s=>!portas.has(s.join()));
 const P=4,w=Math.ceil(L.w/P),h=Math.ceil(L.h/P),k=(x,y)=>y*w+x,de=new Int32Array(w*h).fill(-1),S0=k(Math.round(j.x/P),Math.round(j.y/P)),Q=[S0];de[S0]=S0;let me=S0,D=1e9;for(let i=0;i<Q.length;i++){const c=Q[i],x=c%w,y=c/w|0,d=Math.hypot(x*P-a[0],y*P-a[1]);if(d<D){D=d;me=c}if(D<6)break;for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1]]){const X=x+u,Y=y+v;if(X<0||Y<0||X>=w||Y>=h)continue;const n=k(X,Y);if(de[n]<0&&!bate(L,X*P,Y*P+.6)){de[n]=c;Q.push(n)}}}
 L.sol=sol;t.cam=[];for(let c=me;c!==S0;c=de[c])t.cam.unshift([c%w*P,(c/w|0)*P])}
 while(t.cam.length>1&&Math.hypot(t.cam[0][0]-j.x,t.cam[0][1]-j.y)<7)t.cam.shift();const c0=t.cam[0];if(c0){const dx=c0[0]-j.x,dy=c0[1]-j.y,n=Math.hypot(dx,dy)||1;if(n>2){C.dx=dx/n;C.dy=dy/n}}}
}},{de:+process.env.DE||0,cestas:process.env.CESTAS||0,ordem:process.env.ORDEM?.split(',')||['caderno','mesa','bilhete','documentos','quadra'].sort(()=>Math.random()-.5)});console.log('ordem',await p.evaluate(()=>bt.ordem.join()));
let ult='',tq=0,jogo=0,tr='';while(jogo<+(process.env.MAX||700)){const r=await anda(15);jogo+=.5;tq++;await p.waitForTimeout(8);const e=r.k+r.m+(r.b?r.b.local+Object.keys(r.b.pistas):'');if(e!==ult||tq%12===0){if(e!==ult)tr+=`\n${jogo}s ${r.k} ${r.m} relogio=${r.r} ${r.b?r.b.local+' '+Object.keys(r.b.pistas):''}`;ult=e;await foto(r.k+'-'+r.m)}if(r.k==='menu'||er.length>4)break}
console.log('jogo',jogo,tr);console.log(await p.evaluate(()=>JSON.stringify(S.eps[16])));
const sv=await p.evaluate(()=>localStorage.getItem(CHV));console.log('salvo',!!sv);console.log(er.length?'ERROS '+er.join('\n'):'sem erros');await b.close()})().catch(e=>{console.log('FALHA',e);process.exit(1)})
