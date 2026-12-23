"use strict";
const $ = id => document.getElementById(id);
const canvas = document.querySelector("canvas"), c = canvas.getContext("2d");
const W=240,H=280,TAU=Math.PI*2;
const CHAPTERS=[
 {name:"Doca de Serviço",color:"#78ebbc",floor:"#1c3435",line:"#294442",spawns:"sssfsfs"},
 {name:"Galeria de Cargas",color:"#f1be75",floor:"#38313a",line:"#493e42",spawns:"sfsrffsrfs"},
 {name:"Câmara de Reatores",color:"#a3b4f7",floor:"#262f47",line:"#343c56",spawns:"rsfrsffrsrsff"},
 {name:"Anel de Contenção",color:"#ed92bf",floor:"#392f45",line:"#473b55",spawns:"rfsrffsrfrssrfs"},
 {name:"Núcleo Blindado",color:"#ffa07a",floor:"#392b33",line:"#493744",spawns:"B"}
];
const types={
 s:{hp:2,r:7,speed:29,score:90,color:"#f5ad64"},
 f:{hp:3,r:8,speed:20,score:145,color:"#ba9bf8"},
 r:{hp:4,r:9,speed:23,score:200,color:"#f17f95"},
 B:{hp:44,r:18,speed:17,score:1300,color:"#ffab77"}
};
let mode="title",sector=0,score=0,record=0,combo=0,comboTime=0;
let hero,enemies=[],shots=[],bits=[],drops=[],tick=0,hitStop=0,announce=0,shake=0;
let age=0,cursor=0,nextSpawn=0,seed=11,reflected=0,elapsed=0;
let cooldownPulse=2.9,multiShot=false,noDamage=true,repair=0;
let audio=null,sound=false;
let clock=0,last=0,accum=0,hudAt=0;
let stickX=0,stickY=0,padPointer=null;
const held=new Set(),clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
const rr=()=>((seed=(seed*1664525+1013904223)>>>0)/4294967296);
try{record=Number(localStorage.getItem("pulso-zero-record"))||0}catch{}
function tone(from,to,length=.12,shape="triangle",volume=.035){
 if(!sound||audio?.state!=="running")return;
 const osc=audio.createOscillator(),gain=audio.createGain(),now=audio.currentTime;
 osc.type=shape;osc.frequency.setValueAtTime(from,now);osc.frequency.exponentialRampToValueAtTime(to,now+length);
 gain.gain.setValueAtTime(volume,now);gain.gain.exponentialRampToValueAtTime(.0001,now+length);
 osc.connect(gain).connect(audio.destination);osc.onended=()=>{osc.disconnect();gain.disconnect()};
 osc.start();osc.stop(now+length);
}
function setSignal(text,seconds=1.55){const node=$("signal");node.textContent=text;node.hidden=false;announce=seconds}
function controlsClear(){held.clear();padPointer=null;stickX=stickY=0;$("stick").style.transform=""}
function overlay(tag,title,copy,button){
 $("tag").textContent=tag;$("overlay-title").innerHTML=title;$("caption").textContent=copy;$("overlay").hidden=false;
 $("choices").hidden=true;$("launch").hidden=!button;
 if(button){$("launch").textContent=button;$("launch").focus({preventScroll:true})}
 $("pause").disabled=!(mode==="play"||mode==="pause");
}
function reset(){
 seed=733;sector=0;score=0;combo=0;elapsed=0;reflected=0;repair=0;
 cooldownPulse=2.9;multiShot=false;
 hero={x:120,y:238,r:7,hp:5,dx:0,dy:-1,fire:.16,pulse:0,dash:0,burst:0,glow:0,shield:0,face:-Math.PI/2};
 begin();
}
function begin(){
 enemies=[];shots=[];bits=[];drops=[];age=0;cursor=0;nextSpawn=.60;noDamage=true;combo=0;comboTime=0;
 Object.assign(hero,{x:120,y:238,fire:.16,pulse:0,dash:0,burst:0,shield:0,glow:0});
 controlsClear();mode="play";$("overlay").hidden=true;$("pause").disabled=false;document.activeElement?.blur();
 setSignal(CHAPTERS[sector].name+(sector===4?" · CHEFE":""),1.85);hud();
}
function remember(){
 if(score<=record)return false;
 record=score;
 try{localStorage.setItem("pulso-zero-record",String(score))}catch{}
 return true;
}
const perks=[
 {name:"Capacitor rápido",detail:"Pulso recarrega 20% mais rápido.",do:()=>{cooldownPulse*=.8}},
 {name:"Canhão duplo",detail:"Dispara dois raios sempre que houver um alvo.",do:()=>{multiShot=true}},
 {name:"Kit de reparo",detail:"Recupera 2 de casco e repara mais 1 no setor seguinte.",do:()=>{hero.hp=Math.min(5,hero.hp+2);repair=1}}
];
function cleared(){
 if(noDamage)score+=300;
 controlsClear();hud();
 if(sector===CHAPTERS.length-1){
  mode="won";overlay(remember()?"NOVO RECORDE":"MISSÃO CONCLUÍDA","ESTAÇÃO<br><em>SALVA</em>",score+" pontos · "+reflected+" disparos rebatidos","Jogar de novo");
  tone(390,780,.65,"sine",.10);return;
 }
 mode="upgrade";overlay("SETOR LIMPO","ESCOLHA<br><em>UM REFORÇO</em>","Prepare a nave para o próximo setor.",null);
 const area=$("choices");area.hidden=false;
 area.replaceChildren(...perks.filter((perk,i)=>i!==1||!multiShot).map(perk=>{
  const button=document.createElement("button"), detail=document.createElement("small");
  button.type="button";button.textContent=perk.name;detail.textContent=perk.detail;button.append(detail);
  button.addEventListener("click",()=>{
   if(mode!=="upgrade")return;
   hero.hp=Math.min(5,hero.hp+repair);repair=0;
   perk.do();sector++;begin();
  });return button;
 }));
 area.firstElementChild?.focus({preventScroll:true});tone(320,658,.36,"triangle",.07);
}
function death(){
 mode="lost";controlsClear();overlay(remember()?"RECORDE BATIDO":"SINAL PERDIDO","NAVE<br><em>FORA DO AR</em>",score+" pontos · recorde "+record,"Tentar de novo");
 tone(150,35,.55,"sawtooth",.06);
}
function togglePause(){
 if(mode==="play"){
  mode="pause";controlsClear();overlay("PAUSA","SINAL<br><em>EM ESPERA</em>","A estação espera por você.","Continuar");
 }else if(mode==="pause"){mode="play";$("overlay").hidden=true;document.activeElement?.blur()}
}
function hud(){
 if(!hero)return;
 $("health").textContent="▰".repeat(hero.hp)+"▱".repeat(5-hero.hp);$("health").ariaLabel="Casco "+hero.hp+" de 5";
 $("sector").textContent="0"+(sector+1)+" / 05";$("score").textContent=String(score).padStart(6,"0");
 function meter(action,time,max){
  $(action+"-meter").style.transform="scaleX("+clamp(1-time/max,0,1)+")";
  $(action+"-state").textContent=time>.02?time.toFixed(1).replace(".",",")+" s":"PRONTO";
 }
 meter("pulse",hero.pulse,cooldownPulse);meter("dash",hero.dash,1.65);
 $("hint").textContent=combo>=2&&comboTime>0?"COMBO ×"+combo:"Disparos automáticos · Pulso rebate · Impulso esquiva";
}
function burst(x,y,color,n=9,power=52){
 for(let i=0;i<n;i++){
  const a=rr()*TAU,s=power*(.4+rr()*.9);
  bits.push({x,y,dx:Math.cos(a)*s,dy:Math.sin(a)*s,t:.18+rr()*.39,color});
 }
 if(bits.length>160)bits.splice(0,bits.length-160);
}
function shot(from,angle,speed,friend,kind="normal"){
 if(shots.length>=170)return;
 shots.push({x:from.x,y:from.y,dx:Math.cos(angle)*speed,dy:Math.sin(angle)*speed,friend,kind,t:3.3});
}
function aim(a,b){return Math.atan2(b.y-a.y,b.x-a.x)}
function closest(x){
 let target=null,best=Infinity;
 for(const e of enemies)if(e.hp>0){const d=dist(x,e);if(d<best){best=d;target=e}}
 return target;
}
function moveVector(){
 const dx=Number(held.has("right"))-Number(held.has("left"))+stickX;
 const dy=Number(held.has("down"))-Number(held.has("up"))+stickY;
 const n=Math.max(1,Math.hypot(dx,dy));return [dx/n,dy/n];
}
function dash(){
 if(mode!=="play"||hero.dash>0)return;
 const [dx,dy]=moveVector();if(Math.hypot(dx,dy)>.15){const a=Math.atan2(dy,dx);hero.dx=Math.cos(a);hero.dy=Math.sin(a)}
 hero.dash=1.65;hero.burst=.17;hero.shield=Math.max(.25,hero.shield);
 burst(hero.x,hero.y,"#9cf8d3",7,39);tone(188,487,.16,"triangle",.07);hud();
}
function pulse(){
 if(mode!=="play"||hero.pulse>0)return;
 hero.pulse=cooldownPulse;hero.glow=.28;
 let hits=0;
 for(const b of shots){
  if(b.friend||dist(hero,b)>51)continue;
  const e=closest(b),a=e?aim(b,e):aim(hero,b);
  b.dx=Math.cos(a)*175;b.dy=Math.sin(a)*175;b.friend=true;b.kind="reflect";b.t=2.1;hits++;
  burst(b.x,b.y,"#e8f5a7",3,30);
 }
 for(const e of enemies)if(dist(hero,e)<43+e.r){injure(e,e.type==="B"?2:1);e.x+=Math.cos(aim(hero,e))*6;e.y+=Math.sin(aim(hero,e))*6}
 if(hits){reflected+=hits;score+=hits*35;setSignal(hits===1?"1 disparo rebatido":hits+" disparos rebatidos",.75)}
 burst(hero.x,hero.y,"#8dffcd",17,95);shake=3;tone(190,670,.24,"sine",.10);hud();
}
function spawn(type){
 const side=cursor%4,x=type==="B"?120:side<2?28+rr()*184:side===2?14:226;
 const y=type==="B"?49:side<2?27+rr()*42:70+rr()*142;
 const data=types[type];
 enemies.push({x,y,type,hp:data.hp,max:data.hp,r:data.r,delay:.78+rr()*.95,step:0,age:0,fade:.39,flash:0});
 burst(x,y,data.color,7,29);
}
function injure(e,dmg){
 if(e.hp<=0)return;
 e.hp-=dmg;e.flash=.11;
 if(e.hp>0){burst(e.x,e.y,types[e.type].color,3);return}
 combo=comboTime>0?Math.min(combo+1,8):1;comboTime=2.65;score+=types[e.type].score*combo;
 burst(e.x,e.y,types[e.type].color,e.type==="B"?44:14,e.type==="B"?100:70);
 shake=e.type==="B"?8:2.6;hitStop=e.type==="B"?.13:.035;
 if(e.type!=="B"&&((cursor+enemies.length+score)%6===0)&&drops.length<5)drops.push({x:e.x,y:e.y,t:6});
 tone(e.type==="B"?90:475,e.type==="B"?38:235,.16,"triangle",.05);
}
function harm(){
 if(hero.shield>0)return;
 hero.hp--;hero.shield=1.15;hero.glow=.10;noDamage=false;comboTime=0;shake=5;
 burst(hero.x,hero.y,"#f3a77a",13,56);tone(152,65,.25,"square",.04);hud();
 if(!hero.hp)death();
}
function updateEnemy(e,dt){
 e.fade-=dt;e.flash-=dt;e.age+=dt;
 if(e.fade>0)return;
 const data=types[e.type],a=aim(e,hero),d=dist(e,hero);
 let vx=0,vy=0;
 if(e.type==="s"){vx=Math.cos(a)*data.speed;vy=Math.sin(a)*data.speed}
 if(e.type==="f"){
  const orbit=a+Math.PI/2, direction=d>92?1:d<66?-1:0;
  vx=Math.cos(a)*direction*data.speed+Math.cos(orbit)*8;vy=Math.sin(a)*direction*data.speed+Math.sin(orbit)*8;
 }
 if(e.type==="r"){
  const p=e.age%3.0,rate=p>1.76&&p<2.12?3.7:p>1.36&&p<1.76?.2:1;
  vx=Math.cos(a)*data.speed*rate;vy=Math.sin(a)*data.speed*rate;
 }
 if(e.type==="B"){
  vx=(120+67*Math.sin(e.age*.97)-e.x)*1.13;vy=(68+22*Math.cos(e.age*.8)-e.y)*1.15;
 }
 e.x=clamp(e.x+vx*dt,14,W-14);e.y=clamp(e.y+vy*dt,18,H-18);
 if(d<e.r+hero.r)harm();
 e.delay-=dt;if(e.delay>0)return;
 if(e.type==="f"){
  shot(e,a,57+sector*4,false);e.delay=1.6+rr()*.6;
 }else if(e.type==="r"){
  for(let i=-1;i<=1;i++)shot(e,a+i*.26,65+sector*4,false);
  e.delay=2.65;
 }else if(e.type==="B"){
  const angry=e.hp<e.max*.54;
  if(e.step%2===0){for(let i=0;i<(angry?16:11);i++)shot(e,a+i*TAU/(angry?16:11),angry?79:67,false,"heavy")}
  else for(let i=-2;i<=2;i++)shot(e,a+i*.18,angry?104:86,false,"heavy");
  e.step++;e.delay=angry?1.18:1.62;
 }else e.delay=3;
}
function tickGame(dt){
 if(hitStop>0){hitStop-=dt;return}
 elapsed+=dt;age+=dt;comboTime-=dt;
 hero.shield-=dt;hero.pulse=Math.max(0,hero.pulse-dt);hero.dash=Math.max(0,hero.dash-dt);hero.glow-=dt;
 const [x,y]=moveVector();hero.burst-=dt;
 if(hero.burst>0){
  hero.x+=hero.dx*242*dt;hero.y+=hero.dy*242*dt;
  if(tick%3===0)burst(hero.x,hero.y,"#60ddc5",2,23);
 }else{
  if(Math.hypot(x,y)>.1){const a=Math.atan2(y,x);hero.dx=Math.cos(a);hero.dy=Math.sin(a)}
  hero.x+=x*103*dt;hero.y+=y*103*dt;
 }
 hero.x=clamp(hero.x,12,W-12);hero.y=clamp(hero.y,16,H-13);
 const current=CHAPTERS[sector];
 if(cursor<current.spawns.length&&age>=nextSpawn&&enemies.length<9){
  spawn(current.spawns[cursor++]);nextSpawn=age+(sector===0?.72:Math.max(.40,.69-sector*.07));
 }
 const e=closest(hero);
 hero.fire-=dt;
 if(e&&e.fade<=0){
  hero.face=aim(hero,e);
  if(hero.fire<=0){
   hero.fire=.29;
   shot(hero,hero.face+(multiShot?.08:0),151,true);
   if(multiShot)shot(hero,hero.face-.08,151,true);
   tone(284,181,.08,"sine",.018);
  }
 }
 for(const enemy of enemies)if(enemy.hp>0){updateEnemy(enemy,dt);if(mode!=="play")return}
 for(const b of shots){
  b.x+=b.dx*dt;b.y+=b.dy*dt;b.t-=dt;
  if(b.friend){
   for(const target of enemies)if(target.hp>0&&target.fade<=0&&dist(b,target)<target.r+2){
    injure(target,b.kind==="reflect"?3:1);b.t=0;break;
   }
  }else if(dist(b,hero)<hero.r+2){
   harm();b.t=0;if(mode!=="play")return;
  }
 }
 enemies=enemies.filter(e=>e.hp>0);
 shots=shots.filter(b=>b.t>0&&b.x>-6&&b.x<W+6&&b.y>-6&&b.y<H+6);
 for(const d of drops){
  d.t-=dt;
  if(dist(hero,d)<15){hero.hp=Math.min(5,hero.hp+1);score+=75;d.t=0;tone(487,890,.17,"sine");burst(d.x,d.y,"#95ffc3",9)}
 }
 drops=drops.filter(d=>d.t>0);
 if(cursor===current.spawns.length&&!enemies.length)cleared();
}
const art={
 ship:[
 "......x.x......",".....xx.xx.....",".....xcccx.....","....xcwcwcx....",
 "....xcwwwcx....","..xxxcwcwcxxx..",".xggcccccgggx..","xgggccccccggggx",
 "xhgggxccxggghhx","xgggxcccxxggggx",".xxxcccccxxxx..","...xhxxxhx.....",
 "....xxx.xxx....","....aax.xaa...."
 ],
 s:[
 "...xxxxxx...","..xaalaax...",".xaallllaax.","xaaallllaaax","xaaaassaaaax","xasswwssaax.",
 "xasswwssax..",".xassssax...","..xaaxaax...","..xax.xax...","...x...x...."
 ],
 f:[
 "x..........x",".xx......xx.","..xaaaaxax..",".xaaaxaaaxx.","xaaxwwxaax.x","xaaawwaaaxax",
 "xaaxwwxaax.x",".xaaaxaaaxx.","..xaaaaxax..",".xx......xx.","x..........x"
 ],
 r:[
 ".....xx.....","...xxaaxx...","..xalaalax..",".xalaaalaax.","xalaaaaalaax","xalaassarax.",
 "xalaaWWaaaxx","xalaassaax.x",".xaaaaaaax..","..xxssxxx...","....xx......"
 ],
 B:[
 "........xxxxxxx........","......xxaaalaaaxx......","....xxaallawallaaxx....","...xgggaallallaaagx....",
 "..xgggggaasaaaaagggx...","..xghhgggaaaaagghhgx...","..xghgggasssaaagghgx...","..xggggasswssagggggx...",
 ".xxgggaasswssaaagggxx..","xaaxggaaswwwsaaagxxaax.","xallaxaaswwwsaaaxallax.","xalalxgaaswsaaagxalalx.",
 "xlaaaxggaaaaaggxaxaalx.",".xxxxxgggggggggxxxxx..","...xghghxxxxhghgx.....","...xggxx....xxggx.....",
 "....xx........xx......"
 ]
};
function rect(x,y,w,h,color){c.fillStyle=color;c.fillRect(Math.round(x),Math.round(y),w,h)}
function ring(x,y,r,color,width=1){
 c.beginPath();c.strokeStyle=color;c.lineWidth=width;c.arc(Math.round(x),Math.round(y),r,0,TAU);c.stroke();
}
const spriteCache=new Map();
function sprite(which,x,y,k=1,flash=false){
 const key=which+(flash?"!":"");
 let tile=spriteCache.get(key);
 if(!tile){
  const rows=art[which];
  tile=document.createElement("canvas");tile.width=Math.max(...rows.map(row=>row.length));tile.height=rows.length;
  const paint=tile.getContext("2d"),primary=types[which]?.color??"#7cefd0";
  const colors={x:"#0e171d",a:primary,l:"#ffe5b2",s:"#624563",W:"#fff6c9",w:"#fffcec",c:"#8ff3d0",g:"#466d79",h:"#76a4a2"};
  for(let j=0;j<rows.length;j++)for(let i=0;i<rows[j].length;i++){
   const cell=rows[j][i];if(cell===".")continue;
   paint.fillStyle=flash&&cell!=="x"?"#fff5dc":colors[cell];paint.fillRect(i,j,1,1);
  }
  spriteCache.set(key,tile);
 }
 c.imageSmoothingEnabled=false;
 c.drawImage(tile,Math.round(x-tile.width*k/2),Math.round(y-tile.height*k/2),tile.width*k,tile.height*k);
}
let cached=-1,floorCanvas=null;
function floor(){
 if(cached===sector)return floorCanvas;
 const scheme=CHAPTERS[sector];
 const image=document.createElement("canvas");image.width=W;image.height=H;const paint=image.getContext("2d");
 const box=(x,y,w,h,color)=>{paint.fillStyle=color;paint.fillRect(x,y,w,h)};
 box(0,0,W,H,scheme.floor);
 for(let y=5;y<H;y+=28)for(let x=5;x<W;x+=30){
  box(x,y,27,1,scheme.line);box(x,y,1,22,scheme.line);box(x+4,y+4,1,1,"#819088");
  if((x*3+y*7)%5<2){box(x+11,y+12,9,3,"#3d454b");box(x+11,y+15,7,1,"#101f2b")}
 }
 for(let i=0;i<5;i++){
  box(0,i*58+13,W,3,"#2a3b43");
  for(let j=12;j<W-12;j+=20)box(j,i*58+14,7,1,"#536a63");
 }
 for(const x of [6,228]){
  box(x,0,6,H,"#26313c");box(x+1,5,1,H-10,"#75a99a");
  for(let y=12;y<H-11;y+=19){box(x,y,6,5,"#506465");box(x+1,y+2,2,1,scheme.color)}
 }
 for(const [x,y] of [[24,32],[214,32],[24,240],[214,240]]){
  box(x-9,y-10,18,22,"#26313b");box(x-7,y-7,14,16,"#43545a");box(x-5,y-5,10,9,"#263d40");box(x-3,y-3,6,3,scheme.color);
 }
 for(const [x,y] of [[48,52],[185,52],[48,232],[185,232]]){
  box(x,y,8,1,scheme.color);box(x,y,1,7,scheme.color);
 }
 const shade=paint.createRadialGradient(120,126,18,120,126,160);
 shade.addColorStop(0,"#d3ffee10");shade.addColorStop(1,"#0709119c");paint.fillStyle=shade;paint.fillRect(0,0,W,H);
 cached=sector;floorCanvas=image;return image;
}
function heroShip(){
 const h=hero;
 rect(h.x-7,h.y+6,14,3,"#101b26");
 if(h.burst>0)for(let i=0;i<4;i++){c.globalAlpha=.37-i*.08;sprite("ship",h.x-h.dx*(5+i*6),h.y-h.dy*(5+i*6),1)}
 c.globalAlpha=(h.shield>0&&h.burst<=0&&Math.floor(clock*17)%2)?.46:1;
 sprite("ship",h.x,h.y);
 const tail=Math.floor(clock*26)%4;
 rect(h.x-3,h.y+8,2,3+tail,"#f7ab72");rect(h.x+2,h.y+8,2,2+tail,"#fbd7a0");
 c.globalAlpha=1;
 if(h.glow>0){
  const p=1-h.glow/.28;
  c.globalAlpha=(1-p)*.8;ring(h.x,h.y,9+p*57,"#a5f9cf",2);
  ring(h.x,h.y,4+p*46,"#65beaf");c.globalAlpha=1;
 }
}
function draw(){
 c.save();
 if(shake>.05)c.translate(Math.round((Math.sin(clock*239))*shake*.65),Math.round(Math.cos(clock*172)*shake*.48));
 c.drawImage(floor(),0,0);
 for(let i=0;i<22;i++){
  const x=(i*43+12)%W,y=(i*27+12+Math.round(clock*(i%3+4)))%H;
  rect(x,y,1,i%7===0?3:1,i%3===0?"#beca9c65":"#9be1ca40");
 }
 if(mode==="title"){
  c.globalAlpha=.91;
  sprite("B",175,73,3);sprite("f",64,46,2);sprite("s",84,111,2);sprite("ship",184,160,2);
  c.globalAlpha=1;ring(181,152,31,"#88e4b9a8");ring(181,152,40,"#88e4b942");
  for(let i=0;i<9;i++){const a=clock*.74+i*TAU/9;rect(176+Math.cos(a)*53,82+Math.sin(a)*43,2,4,"#ffd592")}
  c.restore();return;
 }
 for(const e of enemies){
  const col=types[e.type].color;
  if(e.fade>0){ring(e.x,e.y,e.r*(1.1+e.fade*3),col);continue}
  rect(e.x-e.r,e.y+e.r*.65,e.r*2,3,"#0d1722");
  if(e.type==="r"&&e.age%3>1.36&&e.age%3<1.76)ring(e.x,e.y,e.r+3,"#ffa98a");
  sprite(e.type,e.x,e.y,e.type==="B"?2:1,e.flash>0);
  if(e.type==="B"){rect(52,8,136,5,"#1a1b25");rect(54,9,132*e.hp/e.max,3,"#f6af71")}
 }
 for(const b of shots){
  const col=b.friend?(b.kind==="reflect"?"#fcf6a1":"#89ffe1"):"#ff9473";
  if(b.friend){c.strokeStyle=col;c.lineWidth=b.kind==="reflect"?2:1;c.beginPath();c.moveTo(b.x,b.y);c.lineTo(b.x-b.dx*.036,b.y-b.dy*.036);c.stroke()}
  else{
   const size=b.kind==="heavy"?3:2;
   rect(b.x-size,b.y-size,size*2+1,size*2+1,"#442f3e");
   rect(b.x-size+1,b.y-size,size,size*2,col);rect(b.x+1,b.y,2,1,"#ffdfb3");
  }
 }
 for(const d of drops)if(d.t>1.2||Math.floor(clock*14)%2){
  rect(d.x-4,d.y-4,8,8,"#294a52");rect(d.x-1,d.y-4,2,8,"#9cfabb");rect(d.x-4,d.y-1,8,2,"#9cfabb");
 }
 heroShip();
 for(const particle of bits){c.globalAlpha=Math.min(1,particle.t*3);rect(particle.x,particle.y,2,2,particle.color)}c.globalAlpha=1;
 c.restore();
}
function frame(now){
 const dt=Math.min(.06,(now-(last||now))/1000);last=now;clock+=dt;accum+=dt;
 while(accum>=1/120){
  const step=1/120;accum-=step;tick++;
  if(mode==="play")tickGame(step);
  if(mode==="play"||mode==="title"){
   announce-=step;shake*=.89;
   for(const b of bits){b.x+=b.dx*step;b.y+=b.dy*step;b.t-=step}
   bits=bits.filter(b=>b.t>0);
  }
 }
 if(announce<=0&&!$("signal").hidden)$("signal").hidden=true;
 if(mode==="play"&&clock>=hudAt){hudAt=clock+.08;hud()}
 draw();requestAnimationFrame(frame);
}
const codes={ArrowLeft:"left",KeyA:"left",ArrowRight:"right",KeyD:"right",ArrowUp:"up",KeyW:"up",ArrowDown:"down",KeyS:"down"};
window.addEventListener("keydown",e=>{
 if(e.code==="Escape"||e.code==="KeyP"){if(!e.repeat&& !$("notes").open)togglePause();return}
 if(mode!=="play")return;
 const k=codes[e.code];
 if(k){held.add(k);e.preventDefault()}
 else if(e.code==="Space"||e.code==="KeyX"){e.preventDefault();if(!e.repeat)(e.code==="Space"?pulse:dash)()}
});
window.addEventListener("keyup",e=>held.delete(codes[e.code]));
window.addEventListener("blur",()=>{controlsClear();if(mode==="play")togglePause()});
document.addEventListener("visibilitychange",()=>{if(document.hidden&&mode==="play")togglePause();last=0;accum=0});
const pad=$("pad");
function steer(event){
 const b=pad.getBoundingClientRect(),dx=event.clientX-b.left-b.width*.5,dy=event.clientY-b.top-b.height*.5;
 const limit=Math.min(b.width,b.height)*.34,n=Math.max(limit,Math.hypot(dx,dy));
 stickX=dx/n;stickY=dy/n;
 if(Math.hypot(stickX,stickY)<.17){stickX=stickY=0}
 $("stick").style.transform="translate("+stickX*limit+"px,"+stickY*limit+"px)";
}
pad.addEventListener("pointerdown",e=>{if(mode!=="play"||padPointer!==null)return;e.preventDefault();padPointer=e.pointerId;pad.setPointerCapture(e.pointerId);steer(e)});
pad.addEventListener("pointermove",e=>{if(padPointer===e.pointerId)steer(e)});
function releasePad(e){if(padPointer!==e.pointerId)return;padPointer=null;stickX=stickY=0;$("stick").style.transform=""}
for(const event of ["pointerup","pointercancel","lostpointercapture"])pad.addEventListener(event,releasePad);
$("dash").addEventListener("click",dash);$("pulse").addEventListener("click",pulse);
$("pause").addEventListener("click",togglePause);
$("launch").addEventListener("click",()=>{if(mode==="pause")togglePause();else reset()});
$("sound").addEventListener("click",async()=>{
 if(!sound){
  const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;
  try{audio??=new AC();await audio.resume()}catch{return}
 }
 sound=!sound;$("sound").textContent=sound?"SOM ON":"SOM OFF";$("sound").ariaPressed=String(sound);$("sound").ariaLabel=sound?"Desativar som":"Ativar som";tone(550,700);
});
$("notes-open").addEventListener("click",()=>{if(mode==="play")togglePause();$("notes").showModal()});
if(record)$("hint").textContent="Recorde local · "+record;
requestAnimationFrame(frame);
