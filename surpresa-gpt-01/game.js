"use strict";
const $ = id => document.getElementById(id);
const canvas=$("arena"), c=canvas.getContext("2d");
const W=384,H=208,GROUND=171,MAX_HP=6;
const challenges=[
 {name:"O Espadachim de Papel",kind:"papel",hp:8,speed:59,wind:.68,recover:.84,attacks:["slash","slash","bolt"],accent:"#a1e1cf",sky:["#46325c","#dc886c"]},
 {name:"A Guardiã Rubra",kind:"rubra",hp:11,speed:72,wind:.57,recover:.71,attacks:["sweep","slash","bolt","slash"],accent:"#ffc183",sky:["#7c3558","#efad83"]},
 {name:"O Mestre do Véu",kind:"veu",hp:16,speed:77,wind:.49,recover:.69,attacks:["bolt","slash","sweep","bolt","slash"],accent:"#df9eff",sky:["#24264e","#7d5f9f"]}
];
const poses=["idle","attack","guard"];
const art=Object.fromEntries(["aki",...challenges.map(f=>f.kind)].map(name=>[name,Object.fromEntries(poses.map(pose=>{
 const img=new Image();img.src="arte/"+name+"-"+pose+".png";return [pose,img];
}))]));
let mode="sealed",stage=0,player=null,enemy=null,effects=[],bolts=[],events=[];
let movement=0,clock=0,last=0,carry=0,sceneTime=0,hudAt=0,signalTime=0,flash=0,shake=0;
let stats,muted=true,audio=null,seed=493;
const held=new Set(),touches=new Map(), keyMove={ArrowLeft:-1,KeyA:-1,ArrowRight:1,KeyD:1};
const clamp=(v,min,max)=>Math.min(max,Math.max(min,v));
function random(){seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}
function tone(start,end,length=.14,type="triangle",vol=.045){
 if(muted||audio?.state!=="running")return;
 const o=audio.createOscillator(),g=audio.createGain(),t=audio.currentTime;
 o.type=type;o.frequency.setValueAtTime(start,t);o.frequency.exponentialRampToValueAtTime(end,t+length);
 g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0001,t+length);
 o.connect(g).connect(audio.destination);o.onended=()=>{o.disconnect();g.disconnect()};o.start();o.stop(t+length);
}
function showOverlay(kicker,title,caption,button){
 $("tag").textContent=kicker;$("headline").textContent=title;$("caption").textContent=caption;
 $("go").textContent=button;$("overlay").hidden=false;$("go").focus({preventScroll:true});
}
function tell(text,seconds=.85){
 if(!text){$("signal").hidden=true;return}
 $("signal").textContent=text;$("signal").hidden=false;signalTime=seconds;
}
function clearInput(){held.clear();touches.clear();movement=0}
function configure(n,hp=MAX_HP){
 stage=n;
 player={x:87,hp,face:1,energy:0,guard:0,dash:0,invincible:0,ready:0,cooldown:0,action:"idle",timer:0,used:false,hitCount:0};
 enemy={x:293,hp:challenges[n].hp,face:-1,state:"advance",timer:0,count:0,attack:"",used:false,flash:0};
 effects=[];bolts=[];events=[];flash=0;shake=0;clearInput();tell("");
}
function init(){
 stats={parries:0,techniques:0,hits:0};configure(0);play();
}
function play(){
 mode="fight";$("cover").hidden=true;$("overlay").hidden=true;canvas.hidden=false;$("hud").hidden=false;
 $("controls").hidden=false;$("pause").hidden=false;$("pause").textContent="II";
 $("brand").textContent="Véu de Tinta";$("help").textContent="A/D mover · Z cortar · X esquivar · C defender · V técnica";
 canvas.focus({preventScroll:true});
 tell("Duelo "+(stage+1)+" · "+challenges[stage].name,1.65);hud();
}
function pause(){
 if(mode==="fight"){
  mode="paused";clearInput();$("pause").textContent="▶";
  showOverlay("INTERVALO","Duelo em pausa","Seu progresso neste duelo está aqui.","Continuar");
 }else if(mode==="paused"){
  mode="fight";$("pause").textContent="II";$("overlay").hidden=true;canvas.focus({preventScroll:true});
 }
}
function hud(){
 $("round").textContent="DUELO "+(stage+1)+"/"+challenges.length;
 $("rival").textContent=challenges[stage].name;
 $("hp").style.transform="scaleX("+player.hp/MAX_HP+")";
 $("hp").parentElement.ariaLabel="Vida de Aki "+player.hp+" de "+MAX_HP;
 $("enemy-hp").style.transform="scaleX("+enemy.hp/challenges[stage].hp+")";
 $("enemy-hp").parentElement.ariaLabel="Vida do rival "+enemy.hp+" de "+challenges[stage].hp;
 $("guard").disabled=player.ready>.02;$("dash").disabled=player.cooldown>.02;$("burst").disabled=player.energy<3;
 $("burst").querySelector("small").textContent=player.energy+"/3";
}
function sparks(x,y,color,n=14,strength=74){
 for(let i=0;i<n;i++){
  const a=random()*Math.PI*2,s=(.25+random())*strength;
  effects.push({x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,life:.16+random()*.43,color,size:1+Math.floor(random()*3)});
 }
 if(effects.length>200)effects.splice(0,effects.length-200);
}
function power(amount){player.energy=Math.min(3,player.energy+amount)}
function hitEnemy(n){
 if(enemy.hp<=0)return;
 enemy.hp=Math.max(0,enemy.hp-n);enemy.flash=.13;sparks(enemy.x,GROUND-27,challenges[stage].accent);
 shake=4;stats.hits++;tone(290,137,.11,"square",.037);hud();
 if(enemy.hp===0){
  clearInput();bolts=[];sparks(enemy.x,GROUND-27,"#ffdeb0",34,117);flash=.3;
  if(stage===challenges.length-1){
   mode="won";showOverlay("TRÊS DUELOS VENCIDOS","O véu caiu",stats.parries+" defesas precisas · "+stats.techniques+" técnicas","Jogar de novo");
  }else{
   mode="between";showOverlay("DUELO VENCIDO",challenges[stage].name,"Aki recupera 2 de vida antes do próximo duelo.","Próximo duelo");
  }
  tone(395,780,.44,"triangle",.08);
 }
}
function hurt(){
 if(player.invincible>0||mode!=="fight")return;
 player.hp--;player.invincible=.65;player.x=clamp(player.x+enemy.face*13,17,W-17);player.action="guard";player.timer=.20;
 sparks(player.x,GROUND-20,"#f4919c",11);shake=5;tone(131,62,.19,"triangle",.07);hud();
 if(player.hp===0){
  mode="lost";clearInput();
  showOverlay("AKI CAIU","Derrota no duelo","Recomece este duelo com a vida cheia. Defesa precisa carrega sua técnica.","Repetir duelo");
 }
}
function parry(){
 if(player.guard<=0)return false;
 player.guard=0;player.ready=.27;player.invincible=.20;power(1);stats.parries++;
 enemy.state="recover";enemy.timer=.97;
 tell("DEFESA PRECISA");sparks(player.x+player.face*13,GROUND-23,"#f9e19a",19,106);
 shake=3;tone(570,1150,.2,"triangle",.085);hud();return true;
}
function toward(){return enemy.x>=player.x?1:-1}
function trigger(action){
 if(mode!=="fight")return;
 if(action==="guard"){
  if(player.ready>0||player.dash>0)return;
  player.guard=.24;player.ready=.66;player.action="guard";player.timer=.26;
  tone(460,520,.095,"sine");hud();return;
 }
 if(action==="dash"){
  if(player.cooldown>0)return;
  player.cooldown=.88;player.dash=.18;player.invincible=.24;
  player.dashDirection=movement||-toward();
  player.action="idle";player.timer=0;
  sparks(player.x,GROUND-4,"#f3b4b6",7);tone(170,507,.12,"triangle");hud();return;
 }
 if(player.timer>.04||player.dash>0)return;
 if(action==="burst"){
  if(player.energy<3)return;
  player.energy=0;stats.techniques++;player.action="burst";player.timer=.62;player.used=false;player.invincible=.35;
  flash=.26;shake=5;tell("CORTE DO AMANHECER",.8);tone(210,1100,.36,"sine",.085);
 }else{
  player.action="attack";player.timer=.30;player.used=false;
  tone(320,142,.15,"triangle");
 }
 player.face=toward();hud();
}
function attemptAttack(){
 if(player.used)return;
 if(player.action==="attack"&&player.timer<=.19){
  player.used=true;
  const d=Math.abs(enemy.x-player.x);
  if(d<43){
   player.hitCount++;if(player.hitCount%3===0)power(1);
   hitEnemy(enemy.state==="recover"?2:1);
  }else sparks(player.x+player.face*22,GROUND-27,"#dba79d",4);
  events.push({x:player.x,d:player.face,kind:"cut",life:.21,total:.21});
 }
 if(player.action==="burst"&&player.timer<=.39){
  player.used=true;
  events.push({x:player.x,d:player.face,kind:"burst",life:.43,total:.43});
  if(Math.abs(enemy.x-player.x)<170)hitEnemy(5);
 }
}
function startEnemyAttack(){
 const e=enemy, spec=challenges[stage];
 e.attack=spec.attacks[e.count++%spec.attacks.length];
 e.face=player.x>=e.x?1:-1;
 e.state="wind";e.timer=spec.wind+(e.attack==="sweep"?.14:0);
 tell(e.attack==="sweep"?"ROSA · ESQUIVE":e.attack==="bolt"?"LUZ · REBATA":"OURO · DEFENDA",e.timer+.2);
 tone(e.attack==="sweep"?143:360,e.attack==="sweep"?230:540,.18,"triangle",.027);
}
function releaseEnemyAttack(){
 const e=enemy;
 e.state="recover";e.timer=challenges[stage].recover;
 if(e.attack==="bolt"){
  bolts.push({x:e.x+e.face*14,vx:e.face*(151+stage*24),life:2.4,reflected:false});
  sparks(e.x,GROUND-25,"#ffd0a0",9);tone(420,180,.17,"triangle");return;
 }
 const sweep=e.attack==="sweep";
 if(sweep)e.x=clamp(e.x+e.face*19,18,W-18);
 events.push({x:e.x,d:e.face,kind:sweep?"sweep":"cutEnemy",life:.24,total:.24});
 const d=(player.x-e.x)*e.face;
 if(d>=-5&&d<(sweep?63:46)&&player.invincible<=0){
  if(sweep||!parry())hurt();
 }
}
function step(dt){
 if(mode!=="fight")return;
 sceneTime+=dt;
 player.invincible-=dt;player.guard-=dt;player.ready-=dt;player.cooldown-=dt;player.dash-=dt;
 player.timer-=dt;enemy.flash-=dt;enemy.timer-=dt;
 if(player.dash>0){
  player.x+=player.dashDirection*222*dt;
  if(Math.floor(sceneTime*120)%4===0)events.push({x:player.x,d:player.dashDirection,kind:"echo",life:.15,total:.15});
 }else if(player.timer<=0||player.action==="guard") player.x+=movement*111*dt;
 if(player.timer>0&&player.action!=="guard"&&player.action!=="idle")attemptAttack();
 if(mode!=="fight")return;
 if(player.timer<=0){player.action="idle";player.face=toward()}
 const gap=player.x-enemy.x,dist=Math.abs(gap);
 const spec=challenges[stage],next=spec.attacks[enemy.count%spec.attacks.length];
 if(enemy.state==="advance"){
  enemy.face=gap>=0?1:-1;
  if(dist<(next==="bolt"?151:39))startEnemyAttack();
  else enemy.x+=enemy.face*spec.speed*dt;
 }else if(enemy.state==="wind"&&enemy.timer<=0)releaseEnemyAttack();
 else if(enemy.state==="recover"&&enemy.timer<=0)enemy.state="advance";
 if(mode!=="fight")return;
 if(Math.abs(player.x-enemy.x)<17&&player.dash<=0){
  if(player.x<enemy.x)player.x=enemy.x-17;
  else player.x=enemy.x+17;
 }
 player.x=clamp(player.x,16,W-16);
 for(const b of bolts){
  b.x+=b.vx*dt;b.life-=dt;
  if(!b.reflected&&Math.abs(player.x-b.x)<10){
   if(parry()){b.reflected=true;b.vx*=-1.35;sparks(b.x,GROUND-23,"#ffe2ad",12)}
   else{hurt();b.life=0}
  }else if(b.reflected&&Math.abs(enemy.x-b.x)<15){b.life=0;hitEnemy(3)}
  if(mode!=="fight")break;
 }
 bolts=bolts.filter(b=>b.life>0&&b.x>=-10&&b.x<W+10);
}
function box(x,y,w,h,color){c.fillStyle=color;c.fillRect(Math.round(x),Math.round(y),w,h)}
function poly(points,color){
 c.beginPath();c.fillStyle=color;c.moveTo(Math.floor(points[0][0]),Math.floor(points[0][1]));
 for(const [x,y] of points.slice(1))c.lineTo(Math.floor(x),Math.floor(y));
 c.closePath();c.fill();
}
function disc(x,y,r,color){
 for(let j=0-r;j<=r;j++){const width=Math.floor(Math.sqrt(r*r-j*j));box(x-width,y+j,2*width+1,1,color)}
}
const backdrops=challenges.map((spec,id)=>{
 const screen=document.createElement("canvas");screen.width=W;screen.height=H;
 const p=screen.getContext("2d"),gradient=p.createLinearGradient(0,0,0,H);
 gradient.addColorStop(0,spec.sky[0]);gradient.addColorStop(.75,spec.sky[1]);gradient.addColorStop(1,"#211b36");
 p.fillStyle=gradient;p.fillRect(0,0,W,H);
 const r=28+id*4,sx=269-11*id;
 for(let j=-r;j<=r;j++){
  const band=Math.floor(Math.sqrt(r*r-j*j)),row=67+j;
  p.fillStyle=id===2?"#f5d8fd":id===1?"#ffe8b3":"#ffd699";
  if(j<11||j%4<2)p.fillRect(sx-band,row,band*2+1,1);
 }
 for(let j=0;j<3;j++){
  p.fillStyle=["#73536e","#534264","#3a324f"][j];
  p.beginPath();p.moveTo(0,128);
  for(let x=0;x<=W;x+=8){
   const y=111+j*13+Math.sin(x*.025+j*3.13)*17+Math.sin(x*.069+j*4)*6;
   p.lineTo(x,Math.floor(y));
  }
  p.lineTo(W,H);p.lineTo(0,H);p.closePath();p.fill();
 }
 const ox=[38,192,324][id],oy=103;
 p.fillStyle="#332239";p.fillRect(ox-20,oy+6,6,49);p.fillRect(ox+20,oy+6,6,49);
 p.fillRect(ox-33,oy+2,69,6);p.fillRect(ox-36,oy-1,10,3);p.fillRect(ox+32,oy-1,8,3);
 p.fillRect(ox-28,oy+16,59,4);p.fillRect(ox+1,oy+8,4,9);
 p.fillStyle="#db826c";p.fillRect(ox-31,oy+1,66,2);p.fillRect(ox-19,oy+10,1,43);
 for(let i=0;i<7;i++){
  const x=11+i*62,y=150-i%3*3;
  p.fillStyle="#352c46";p.fillRect(x-2,y,5,24);p.fillRect(x-4,y,9,7);
  p.fillStyle=i%2?"#da8f78":"#eec197";p.fillRect(x-1,y+1,3,4);
 }
 p.fillStyle="#29253e";p.fillRect(0,GROUND,W,H-GROUND);
 p.fillStyle="#c17f7e";p.fillRect(0,GROUND,W,1);
 p.fillStyle="#453753";p.fillRect(0,GROUND+2,W,2);
 for(let row=0;row<4;row++){
  const y=GROUND+5+row*9;
  for(let x=-8;x<W;x+=27){p.fillStyle="#52415b";p.fillRect(x+row*9,y,18,1);p.fillStyle="#352a46";p.fillRect(x+row*9+5,y+3,12,1)}
 }
 return screen;
});
function inkSprite(name,pose,x,facing,glow=false){
 const image=art[name][pose],foot=GROUND;
 c.save();c.translate(Math.round(x),foot);c.scale(facing,1);
 if(image.complete&&image.naturalWidth){
  c.imageSmoothingEnabled=false; const size=name==="aki"?62:name==="veu"?78:69;
  c.drawImage(image,-size/2,-size+3,size,size);
 }else{
  box(-7,-45,14,12,"#f2d1af");
  box(-9,-34,18,27,name==="aki"?"#bc6470":"#657ca4");
  box(-12,-40,24,8,"#2b2344");
  box(-7,-8,5,8,"#1c192e");box(3,-8,5,8,"#1c192e");
 }
 c.restore();
 if(glow)box(x-facing*5,GROUND-30,6,1,"#ffedb7");
}
function slashImage(item){
 const reach=item.kind==="burst"?162:item.kind==="sweep"?54:39;
 const tint=item.kind==="sweep"?"#ff91b7":item.kind==="burst"?"#ffda97":"#ffe5c5";
 if(item.kind==="echo"){c.globalAlpha=.23*(item.life/item.total);inkSprite("aki","idle",item.x,item.d);c.globalAlpha=1;return}
 const progress=1-item.life/item.total,y=GROUND-26;
 c.globalAlpha=(1-progress)*.85;
 poly([[item.x+4*item.d,y+16],[item.x+reach*.55*item.d,y-16-progress*12],[item.x+reach*item.d,y-8],
       [item.x+reach*.73*item.d,y-1],[item.x+reach*.39*item.d,y+3]],tint);
 c.globalAlpha=1;
}
function render(){
 if(mode==="sealed"||!player)return;
 c.save();c.translate(Math.round(Math.sin(clock*209)*shake),Math.round(Math.cos(clock*149)*shake*.45));c.drawImage(backdrops[stage],0,0);
 for(let i=0;i<27;i++){
  const x=(i*39+clock*(7+i%4*5))%(W+20)-10,y=(i*37+clock*(2+i%3))%137+26;
  box(x,y,i%7===0?3:1,1,i%5===0?"#ece2d9aa":"#e7ac9d72");
 }
 box(player.x-18,GROUND,36,4,"#201c33");box(enemy.x-21,GROUND,42,4,"#201c33");
 for(const item of events)if(item.kind==="echo")slashImage(item);
 const epose=enemy.state==="wind"?"guard":enemy.state==="recover"&&enemy.timer>challenges[stage].recover-.25?"attack":"idle";
 if(enemy.state==="wind"){
  const danger=enemy.attack==="sweep"?"#ff92b4":"#ffda8f";
  box(enemy.x-9,GROUND-75,18,3,"#302437");
  box(enemy.x-8,GROUND-75,Math.min(16,Math.max(2,enemy.timer*22)),2,danger);
 }
 inkSprite(challenges[stage].kind,epose,enemy.x,enemy.face,enemy.flash>0);
 const ppose=player.action==="guard"?"guard":player.action==="attack"||player.action==="burst"?"attack":"idle";
 c.globalAlpha=player.invincible>0&&Math.floor(clock*28)%2?.70:1;
 inkSprite("aki",ppose,player.x,player.face,player.guard>0);c.globalAlpha=1;
 if(player.guard>0){box(player.x+player.face*18,GROUND-36,2,21,"#ffeac8");box(player.x+player.face*21,GROUND-33,1,12,"#efad99")}
 for(const item of events)if(item.kind!=="echo")slashImage(item);
 for(const bolt of bolts){
  const color=bolt.reflected?"#d6ffcc":"#ffacd0";
  box(bolt.x-Math.sign(bolt.vx)*6,GROUND-24,9,3,color);
  box(bolt.x+3,GROUND-26,3,6,"#fff0ce");
 }
 for(const p of effects){c.globalAlpha=clamp(p.life*4,0,1);box(p.x,p.y,p.size,p.size,p.color)}
 c.globalAlpha=1;
 if(flash>0){c.globalAlpha=flash*.65;box(0,0,W,H,"#ffe8bc");c.globalAlpha=1}
 c.restore();
}
function frame(now){
 const dt=Math.min(.055,(now-(last||now))/1000);last=now;clock+=dt;carry+=dt;
 while(carry>=1/120){
  carry-=1/120;step(1/120);
  if(mode!=="paused"){
   signalTime-=1/120;flash-=1/120;shake*=.91;
   for(const p of effects){p.x+=p.vx/120;p.y+=p.vy/120;p.vy+=.53;p.life-=1/120}
   for(const p of events)p.life-=1/120;
  }
 }
 if(signalTime<=0&&!$("signal").hidden)tell("");
 effects=effects.filter(p=>p.life>0);events=events.filter(p=>p.life>0);
 if(mode==="fight"&&clock>=hudAt){hudAt=clock+.075;hud()}
 render();requestAnimationFrame(frame);
}
function readMovement(){
 const all=[...held].map(k=>keyMove[k]).concat([...touches.values()]);
 movement=Math.sign(all.reduce((sum,v)=>sum+v,0));
}
window.addEventListener("keydown",e=>{
 if($("notes").open)return;
 if(e.code==="Escape"||e.code==="KeyP"){if(!e.repeat)pause();return}
 if(mode!=="fight")return;
 if(keyMove[e.code]){e.preventDefault();held.add(e.code);readMovement()}
 const move={KeyZ:"attack",Space:"attack",KeyC:"guard",KeyX:"dash",KeyV:"burst"}[e.code];
 if(move&&!e.repeat){e.preventDefault();trigger(move)}
});
window.addEventListener("keyup",e=>{held.delete(e.code);readMovement()});
for(const button of document.querySelectorAll("[data-move]")){
 button.addEventListener("pointerdown",e=>{
  if(mode!=="fight")return;e.preventDefault();button.setPointerCapture(e.pointerId);
  touches.set(e.pointerId,Number(button.dataset.move));readMovement();
 });
 for(const event of ["pointerup","pointercancel","lostpointercapture"])button.addEventListener(event,e=>{touches.delete(e.pointerId);readMovement()});
}
for(const [id,action] of [["slash","attack"],["guard","guard"],["dash","dash"],["burst","burst"]]){
 const button=$(id);
 button.addEventListener("pointerdown",e=>{if(e.pointerType==="mouse"&&e.button!==0)return;e.preventDefault();trigger(action)});
 button.addEventListener("click",e=>{if(e.detail===0)trigger(action)});
}
$("open").addEventListener("click",()=>{
 configure(0);stats={parries:0,techniques:0,hits:0};mode="intro";
 $("cover").hidden=true;canvas.hidden=false;$("brand").textContent="Véu de Tinta";
 showOverlay("TRÊS DUELOS","Véu de Tinta","Você é Aki. Corte de perto, defenda no instante do impacto e esquive dos golpes rosa. Três cargas liberam sua técnica.","Começar");
});
$("go").addEventListener("click",()=>{
 if(mode==="paused"){pause();return}
 if(mode==="between")configure(stage+1,Math.min(MAX_HP,player.hp+2));
 else if(mode==="lost")configure(stage);
 else if(mode==="won"){init();return}
 play();
});
$("pause").addEventListener("click",pause);
$("sound").addEventListener("click",async()=>{
 if(muted){
  const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;
  try{audio??=new AC();await audio.resume()}catch{return}
 }
 muted=!muted;$("sound").textContent=muted?"Som off":"Som on";$("sound").ariaPressed=String(!muted);
 $("sound").ariaLabel=muted?"Ativar som":"Desativar som";tone(410,620);
});
$("credits").addEventListener("click",()=>{if(mode==="fight")pause();$("notes").showModal()});
window.addEventListener("blur",()=>{if(mode==="fight")pause()});
document.addEventListener("visibilitychange",()=>{if(document.hidden&&mode==="fight")pause();last=0;carry=0});
requestAnimationFrame(frame);
