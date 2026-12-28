(function(){let e={confused:`question`,failed:`out`,reading:`think`,celebrate:`tick`,private:`lock`,sleep:`moon`},t={happy:2200,greet:2200,shy:2600,confused:4200,failed:3600,celebrate:3600},n=/* @__PURE__ */ new Set,r=`idle`,i=`ball`,a=null;function o(o,s=e[o]??`ball`){let c=t[o];c?a={mood:o,until:performance.now()+c}:(r=o,i=s),n.forEach(e=>e(o,s))}let s=()=>r,c=()=>i,l=()=>a&&performance.now()<a.until-1e3?a.mood:null;function u(e){return n.add(e),()=>{n.delete(e)}}let d=1500,f=(e,t,n,r=e,i=t,a=n)=>[e,t,0,n,r,i,0,a],p=(...e)=>e.slice(1).map((t,n)=>f(...e[n],...t)),m=(e,t,n,r,i,a,o)=>Array.from({length:a+1},(s,c)=>{let l=(r+(i-r)*c/a)*Math.PI/180;return[e+Math.cos(l)*n,t+Math.sin(l)*n,o(c/a)]}),h={strands:[f(0,0,.5)],hold:[0,0]},g={tick:{strands:p([-.56,.02,.13],[-.36,-.2,.17],[-.15,-.4,.18],[.1,-.08,.17],[.36,.26,.15],[.62,.6,.1]),hold:[-.15,-.44]},bulb:{strands:[f(0,.28,.5),f(0,.1,.4,0,-.26,.23),f(-.14,-.52,.09,.14,-.52,.09),f(-.08,-.73,.08,.08,-.73,.08)],hold:[0,-.76],melt:.06},heart:{strands:[f(-.29,.28,.35,0,-.56,.08),f(.29,.28,.35,0,-.56,.08),f(0,.06,.33,0,-.3,.2)],hold:[0,-.58],melt:.14},lock:{strands:[f(-.26,-.18,.22,.26,-.18,.22),f(-.26,-.35,.23,.26,-.35,.23),f(-.26,-.52,.22,.26,-.52,.22),...p([-.29,-.05,.085],...m(0,.3,.29,180,0,8,()=>.085),[.29,-.05,.085])],hold:[0,-.7],dent:[0,-.33,.13],melt:.07},moon:{strands:p(...m(.1,0,.5,62,298,13,e=>.035+.25*Math.sin(e*Math.PI))),hold:[-.1,.5]}};function _(e){let t=e/1e3,n=Math.min(1,1.25-1.25*Math.cos(t*1.5)**12);return{strands:[...[0,1,2].map(e=>{let r=-t*3.2+e*Math.PI*2/3,i=Math.cos(r)*.8*n,a=[i,Math.sin(r)*.3*n+i*.28,-Math.sin(r)*.74*n,.15];return[...a,...a]}),f(0,0,.34+.09*(1-n))],hold:[0,-.28],melt:.13}}function v(e){let t=e%2340,n=(e,n)=>{let r=Math.min(1,Math.max(0,(t-e)/n));return r*r*(3-2*r)},r=n(1920,420),i=Math.min(1,t/d)-r,a=n(d,420)-r,o=e=>[-.8+1.6*e,.27*Math.sin(e*Math.PI*3)*(1-r)+.3*Math.sin(r*Math.PI)],s=.27-.1*(i-a),c=e=>e?.1-.04*e:s,l=Array.from({length:13},(e,t)=>{let[n,r]=[t,t+1].map(e=>e/13),[s,l]=[o(b(i,a,n)),o(b(i,a,r))];return[...s,.4*(i-a)*Math.min(1,n*3),c(n||.01),...l,.4*(i-a)*Math.min(1,r*3),c(r)]});return{strands:[f(...o(i),s),...l],hold:o(i),light:o(i),melt:.01}}let y=([e,t,n,r,i,a,o,s])=>{let c=[(e+i)/2,(t+a)/2,(n+o)/2],l=Math.min(r,s)*.3;return[...c,l,...c,l]},b=(e,t,n)=>e+(t-e)*n,x=e=>1+2.1*(e-1)**3+1.1*(e-1)**2,S=(e,t=0)=>e===`think`?_(t):e===`write`?v(t):g[e]??h;var C=class{sign;from=Array(56).fill(0);to=Array(56).fill(0);melt=0;hold=[0,0];dent=[0,0,0];light=[0,0];before;since=-1/0;constructor(e){this.sign=e,this.step(0),this.before=this.now()}become(e,t){let n=S(this.sign)===h&&S(e)===h&&t-this.since>872;this.before=this.now(),this.sign=e,n||(this.since=t)}step(e){let t=e-this.since,n=!(t<872),r=t===1/0?e:t,i=S(this.sign,r);for(let e=0;e<14;e++){let r=i.strands[e]??y(i.strands[i.strands.length-1]),a=n?1:Math.min(1,Math.max(0,(t-e*18)/620)),o=n?1:x(a),s=n?1:1-.55*Math.sin(a*Math.PI)**2,c=n?0:.09*Math.sin(a*Math.PI);for(let t=0;t<8;t++){let i=n?r[t]:b(this.before.ends[e*8+t],r[t],o)*(t%4==3?1:s)+(t%4==3?c:0);(t<4?this.from:this.to)[e*4+t%4]=t%4==3?Math.max(.01,i):i}}let a=n?1:x(Math.min(1,t/872)),o=n?0:Math.sin(Math.min(1,t/872)*Math.PI);this.melt=b(i.melt??.004,.3,o);let s=i.dent??[i.hold[0],0,0];this.hold=n?i.hold:[b(this.before.hold[0],i.hold[0],a),b(this.before.hold[1],i.hold[1],a)],this.dent=n?s:[s[0],s[1],b(this.before.dent[2],s[2],a*a)];let[c,l]=i.light??[0,0];return this.light=[b(this.light[0],c,.3),b(this.light[1],l,.3)],!n}now(){let e=[];for(let t=0;t<14;t++)e.push(...this.from.slice(t*4,t*4+4),...this.to.slice(t*4,t*4+4));return{ends:e,hold:this.hold,dent:this.dent}}},w=class{x;v=0;target;constructor(e){this.x=e,this.target=e}step(e,t,n){let r=Math.max(1,Math.ceil(e/.008)),i=e/r;for(let e=0;e<r;e++)this.v+=((this.target-this.x)*t-this.v*n)*i,this.x+=this.v*i;return Math.abs(this.v)<.004&&Math.abs(this.target-this.x)<.0015?(this.x=this.target,this.v=0,!1):!0}};let T={yaw:.3,pitch:.12,roll:0,x:-.14,y:-.24,size:.96,squash:1,ballX:.84,ballY:.76,ballSize:.36,ballTurn:0,mark:0,bang:0,dim:0,arch:.62,perk:.8,glow:.5,book:0,ship:0,beam:0,left:1,right:1,narrow:0,lookX:0,lookY:0,flush:0},E={idle:{},happy:{perk:1.15,narrow:1,glow:1,ballSize:.44,ballY:.86,arch:.75},greet:{size:1.12,y:-.14,x:-.08,yaw:.08,pitch:.02,roll:-.12,perk:1,ballSize:.44,ballX:.9,ballY:.96,arch:.7,glow:1},shy:{perk:.1,flush:.8,left:0,right:0,pitch:-.26,size:.9,squash:.95,lookY:-.05,ballX:.62,ballY:.5,ballSize:.24,arch:.6,glow:.2},confused:{perk:.35,roll:.26,left:1,right:.45,yaw:.1,pitch:.06},failed:{perk:-.2,left:.34,right:.34,pitch:-.12,yaw:.05,y:-.3,squash:.95,ballX:.92,ballY:.02,ballSize:.34,arch:.8,glow:0,dim:1},reading:{book:1,x:0,y:.36,yaw:0,pitch:-.2,size:.84,left:.8,right:.8,ballX:.72,ballY:1.2,ballSize:.27,glow:.9},celebrate:{ship:1,beam:1,x:0,y:.24,yaw:.1,pitch:.05,size:.72,narrow:1,perk:1.1,ballX:.6,ballY:1.1,ballSize:.32,glow:1},private:{left:0,right:0,yaw:-.55,pitch:.1,ballX:.7},sleep:{perk:-.3,left:0,right:0,yaw:.12,pitch:-.2,roll:-.2,x:-.1,y:-.36,squash:.92,ballX:.98,ballY:-.12,ballSize:.24,arch:.85,glow:.35}},D=2300,O=3600,k=()=>document.activeElement instanceof HTMLInputElement&&document.activeElement.type===`password`,A=/* @__PURE__ */ new Set([`celebrate`,`private`,`sleep`,`shy`,`greet`]),j=(e,t,n)=>Math.max(t,Math.min(n,e)),M=1.7,N=1.24;var P=class{canvas;size;wake;s;mood=s();sign=c();gold=new C(this.sign);signSince=0;until=0;target=null;blinkAt=0;blinkEnd=0;glanceAt=0;glance={x:0,y:0,until:0};overSince=0;shyAgainAt=0;since=0;leapt=!0;ring=1;now=0;bits=[];box={x:0,y:0,w:1};measured=0;off;ctx;visible=!0;constructor(e,t,n){this.canvas=e,this.size=t,this.wake=n,this.ctx=e.getContext(`2d`);let r={...T,...E[this.mood]};this.s=Object.fromEntries(Object.entries(r).map(([e,t])=>[e,new w(t)])),this.off=u((e,t)=>{this.mood===`private`&&k()||this.feel(e,performance.now(),t)}),this.measure();let i=l();i&&this.feel(i,performance.now())}sway(e){return this.until||this.mood===`reading`?1:j((this.signSince+5e3-e)/1e3,0,1)}showing(){return{mood:this.mood,sign:this.sign}}destroy(){this.off()}measure(){let e=this.canvas.getBoundingClientRect();this.box={x:e.left+e.width/2,y:e.top+e.height/2,w:e.width/1.7||1}}show(e,t){e!==this.sign&&(this.gold.become(e,t),this.sign=e,this.signSince=t)}feel(n,r,i=e[n]??`ball`){if(this.mood===`celebrate`&&r<this.until&&t[n])return;let a=t[n];!a&&n!==`private`&&r<this.until||(n!==this.mood&&(this.since=r,n===`celebrate`&&(this.leapt=!1),n===`happy`&&(this.s.y.v+=3),n===`confused`&&(this.s.squash.v-=2),n===`greet`&&(this.s.squash.v+=2.5),this.mood===`sleep`&&(this.s.squash.v+=3)),this.show(i,r),this.mood=n,this.until=a?r+a:0),this.wake()}leap(){this.leapt=!0,this.ring=0,this.s.y.v+=4,this.s.squash.v+=3,this.bits=Array.from({length:12},(e,t)=>{let n=(t+.5)/12*Math.PI*2+(Math.random()-.5)*.3,r=3+Math.random()*1.6;return{x:0,y:0,vx:Math.cos(n)*r,vy:Math.sin(n)*r,size:.04+Math.random()*.045,color:t%4,life:.9+Math.random()*.9}})}pointer(e,t,n,r){n-this.measured>400&&(this.measured=n,this.measure());let i=e-this.box.x,a=t-this.box.y,o=Math.hypot(i,a)<this.box.w*.62;o&&!this.overSince?(this.overSince=n,this.mood===`idle`&&n>this.shyAgainAt&&this.feel(`greet`,n)):o||(this.overSince=0),o&&r&&n-this.overSince>1500&&n>this.shyAgainAt&&this.mood!==`reading`&&this.mood!==`celebrate`&&(this.shyAgainAt=n+9e3,this.feel(`shy`,n),this.s.yaw.target=i>0?-.6:.6),this.lookAt(e,t,n+2600)}lookAt(e,t,n){this.target={x:Math.tanh((e-this.box.x)/320),y:Math.tanh((this.box.y-t)/280),until:n},this.wake()}key(){this.s.y.v-=.9,this.s.squash.v-=.7,this.wake()}boop(){this.s.squash.v-=6,this.wake()}step(e,t){this.now=e,this.until&&e>=this.until&&(this.mood=s(),this.show(c(),e),this.until=0);let n={...T,...E[this.mood]};if(this.mood===`shy`){let t=this.until-e<900;n.yaw=t?0:Math.sign(this.s.yaw.target||-1)*.6,t&&(n.right=.9)}if(this.target&&e>this.target.until&&(this.target=null),this.target&&!A.has(this.mood)){let e=this.mood===`reading`?.35:1;n.yaw=this.target.x*.5*e,n.pitch=this.mood===`reading`?n.pitch+this.target.y*.12:this.target.y*.42,n.lookX=this.target.x*.09*e,n.lookY=this.target.y*.07*e}else e<this.glance.until&&(n.yaw+=this.glance.x,n.pitch+=this.glance.y);if(this.mood===`reading`&&(n.lookX+=Math.sin(e/420)*.07,n.lookY-=.06),this.mood===`celebrate`){let t=e-this.since;if(t<300)Object.assign(n,{squash:.87,y:-.3,beam:0,left:0,right:0,narrow:0});else{this.leapt||this.leap();let e=(t-300)/1500*Math.PI*2;n.x=Math.sin(e)*.36,n.y+=Math.sin(e*2)*.13,n.roll=Math.cos(e)*.24,n.yaw=Math.cos(e)*.35,n.ballX+=n.x-Math.cos(e)*.3,n.ballY+=n.y-.24}}if(this.mood===`greet`){let t=e-this.since;t<1500&&(n.perk+=Math.sin(t/100)*.9),t>1e3&&t<1400&&(n.right=0)}if(this.mood===`failed`){let t=e-this.since;n.dim=t<700&&Math.sin(t/45)>0?0:1,n.glow=n.dim?0:.8}let r=this.breath(e);if(r){let t=Math.sin((e-this.since)/O*Math.PI*2)*r;n.squash+=t*.035,n.y+=t*.03,n.glow+=t*.3,n.ballY+=t*.03}if(this.sign===`question`||this.sign===`alert`)Object.assign(n,{mark:1,bang:+(this.sign===`alert`),ballSize:.46,ballX:.5,ballY:1.08,arch:.2}),this.s.mark.x<.05&&(this.s.bang.x=n.bang),this.sign===`question`?n.ballTurn=Math.sin(e/260)*.5:n.ballY+=Math.abs(Math.sin(e/260))*.09*this.sway(e);else if(this.sign!==`ball`&&this.sign!==`out`){this.mood===`sleep`?Object.assign(n,{ballSize:.42,ballX:1.02}):(n.ballSize=this.mood===`celebrate`?.44:.54,n.ballY=Math.max(n.ballY,1.02),this.mood!==`celebrate`&&(n.ballX=Math.min(n.ballX,.78))),this.sign===`write`&&Object.assign(n,{ballSize:.62,ballX:.9,ballY:1.36,arch:.3}),this.sign===`think`&&Object.assign(n,{ballSize:.6,ballX:.86,ballY:1.32});let t=this.sway(e);n.ballTurn=Math.sin(e/420)*(this.sign===`think`||this.sign===`write`?0:.38)*t,this.sign===`heart`&&(n.ballSize+=Math.max(0,Math.sin(e/170))*.06)}this.blinkAt||=e+2500+Math.random()*3500,this.glanceAt||=e+7e3+Math.random()*8e3,e>this.blinkAt&&(this.blinkEnd=e+110,this.blinkAt=e+2600+Math.random()*4200),e>this.glanceAt&&this.mood===`idle`&&(this.glance={x:-.75+Math.random()*.5,y:-.15+Math.random()*.2,until:e+1100},this.glanceAt=e+9e3+Math.random()*9e3);let i=e<this.blinkEnd&&this.mood!==`sleep`;i&&(n.left=0,n.right=0);let a=this.gold.step(e),o=i||a||this.bits.length>0||r>0||this.sign!==`ball`&&this.mood!==`sleep`&&this.sway(e)>0||this.mood===`reading`||this.mood===`confused`||this.mood===`celebrate`||this.mood===`greet`;for(let e of Object.keys(n)){let r=this.s[e];r.target=n[e];let i=e===`left`||e===`right`;r.step(t,i?900:e===`ship`||e===`book`?130:170,i?50:e===`squash`||e===`y`?13:20)&&(o=!0)}this.ring<1&&(this.ring=Math.min(1,this.ring+t*1.5),o=!0);for(let e of this.bits)e.x+=e.vx*t,e.y+=e.vy*t,e.vx*=1-2.6*t,e.vy*=1-2.6*t,e.life-=t;return this.bits=this.bits.filter(e=>e.life>0),o}page(){if(this.mood!==`reading`)return 0;let e=j(((this.now-this.since)%D-D+750)/750,0,1);return e*e*(3-2*e)}breath(e){return this.mood===`sleep`?j((this.since+4e4-e)/3e3,0,1):0}nextAt(){let e=this.mood===`sleep`?1/0:Math.min(this.blinkAt,this.glanceAt||1/0);return Math.min(e,this.until||1/0,this.target?.until??1/0,this.glance.until>performance.now()?this.glance.until:1/0)}draw(e){let{ctx:t,canvas:n}=this;if(!t)return;let r=Math.round(this.size*M*Math.min(window.devicePixelRatio||1,3));n.width!==r&&(n.width=n.height=r);let i=e=>this.s[e].x,a=e.render(r,N*M,{uTurn:[i(`yaw`),i(`pitch`),i(`roll`)],uPos:[i(`x`),i(`y`),i(`size`)],uSquash:[j(i(`squash`),.6,1.4)],uBall:[i(`ballX`),i(`ballY`),.1,Math.max(0,i(`ballSize`))],uBallForm:[i(`ballTurn`),i(`arch`),j(i(`dim`),0,1)],uFrom:this.gold.from,uTo:this.gold.to,uMark:[j(i(`mark`),0,1),j(i(`bang`),0,1)],uMelt:[this.gold.melt],uHold:this.gold.hold,uDent:this.gold.dent,uLit:this.gold.light,uBook:[j(i(`book`),0,1.1),this.page()],uShip:[j(i(`ship`),0,1.15),this.now/700,j(i(`beam`),0,1)],uEyes:[j(i(`left`),0,1),j(i(`right`),0,1),j(i(`narrow`),0,1)],uLook:[i(`lookX`),i(`lookY`)],uPerk:[i(`perk`)],uFlush:[j(i(`flush`),0,1)],uGlow:[j(i(`glow`),0,1.2)]});if(t.clearRect(0,0,r,r),!a)return;let o=r/(2*N*M);t.lineCap=t.lineJoin=`round`,this.ring<1&&(t.globalAlpha=(1-this.ring)*.5,t.strokeStyle=e.lights[0],t.lineWidth=(.02+.07*(1-this.ring))*o,t.beginPath(),t.arc(r/2,r/2,(.7+1.2*(1-(1-this.ring)**3))*o,0,Math.PI*2),t.stroke());for(let n of this.bits){let i=n.size*o*j(n.life*1.6,0,1);t.globalAlpha=j(n.life*2,0,1),t.fillStyle=e.lights[n.color],t.beginPath(),t.arc(r/2+n.x*o,r/2-n.y*o,i,0,Math.PI*2),t.fill()}t.globalAlpha=1,t.imageSmoothingQuality=`high`,t.drawImage(a,0,0,a.width,a.height,0,0,r,r);let s=this.breath(this.now);s&&this.snore(t,r,o,s,e.lights[0])}snore(e,t,n,r,i){e.strokeStyle=i;for(let i of[0,.5]){let a=((this.now-this.since)/O-i)%1;if(a<=0)continue;let o=(.1+.12*a)*n,s=t/2+(.42+.34*a+Math.sin(a*5)*.05)*n,c=t/2-(.6+.95*a)*n;e.globalAlpha=Math.sin(Math.PI*a)*.9*r,e.lineWidth=Math.max(1,.055*n),e.beginPath(),e.moveTo(s-o,c-o),e.lineTo(s+o,c-o),e.lineTo(s-o,c+o),e.lineTo(s+o,c+o),e.stroke()}e.globalAlpha=1}};let F=[{d:`M30.5 38C25.5 33.8 18 32.2 9.5 32.8V51C18 50.4 25.5 52 30.5 56Z`,fill:`#F1F5F9`},{d:`M33.5 38C38.5 33.8 46 32.2 54.5 32.8V51C46 50.4 38.5 52 33.5 56Z`,fill:`#CBD5E1`},{d:`M32 34V13M32 32 15 20M32 32 49 20`,stroke:`#38BDF8`,width:3.4},{d:`M9.5 19.5a5.5 5.5 0 1 0 11 0a5.5 5.5 0 1 0-11 0ZM43.5 19.5a5.5 5.5 0 1 0 11 0a5.5 5.5 0 1 0-11 0Z`,fill:`#38BDF8`},{d:`M25.5 12a6.5 6.5 0 1 0 13 0a6.5 6.5 0 1 0-13 0Z`,fill:`#FBBF24`}],I=[{d:`M32 21 7.5 53H32Z`,fill:`#F1F5F9`,stroke:`#F1F5F9`,width:2},{d:`M32 21 56.5 53H32Z`,fill:`#CBD5E1`,stroke:`#CBD5E1`,width:2},{d:`M17 56 39 45.5 27.5 38 32.5 31`,stroke:`#0369A1`,width:4,clip:`M32 20 6.5 54H57.5Z`},{d:`M32 23V8.5`,stroke:`#38BDF8`,width:3.4},{d:`M33.5 7.5 47 12.5 33.5 17.5Z`,fill:`#FBBF24`,stroke:`#FBBF24`,width:1.5}];function L(e){let t=document.createElement(`canvas`);t.width=e*2,t.height=e;let n=t.getContext(`2d`);return n&&(n.lineCap=n.lineJoin=`round`,[F,I].forEach((t,r)=>{n.setTransform(e/64,0,0,e/64,r*e,0);let i=n.createLinearGradient(0,0,0,64);i.addColorStop(0,`#1E293B`),i.addColorStop(1,`#0B1220`),n.fillStyle=i,n.beginPath(),n.moveTo(17,2),n.arcTo(62,2,62,62,15),n.arcTo(62,62,2,62,15),n.arcTo(2,62,2,2,15),n.arcTo(2,2,62,2,15),n.fill();for(let e of t){n.save(),e.clip&&n.clip(new Path2D(e.clip));let t=new Path2D(e.d);e.fill&&(n.fillStyle=e.fill,n.fill(t)),e.stroke&&(n.strokeStyle=e.stroke,n.lineWidth=e.width??1,n.stroke(t)),n.restore()}})),t}let R={uSkin:`--dx-ai-mascot`,uCool:`--dx-ai-mascot-cool`,uWarm:`--dx-ai-mascot-warm`,uShade:`--dx-ai-mascot-shade`,uLight:`--dx-ai-mascot-light`,uGold:`--dx-ai-mascot-gold`};function z(e){let t=e.replace(`#`,``),n=parseInt(t.length===3?t.replace(/./g,`$&$&`):t,16)||0;return[(n>>16&255)/255,(n>>8&255)/255,(n&255)/255]}var B=class e{gl;program;canvas;lights=[];lost=!1;at=/* @__PURE__ */ new Map;constructor(e,t,n){this.gl=e,this.program=t,this.canvas=n,this.readTheme()}static create(){let t=document.createElement(`canvas`),n=t.getContext(`webgl`,{alpha:!0,antialias:!1,depth:!1,premultipliedAlpha:!0,preserveDrawingBuffer:!0,powerPreference:`low-power`,failIfMajorPerformanceCaveat:!0});if(!n)return null;let r=n.createProgram();if(!r)return null;for(let[e,t]of[[n.VERTEX_SHADER,`attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}`],[n.FRAGMENT_SHADER,`
precision highp float;
#define STRANDS 14
uniform vec2 uRes;
uniform float uView;
uniform vec3 uTurn;      // yaw, pitch, roll
uniform vec3 uPos;       // x, y, size
uniform float uSquash;
uniform vec4 uBall;     // x, y, z, size
uniform vec3 uBallForm; // turn, how high its feeler arches, how far its light is out
uniform vec4 uFrom[STRANDS]; // the strands of gold it is made of: one end and its thickness
uniform vec4 uTo[STRANDS];   // and the other
uniform float uMelt;     // how far they run into each other
uniform vec2 uMark;      // how far it has become a mark; 0 a question mark, 1 an exclamation mark
uniform vec2 uHold;      // where the feeler holds it
uniform vec2 uLit;       // where its light comes from
uniform vec3 uDent;      // a hole pressed into it: x, y, size
uniform vec2 uBook;       // size, the page being turned (0 to 1)
uniform vec3 uShip;       // size, turn of its lights, beam
uniform sampler2D uEmblems;
uniform vec3 uEyes;      // left open, right open, narrowed from below
uniform vec2 uLook;
uniform float uPerk;     // the other feeler: 1 up, 0 hanging
uniform float uFlush;    // the skin turns warm
uniform float uGlow;     // how far the ball's light reaches
uniform vec3 uSkin;
uniform vec3 uCool;
uniform vec3 uWarm;
uniform vec3 uShade;
uniform vec3 uLight;
uniform vec3 uGold;

vec3 gRoot,gBend,gTip;   // the feeler with the ball: where it leaves the head, its bend, its end
vec3 gRoot2,gBend2,gTip2; // the other one, with a round end

mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float cone(vec3 p,float r1,float r2,float h){ // along +y, round ends
  float b=(r1-r2)/h,a=sqrt(1.-b*b);vec2 q=vec2(length(p.xz),p.y);float k=dot(q,vec2(-b,a));
  if(k<0.)return length(q)-r1;if(k>a*h)return length(q-vec2(0.,h))-r2;return dot(q,vec2(a,b))-r1;
}
float feeler(vec3 p,vec3 A,vec3 B,vec3 C){ // a stalk along a curve, thinner to its end
  vec3 a=B-A,b=A-2.*B+C,c=a*2.,d=A-p;
  float kk=1./max(dot(b,b),.0001),kx=kk*dot(a,b),ky=kk*(2.*dot(a,a)+dot(d,b))/3.,kz=kk*dot(d,a);
  float e=ky-kx*kx,q=kx*(2.*kx*kx-3.*ky)+kz,h=q*q+4.*e*e*e,t;
  if(h>=0.){
    h=sqrt(h);vec2 x=(vec2(h,-h)-q)*.5;vec2 uv=sign(x)*pow(abs(x),vec2(1./3.));
    t=clamp(uv.x+uv.y-kx,0.,1.);
  }else{
    float z=sqrt(-e),v=acos(clamp(q/(e*z*2.),-1.,1.))/3.,m=cos(v),n=sin(v)*1.732050808;
    vec2 u=clamp(vec2(m+m,-n-m)*z-kx,0.,1.);
    vec3 r=d+(c+b*u.x)*u.x,w=d+(c+b*u.y)*u.y;
    t=dot(r,r)<dot(w,w)?u.x:u.y;
  }
  return length(d+(c+b*t)*t)-mix(.085,.042,smoothstep(0.,.5,t));
}
float box(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float strand(vec3 p,vec4 a,vec4 b){ // round ends, as thick at each as it says
  vec3 q=p-a.xyz,e=b.xyz-a.xyz;float h=clamp(dot(q,e)/max(dot(e,e),.0001),0.,1.);
  return length(q-e*h)-mix(a.w,b.w,h);
}
float gold(vec3 p){ // strands of liquid gold that run into each other
  float d=length(p)-1.15;if(d>.25)return d; // not near it
  d=9.;for(int i=0;i<STRANDS;i++)d=smin(d,strand(p,uFrom[i],uTo[i]),uMelt);
  if(uDent.z>.005)d=-smin(-d,length(vec2(length(p.xy-uDent.xy),(p.z-.34)*.6))-uDent.z,.05);
  return d;
}
float mark(vec3 p,float s){ // a question mark or an exclamation mark; its dot is the violet end of the feeler
  p/=s;vec2 q=p.xy-vec2(0.,.34);float r=.36;
  float d=(q.x<0.&&q.y<0.)?min(length(q-vec2(-r,0.)),length(q-vec2(0.,-r))):abs(length(q)-r);
  d=min(d,length(vec2(p.x,p.y-clamp(p.y,-.26,-.02))));
  d=length(vec2(d,p.z))-.135;
  if(uMark.y>.002)d=mix(d,strand(p,vec4(0.,.64,0.,.20),vec4(0.,-.28,0.,.11)),uMark.y);
  return min(d,length(p-vec3(0.,-.68,0.))-.165)*s;
}
vec3 toHead(vec3 p){
  p.xy-=uPos.xy;p/=uPos.z;
  p.y/=uSquash;p.xz*=sqrt(uSquash);
  p.xy=rot(uTurn.z)*p.xy;p.yz=rot(-uTurn.y)*p.yz;p.xz=rot(-uTurn.x)*p.xz;
  return p;
}
vec3 fromHead(vec3 p){
  p.xz=rot(uTurn.x)*p.xz;p.yz=rot(uTurn.y)*p.yz;p.xy=rot(-uTurn.z)*p.xy;
  p.y*=uSquash;p.xz/=sqrt(uSquash);
  return p*uPos.z+vec3(uPos.xy,0.);
}
float head(vec3 p){
  vec3 h=toHead(p);
  vec3 k=vec3(h.x*.93,h.y,h.z*1.06);
  float d=cone(k-vec3(0.,-.50,.05),.34,.78,.60);
  d*=uPos.z*.85;
  d=smin(d,min(min(feeler(p,gRoot,gBend,gTip),length(p-gTip)-mix(.06,.09,min(uMark.x*5.,1.))),min(feeler(p,gRoot2,gBend2,gTip2),length(p-gTip2)-.11)),.12);
  return d;
}
float ball(vec3 p){
  p-=uBall.xyz;p.xz=rot(uBallForm.x)*p.xz;
  float s=max(uBall.w,.001);
  float d=gold(p/s)*s*.88;
  return uMark.x>.002?mix(d,mark(p,s*.95),uMark.x):d;
}
vec3 toBook(vec3 p){ // the open book's own space, its covers towards us; x runs out from the spine on both sides
  p.xy-=uPos.xy;p-=vec3(0.,-1.0-(1.-uBook.x)*.7,.80);p/=max(uBook.x*1.22,.001);
  p.yz=rot(.40)*p.yz;return p;
}
vec3 leaf(vec3 p,float side){p.x*=side;p.xz=rot(-.36)*p.xz;return p;}
vec2 book(vec3 p){ // distance, 2 cover, 3 paper, 4 ribbon
  p=toBook(p);
  vec3 q=leaf(p,p.x<0.?-1.:1.);
  float bulge=.05*sin(clamp(q.x/.62,0.,1.)*3.14);
  float cover=box(q-vec3(.35,0.,0.),vec3(.35,.45,.026),.024);
  vec2 back=vec2(length(p.xz-vec2(0.,-.035))-.075,abs(p.y)-.44); // the spine, with raised bands
  back.x-=.014*smoothstep(.035,.015,abs(abs(p.y)-.24));
  cover=min(cover,length(max(back,0.))+min(max(back.x,back.y),0.)-.01);
  float paper=box(q-vec3(.335,.035,-.115-bulge*.5),vec3(.315,.435,.085+bulge*.5),.012);
  if(uBook.y>.01){ // one page on its way from right to left
    float a=mix(.45,2.69,uBook.y);vec3 t=p-vec3(0.,.07,-.10);
    t.xz=vec2(t.x*cos(a)-t.z*sin(a),t.x*sin(a)+t.z*cos(a));
    t.z+=.10*sin(clamp(t.x/.62,0.,1.)*3.14)*(1.-uBook.y*2.);
    paper=min(paper,box(t-vec3(.31,0.,0.),vec3(.31,.415,.008),.006)*.8);
  }
  float ribbon=box(p-vec3(.05,-.52,-.03),vec3(.035,.14,.01),.008);
  vec2 r=cover<paper?vec2(cover,2.):vec2(paper,3.);
  if(ribbon<r.x)r=vec2(ribbon,4.);
  return r*vec2(uBook.x*.95,1.);
}
vec3 toShip(vec3 p){
  p.xy-=uPos.xy;p/=uPos.z;p.xy=rot(uTurn.z)*p.xy;p.y+=.60;p.yz=rot(.24)*p.yz;return p/max(uShip.x,.001);
}
float dish(vec3 p,vec3 r){float a=length(p/r),b=length(p/(r*r));return a*(a-1.)/b;}
vec2 ship(vec3 p){ // distance, 5 hull, 6 lights
  p=toShip(p);
  float hull=smin(dish(p,vec3(1.34,.21,1.34)),dish(p+vec3(0.,.12,0.),vec3(.72,.27,.72)),.10);
  hull=min(hull,length(vec2(length(p.xz)-.70,p.y-.17))-.055);
  float a=atan(p.z,p.x)+uShip.y,n=.7853982;a=mod(a+n*.5,n)-n*.5;
  float l=length(p.xz);vec3 q=vec3(l*cos(a)-1.10,p.y-.075,l*sin(a));
  float lamp=length(q)-.095;
  return (hull<lamp?vec2(hull,5.):vec2(lamp,6.))*vec2(uShip.x*uPos.z*.7,1.);
}
vec2 map(vec3 p){
  vec2 r=vec2(head(p),0.);
  float d=ball(p);if(d<r.x)r=vec2(d,1.);
  if(uBook.x>.02){vec2 b=book(p);if(b.x<r.x)r=b;}
  if(uShip.x>.02){vec2 b=ship(p);if(b.x<r.x)r=b;}
  return r;
}
vec3 normal(vec3 p){
  vec2 e=vec2(.004,-.004);
  return normalize(e.xyy*map(p+e.xyy).x+e.yyx*map(p+e.yyx).x+e.yxy*map(p+e.yxy).x+e.xxx*map(p+e.xxx).x);
}
float eye(vec2 q,float side,float open){ // an almond, its outer corner up
  vec2 e=rot(side*mix(-.12,.28,min(open,1.)))*q;
  float w=mix(.19,.27,open),h=mix(.012,.185,open);
  e.y+=(1.-open)*(.05-e.x*e.x*2.2); // a shut lid hangs in a curve
  float b=(w*w-h*h)/(2.*h);e=abs(e);
  float d=(e.y*w>b*(e.x-w)?length(e-vec2(0.,-b))-(b+h):length(e-vec2(w,0.)))-.022;
  if(uEyes.z>.01)d=max(d,.30-length(q-vec2(0.,-.30-.12*(1.-uEyes.z))));
  return d;
}
void main(){
  vec2 uv=(gl_FragCoord.xy*2.-uRes)/uRes.y*uView;
  vec3 ro=vec3(uv*.86,5.),rd=normalize(vec3(uv*.14,-5.));
  gRoot=fromHead(vec3(.22,.74,0.));gBend=gRoot+(fromHead(vec3(.1,1.,0.))-fromHead(vec3(0.)))*uBallForm.y;
  gTip=uBall.xyz+vec3(uHold.x*cos(uBallForm.x),uHold.y,-uHold.x*sin(uBallForm.x))*uBall.w*(1.-uMark.x)-vec3(0.,uMark.x*uBall.w*.68,0.);
  gRoot2=fromHead(vec3(-.24,.74,0.));gBend2=fromHead(vec3(-.24,1.16,0.));
  gTip2=fromHead(vec3(-.62-.18*(1.-uPerk),.80+.42*uPerk,.05));
  float t=2.6,m=-1.;
  for(int i=0;i<64;i++){
    vec2 h=map(ro+rd*t);
    if(h.x<.0025){m=h.y;break;}
    t+=h.x;
    if(t>7.)break;
  }
  vec2 away=uv-uBall.xy-uLit*uBall.w;
  float halo=uGlow*exp(-dot(away,away)*7.)*smoothstep(0.,.3,uBall.w);
  if(m<-.5){
    float a=halo*.34;vec3 lit=mix(uGold,uLight,.15);
    vec2 b=rot(uTurn.z)*(uv-uPos.xy)/uPos.z;float down=-b.y-.72; // the saucer's beam
    if(uShip.z>.01&&down>0.){float c=uShip.z*.5*smoothstep(.0,.12,down)*exp(-down*2.6)*(1.-smoothstep(.6,1.,abs(b.x)/(.42+down*.55)));if(c>a){a=c;lit=mix(uSkin,uLight,.25);}}
    gl_FragColor=vec4(lit*a,a);return;
  }
  vec3 p=ro+rd*t,n=normal(p),v=-rd;
  vec3 key=normalize(vec3(-.45,.85,.75));
  float wrap=clamp(dot(n,key)*.55+.45,0.,1.);
  float fres=pow(1.-clamp(dot(n,v),0.,1.),2.6);
  float spec=pow(clamp(dot(n,normalize(key+v)),0.,1.),30.);
  // The assistant's own gradient, across the head as in its icon.
  float g=dot(p.xy-uPos.xy,vec2(.66,-.75));
  vec3 skin=mix(mix(uCool,uSkin,smoothstep(-.75,0.,g)),uWarm,smoothstep(.12,1.05,g)*.85);
  skin=mix(skin,uWarm,uFlush*.6);
  vec3 col;
  if(m>5.5){
    col=mix(uGold,uLight,.55*smoothstep(.3,1.,n.z));
  }else if(m>4.5){ // brushed metal that takes the gradient's colours
    vec3 base=mix(uLight,mix(uCool,uSkin,smoothstep(-.6,.6,p.x-uPos.x)),.38);
    col=mix(mix(uShade,base,.55),base,smoothstep(.15,.75,wrap));
    col=mix(col,uWarm,.45*smoothstep(-.1,-.9,n.y));
    col=mix(col,uLight,spec*.8+fres*.25);
  }else if(m>3.5){
    col=uWarm*mix(.75,1.,wrap);
  }else if(m>1.5){
    vec3 b=toBook(p);float side=b.x<0.?-1.:1.;vec3 q=leaf(b,side);
    if(m>2.5){ // the edges of the pages
      float line=.5+.5*sin((q.z+.02*sin(q.x*5.))*120.);
      vec3 base=mix(uLight,uSkin,.06+.42*line*step(.6,abs(n.y)+abs(n.x)*.8));
      col=mix(base*.72,base,smoothstep(.1,.7,wrap));
    }else{
      vec3 base=mix(uCool,uShade,.42);
      vec2 c=vec2(q.x-.37,q.y),e=abs(c)-vec2(.27,.385);
      float front=step(.0,q.z)*step(.085,abs(b.x));
      float frame=max(e.x,e.y);
      base=mix(base,mix(uSkin,uLight,.45),front*(1.-smoothstep(.006,.016,abs(frame)))); // a line round the cover
      base=mix(base,mix(uSkin,uLight,.45),front*smoothstep(.0,.012,abs(c.x)+abs(c.y)-.60)*step(frame,0.)); // its corners
      base=mix(base,mix(uSkin,uLight,.45),(1.-front)*smoothstep(.028,.018,abs(abs(b.y)-.24)));
      vec2 k=vec2(c.x*side,c.y)/.46+.5;
      if(front>.5&&k.x>0.&&k.x<1.&&k.y>0.&&k.y<1.){
        vec4 icon=texture2D(uEmblems,vec2((k.x+(side<0.?0.:1.))*.5,k.y));
        base=mix(base,icon.rgb,icon.a);
      }
      col=mix(base*.66,base,smoothstep(.12,.70,wrap))+spec*.16;
    }
  }else if(m>.5){
    vec3 amber=mix(uGold,uWarm,.32)*.82;
    vec3 gold=mix(uGold,mix(uShade,uLight,.62),uBallForm.z);amber=mix(amber,mix(uShade,uLight,.30),uBallForm.z);
    col=mix(amber,gold,smoothstep(.12,.68,wrap));
    col=mix(col,mix(gold,uLight,.6),.25*fres+.22*uGlow*smoothstep(.3,1.,n.z));
    col=mix(col,uLight,spec*.75);
  }else{
    col=mix(mix(uShade,skin,.45),skin,smoothstep(.10,.72,wrap));
    col=mix(col,mix(uCool,uLight,.55),fres*.55*smoothstep(-.5,.6,n.y));
    col=mix(col,uWarm,fres*.5*smoothstep(.1,-.8,n.y));
    vec3 s=uBall.xyz-p;
    col+=uGold*uGlow*.26*clamp(dot(n,normalize(s)),0.,1.)*exp(-dot(s,s)*1.6)*smoothstep(0.,.3,uBall.w);
    col=mix(col,uLight,spec*.42);
    vec3 h=toHead(p);
    float len=max(length(h),.001);
    vec2 q=vec2(atan(h.x,h.z),asin(clamp(h.y/len,-1.,1.)))*.82-uLook;
    float px=2.4*uView/uRes.y,front=step(0.,h.z);
    float d=min(eye(q-vec2(-.31,-.02),-1.,uEyes.x),eye(q-vec2(.31,-.02),1.,uEyes.y));
    float lit=front*(1.-smoothstep(-px,px,d));
    col=mix(col,uShade,front*.28*exp(-max(d,0.)*16.)*(1.-lit)); // set into the head
    col=mix(col,mix(uLight,mix(uLight,uSkin,.35),smoothstep(.02,-.16,q.y)),lit);
  }
  gl_FragColor=vec4(clamp(col,0.,1.),1.);
}`]]){let i=n.createShader(e);if(!i)return null;n.shaderSource(i,t),n.compileShader(i),n.attachShader(r,i)}if(n.linkProgram(r),!n.getProgramParameter(r,n.LINK_STATUS))return null;n.useProgram(r),n.bindBuffer(n.ARRAY_BUFFER,n.createBuffer()),n.bufferData(n.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),n.STATIC_DRAW);let i=n.getAttribLocation(r,`a`);n.enableVertexAttribArray(i),n.vertexAttribPointer(i,2,n.FLOAT,!1,0,0),n.bindTexture(n.TEXTURE_2D,n.createTexture()),n.pixelStorei(n.UNPACK_FLIP_Y_WEBGL,1),n.texImage2D(n.TEXTURE_2D,0,n.RGBA,n.RGBA,n.UNSIGNED_BYTE,L(256)),n.generateMipmap(n.TEXTURE_2D),n.texParameteri(n.TEXTURE_2D,n.TEXTURE_MIN_FILTER,n.LINEAR_MIPMAP_LINEAR),n.texParameteri(n.TEXTURE_2D,n.TEXTURE_WRAP_S,n.CLAMP_TO_EDGE),n.texParameteri(n.TEXTURE_2D,n.TEXTURE_WRAP_T,n.CLAMP_TO_EDGE);let a=new e(n,r,t);return t.addEventListener(`webglcontextlost`,()=>{a.lost=!0}),a}set(e,t){this.at.has(e)||this.at.set(e,this.gl.getUniformLocation(this.program,e));let n=this.at.get(e)??null;t.length===1?this.gl.uniform1f(n,t[0]):t.length===2?this.gl.uniform2fv(n,t):t.length===3?this.gl.uniform3fv(n,t):this.gl.uniform4fv(n,t)}readTheme(){let e=getComputedStyle(document.documentElement),t=t=>e.getPropertyValue(t).trim();for(let[e,n]of Object.entries(R))this.set(e,z(t(n)));this.lights=[`--dx-ai-mascot`,`--dx-ai-mascot-cool`,`--dx-ai-mascot-gold`,`--dx-ai-mascot-warm`].map(t)}render(e,t,n){if(this.lost)return null;let{gl:r,canvas:i}=this,a=Math.min(e*2,900);i.width!==a&&(i.width=i.height=a),r.viewport(0,0,a,a),this.set(`uRes`,[a,a]),this.set(`uView`,[t]);for(let[e,t]of Object.entries(n))this.set(e,t);return r.drawArrays(r.TRIANGLES,0,3),i}};let V=9e4;var H=class{buddies=/* @__PURE__ */ new Set;renderer=null;frame=0;timer=0;last=0;active=0;asleep=!1;deletes=0;lastDelete=0;lastMove=0;stop=null;add(e,t){if((!this.renderer||this.renderer.lost)&&(this.renderer=B.create()),!this.renderer)return null;let n=new P(e,t,()=>this.wake());return this.buddies.add(n),this.stop||this.listen(),this.active=performance.now(),this.wake(),n}remove(e){e.destroy(),this.buddies.delete(e),this.buddies.size||(this.stop?.(),this.stop=null,cancelAnimationFrame(this.frame),clearTimeout(this.timer),this.frame=0)}show(e,t){e.visible=t,t&&(e.measure(),this.wake())}each(e){this.buddies.forEach(t=>{t.visible&&e(t)})}wake=()=>{this.frame||document.hidden||(clearTimeout(this.timer),this.last=0,this.frame=requestAnimationFrame(this.tick))};tick=e=>{this.frame=0;let t=this.last?Math.min((e-this.last)/1e3,.05):1/60;this.last=e;let n=s()===`idle`&&c()===`ball`;!this.asleep&&n&&e-this.active>V&&(this.asleep=!0,this.each(t=>t.feel(`sleep`,e)));let r=!1,i=this.asleep||!n?1/0:this.active+V;this.each(n=>{n.step(e,t)&&(r=!0),this.renderer&&n.draw(this.renderer),i=Math.min(i,n.nextAt())}),document.hidden||this.frame||(r?this.frame=requestAnimationFrame(this.tick):i<1/0&&(this.timer=window.setTimeout(this.wake,Math.max(30,i-e+5))))};stir(e){this.active=e,this.asleep&&(this.asleep=!1,this.each(t=>t.feel(s(),e,c())))}listen(){let e=e=>{let t=performance.now();t-this.lastMove<30||(this.lastMove=t,this.stir(t),this.each(n=>n.pointer(e.clientX,e.clientY,t,!0)))},t=e=>{let t=performance.now();this.stir(t),this.each(n=>{n.lookAt(e.clientX,e.clientY,t+2600),e.target instanceof Node&&n.canvas.closest(`button`)?.contains(e.target)&&n.boop()})},n=e=>{if(e.metaKey||e.ctrlKey||e.altKey)return;let t=performance.now();this.stir(t);let n=e.target instanceof HTMLElement?e.target:null;if(n instanceof HTMLInputElement&&n.type===`password`){this.each(e=>e.feel(`private`,t));return}e.key===`Backspace`||e.key===`Delete`?(this.deletes=t-this.lastDelete<1200?this.deletes+1:1,this.lastDelete=t,this.deletes===14&&this.each(e=>e.feel(`confused`,t))):this.deletes=0;let r=n&&U(n);this.each(e=>{r&&e.lookAt(r.x,r.y,t+2200),e.key()})},r=e=>{let t=e.target instanceof HTMLInputElement&&e.target.type===`password`,n=performance.now();e.type===`focusin`&&t&&this.each(e=>e.feel(`private`,n)),e.type===`focusout`&&t&&this.each(e=>e.feel(s(),n,c()))},i=()=>this.buddies.forEach(e=>e.measure()),a=()=>{document.hidden||this.wake()},o=new MutationObserver(()=>{this.renderer?.readTheme(),this.wake()});o.observe(document.documentElement,{attributes:!0,attributeFilter:[`class`,`data-theme`,`style`]});let l={passive:!0,capture:!0};window.addEventListener(`pointermove`,e,l),window.addEventListener(`pointerdown`,t,l),window.addEventListener(`keydown`,n,l),window.addEventListener(`focusin`,r,l),window.addEventListener(`focusout`,r,l),window.addEventListener(`resize`,i,l),window.addEventListener(`scroll`,i,l),document.addEventListener(`visibilitychange`,a),this.stop=()=>{o.disconnect(),window.removeEventListener(`pointermove`,e,l),window.removeEventListener(`pointerdown`,t,l),window.removeEventListener(`keydown`,n,l),window.removeEventListener(`focusin`,r,l),window.removeEventListener(`focusout`,r,l),window.removeEventListener(`resize`,i,l),window.removeEventListener(`scroll`,i,l),document.removeEventListener(`visibilitychange`,a)}}};function U(e){if(e.isContentEditable){let e=window.getSelection(),t=e?.rangeCount?e.getRangeAt(0).getBoundingClientRect():null;if(t&&(t.left||t.top))return{x:t.left,y:t.top}}if(!e.isContentEditable&&!(e instanceof HTMLInputElement)&&!(e instanceof HTMLTextAreaElement))return null;let t=e.getBoundingClientRect();return{x:t.left+t.width/2,y:Math.min(t.top+t.height/2,window.innerHeight)}}let W=new H,G=[`greet`,`shy`,`think`,`write`,`bulb`,`question`,`alert`,`heart`,`out`,`tick`,`lock`,`moon`],K=`
.kl{--dx-ai-mascot:#8b5cf6;--dx-ai-mascot-cool:#6366f1;--dx-ai-mascot-warm:#ec4899;--dx-ai-mascot-shade:#3b1d8f;--dx-ai-mascot-light:#ffffff;--dx-ai-mascot-gold:#fbbf24;
--l:color-mix(in srgb,currentColor 22%,transparent);border-radius:16px;overflow:hidden;background:color-mix(in srgb,#8b5cf6 13%,transparent);margin:0 0 24px}
.kl *{box-sizing:border-box}.kl-top{display:grid;place-items:center;padding:84px 16px 44px}.kl-kee{position:relative;width:min(240px,56vw);aspect-ratio:1;pointer-events:none}
.kl-kee canvas{position:absolute;inset:-35%;width:170%;height:170%;max-width:none}.kl-kee img{width:100%}
.kl-found{display:flex;gap:9px;justify-content:center;flex-wrap:wrap;padding:0 16px 22px}.kl-found i{width:12px;height:12px;border-radius:50%;border:1.5px solid var(--l);transition:background .3s,border-color .3s}.kl-found i.on{background:#fbbf24;border-color:#d99a06}
.kl-play{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;padding:20px;border-top:1px solid var(--l)}
.kl textarea,.kl input{font:inherit;font-size:16px;color:inherit;background:transparent;border:1px solid var(--l);border-radius:8px;padding:10px 12px;width:100%;min-height:46px}.kl textarea{grid-column:1/-1;resize:vertical;min-height:92px}
.kl button{font:inherit;font-weight:500;color:inherit;background:transparent;border:1px solid var(--l);border-radius:8px;min-height:46px;padding:0 16px;cursor:pointer}.kl button:hover{border-color:#8b5cf6}.kl :focus-visible{outline:3px solid #8b5cf6;outline-offset:2px}
.kl-row{display:flex;gap:12px;flex-wrap:wrap}.kl-row button{flex:1 1 auto}
@media(max-width:560px){.kl-play{grid-template-columns:minmax(0,1fr)}}`;function q(e){e.className=`kl`,e.innerHTML=`<style>${K}</style><div class="kl-top"><div class="kl-kee"></div></div><div class="kl-found" role="img"></div>
<div class="kl-play"><textarea aria-label="A page to write" placeholder="Write something"></textarea><input type="password" autocomplete="off" aria-label="A password box (nothing is kept)" placeholder="Password">
<div class="kl-row"><button type="button" data-do="ask">Ask Kee</button><button type="button" data-do="publish">Publish</button><button type="button" data-do="like" aria-label="Thumbs up">👍</button></div></div>`;let t=e.querySelector(`.kl-kee`),n=e.querySelector(`.kl-found`),r=e.dataset.still??``,i=document.createElement(`canvas`);for(let[e,t]of Array.from(K.matchAll(/(--dx-ai-mascot[a-z-]*):(#[0-9a-f]{6})/g),e=>[e[1],e[2]]))document.documentElement.style.setProperty(e,t);let a=window.matchMedia(`(prefers-reduced-motion: reduce)`).matches?null:W.add(i,t.clientWidth);if(!a){t.innerHTML=`<img src="${r}" alt="Kee, a small violet alien with a golden ball on one feeler">`,n.remove(),e.querySelector(`.kl-play`).remove();return}t.append(i),a.measure(),new IntersectionObserver(e=>W.show(a,e[e.length-1].isIntersecting)).observe(t),n.innerHTML=G.map(()=>`<i></i>`).join(``);let s=/* @__PURE__ */ new Set,c=()=>{let e=a.showing();for(let t of[e.mood,e.sign])G.includes(t)&&!s.has(t)&&(s.add(t),n.children[s.size-1].className=`on`);n.setAttribute(`aria-label`,`${s.size} of ${G.length} found`)};c(),window.setInterval(c,250);let l=[],u=(e,t)=>l.push(window.setTimeout(t,e)),d=(e,t)=>{o(`idle`),o(e,t)},f=[()=>d(`happy`,`bulb`),()=>d(`confused`),()=>{d(`idle`,`alert`),u(4500,()=>d(`happy`,`tick`))},()=>d(`failed`)],p=0,m={ask:()=>{o(`reading`,`think`),u(2600,()=>o(`reading`,`write`)),u(5200,f[p++%f.length])},publish:()=>d(`celebrate`),like:()=>d(`happy`,`heart`)};e.querySelectorAll(`[data-do]`).forEach(e=>e.addEventListener(`click`,()=>{l.forEach(clearTimeout),l=[],m[e.dataset.do]()}))}document.querySelectorAll(`[data-kee-live]`).forEach(q)})();