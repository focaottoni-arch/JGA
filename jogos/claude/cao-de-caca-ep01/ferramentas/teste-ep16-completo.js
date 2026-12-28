// Joga o EP 03 da Temporada 2 inteiro (menu, cheat, 5 capítulos) e guarda fotos na pasta temporária.
// Uso: node ferramentas/teste-ep16-completo.js [largura] [pasta com index.html, por exemplo os assets extraídos do APK]
const {chromium}=require('playwright'),fs=require('fs');const W=+process.argv[2]||800,PASTA=require('path').resolve(process.argv[3]||__dirname+'/..'),out=require('path').join(require('os').tmpdir(),'ep16-'+W);fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:W,height:360},hasTouch:true}),er=[];p.on('pageerror',x=>er.push(x.stack.slice(0,500)));p.on('console',m=>m.type()==='error'&&er.push(m.text()));p.on('requestfailed',r=>er.push('falhou '+r.url()));
await p.addInitScript(()=>{window.requestAnimationFrame=()=>1});await p.goto('file://'+PASTA+'/index.html');await p.waitForTimeout(2500);
let n=0;const foto=async s=>p.screenshot({path:`${out}/${String(n++).padStart(2,'0')}-${s}.jpg`,type:'jpeg',quality:80});
const anda=k=>p.evaluate(k=>{window.T??=performance.now();for(let i=0;i<k;i++){window.bot0&&bot0();T+=1000/30;quadro(T)}return{k:ROT?ROT.k:'menu',m:MODO,r:S.eps[16]?.relogio,b:S.eps[16]?.busca}},k);
await anda(30);await foto('menu');const hits=()=>p.evaluate(()=>HIT.map(h=>h.id+''));console.log('menu',await hits());
const toca=async id=>{const r=await p.evaluate(id=>{const h=HIT.find(h=>h.id===id);return h&&[(h.x+h.w/2)*innerHeight/360,(h.y+h.h/2)*innerHeight/360]},id);if(!r)throw Error('sem botão '+id+' em '+await hits());await p.touchscreen.tap(...r);await anda(10);await p.waitForTimeout(100);await anda(10)};
await toca('AJUSTES');await foto('ajustes');await toca('lib');await foto('liberado');await toca('VOLTAR');await foto('menu2');console.log('depois',await hits());
if(process.argv[4])return b.close();
await p.evaluate(()=>{const i=EPISODIOS.findIndex(e=>e.n===16);console.log(epAberto(i));abreEp(i,0);
window.bot0=()=>{const t=window.bt||(window.bt={q:0});t.q++;C.dx=C.dy=0;STK={cx:84,cy:280};
if(VOZ.atual){const v=VOZ.atual;if(v.op&&v.n>=v.s.length&&v.r==null){v.r=0;v.fim=1}else if(!v.tv&&!v.op&&v.n>=v.s.length&&t.q%6===0)v.fim=1;return}
if(MODO==='escalada16'){const r=ROT.q&&ROT.q.ritmo;if(r&&!r.resolvido&&!r.fim&&Math.abs(r.t-r.alvo)<.04)ROT.q.pulsa(r.espera);return}
if(MODO==='luta'&&L){const j=L.j,e=L.ini.find(i=>i.hp>0);if(!e)return;const m=Math.hypot(e.x-j.x,e.y-j.y)||1;if(m>42){C.dx=(e.x-j.x)/m;C.dy=(e.y-j.y)/m}if((e.tel||e.st==='prepara')&&Math.random()<.12)C.esq=1;else if(t.q%7===0)C.soco=1;return}
if(MODO==='anda'&&L&&ROT.k==='16.4'){const B=S.eps[16].busca,j=L.j;
 const falta=!t.passeio?null:!B.pistas.caderno?'refeitorio':!B.pistas.mesa?'celas':'biblioteca';t.vai??=['patio','administracao','academia','entrada'];if(!falta&&t.vai[0]===B.local){t.vai.shift();if(!t.vai.length)t.passeio=1}
 const id={refeitorio:'ivo16',celas:'nilo16',biblioteca:'edgar16'}[falta],g=falta&&PESSOAS_INTERIOR16[falta].find(x=>x.id===id),at=cena.at.find(x=>x.e===id)||g,a=!falta?CHEGADA16[t.vai[0]||'galeria']:falta==='biblioteca'?[g.x-43,g.y+22]:[at.x,at.y+24];
 const d0=Math.hypot(a[0]-j.x,a[1]-j.y);if(falta&&cena.acao&&d0<30&&t.q%10===0)C.ok=1;const portas=new Set(PREDIO16.portas.map(p=>p.s.join())),sol=L.sol;L.sol=sol.filter(s=>!portas.has(s.join()));
 const P=8,w=Math.ceil(L.w/P),h=Math.ceil(L.h/P),k=(x,y)=>y*w+x,de=new Int32Array(w*h).fill(-1),S0=k(Math.round(j.x/P),Math.round(j.y/P)),Q=[S0];de[S0]=S0;let me=S0,D=1e9;for(let i=0;i<Q.length;i++){const c=Q[i],x=c%w,y=c/w|0,d=Math.hypot(x*P-a[0],y*P-a[1]);if(d<D){D=d;me=c}for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1]]){const X=x+u,Y=y+v;if(X<0||Y<0||X>=w||Y>=h)continue;const n=k(X,Y);if(de[n]<0&&!bate(L,X*P,Y*P+.6)){de[n]=c;Q.push(n)}}}
 L.sol=sol;t.D=D;const cam=[];for(let c=me;c!==S0;c=de[c])cam.unshift([c%w*P,(c/w|0)*P]);while(cam.length>1&&Math.hypot(cam[0][0]-j.x,cam[0][1]-j.y)<7)cam.shift();const q=cam[0];if(q){const dx=q[0]-j.x,dy=q[1]-j.y,n=Math.hypot(dx,dy)||1;if(n>2){C.dx=dx/n;C.dy=dy/n}}}
}});
let ult='',tq=0,jogo=0,tr='';while(jogo<+(process.env.MAX||700)){const r=await anda(15);jogo+=.5;tq++;await p.waitForTimeout(8);const e=r.k+r.m+(r.b?r.b.local+Object.keys(r.b.pistas):'');if(e!==ult||tq%12===0){if(e!==ult)tr+=`\n${jogo}s ${r.k} ${r.m} relogio=${r.r} ${r.b?r.b.local+' '+Object.keys(r.b.pistas):''}`;ult=e;await foto(r.k+'-'+r.m)}if(r.k==='menu'||er.length>4)break}
console.log('jogo',jogo,tr);console.log(await p.evaluate(()=>JSON.stringify(S.eps[16])));
const sv=await p.evaluate(()=>localStorage.getItem(CHV));console.log('salvo',!!sv);console.log(er.length?'ERROS '+er.join('\n'):'sem erros');await b.close()})().catch(e=>{console.log('FALHA',e);process.exit(1)})
