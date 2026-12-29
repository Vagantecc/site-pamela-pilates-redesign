{
const d=document,$=(s,r=d)=>r.querySelector(s),$$=(s,r=d)=>[...r.querySelectorAll(s)];
const lim=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,t)=>a+(b-a)*t,sua=t=>t*t*(3-2*t);
const raiz=d.documentElement,cv=$('#palco');
/* celular deitado não tem altura para o palco: usa a página comum */
const deitado=()=>innerHeight<480&&innerWidth>innerHeight,baixo=deitado();addEventListener('resize',()=>{if(deitado()!==baixo)location.reload()});
const gl=matchMedia('(prefers-reduced-motion:reduce)').matches||baixo?null:cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'});

/* menu, formulário e medição funcionam com ou sem o palco */
const menu=$('#menu');$('.ab').onclick=()=>menu.showModal();$('.fe',menu).onclick=()=>menu.close();
menu.addEventListener('click',e=>{if(e.target===menu||e.target.closest('nav a'))menu.close()});
const f=$('#triagem-form'),qs=$$('.q',f);let q=0,toque=false;
const monta=()=>{const v=n=>f.elements[n].value;let t='Olá, Pâmela! Vim pelo site.';
  if(v('motivo'))t+=` Procuro o Pilates por causa de: ${v('motivo')}.`;if(v('turno'))t+=` Prefiro horário ${v('turno')}.`;
  if(v('cidade'))t+=v('cidade')==='outra cidade'?' Sou de outra cidade.':` Sou de ${v('cidade')}.`;
  t+=' Quero agendar uma avaliação.';$('#triagem-msg').textContent=t;$('#triagem-ir').href='https://wa.me/5551992831379?text='+encodeURIComponent(t)};
const vai=n=>{q=n;qs.forEach((x,i)=>x.classList.toggle('on',i===q));$('#et-n').textContent=q<3?`Pergunta ${q+1} de 3`:'Sua mensagem está pronta';$('#et-v').hidden=!q;$('#et-p').hidden=q>2};
f.addEventListener('pointerdown',()=>toque=true);
f.addEventListener('keydown',e=>{toque=false;if(e.key==='Enter'&&e.target.type==='radio'){e.preventDefault();monta();vai(Math.min(3,q+1));$('input,a',qs[q])?.focus()}});
f.addEventListener('change',()=>{monta();if(toque)setTimeout(()=>vai(Math.min(3,q+1)),260)});$('#et-v').onclick=()=>vai(q-1);$('#et-p').onclick=()=>vai(Math.min(3,q+1));f.addEventListener('submit',e=>e.preventDefault());monta();vai(0);
const dia=new Intl.DateTimeFormat('en-US',{weekday:'short',timeZone:'America/Sao_Paulo'}).format(new Date);
$$('tr[data-d]').forEach(t=>t.classList.toggle('hoje',t.dataset.d.includes(dia)));
window.dataLayer=window.dataLayer||[];
d.addEventListener('click',e=>{const a=e.target.closest('a[data-cta]');if(a)window.dataLayer.push({event:/wa\.me/.test(a.href)?'clique_whatsapp':'clique_mapa',origem:a.dataset.cta,pagina:location.pathname})});

if(gl)palco();

function palco(){
raiz.classList.add('vivo');
const cor=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255);
/* ---------- sombreadores ---------- */
const VS=`#version 300 es
in vec2 p;uniform vec4 R;uniform vec2 T;uniform vec3 Z;uniform vec4 C;out vec2 uv;
void main(){vec2 q=R.xy+p*R.zw;q=(q-Z.xy)*Z.z+Z.xy;uv=C.xy+p*C.zw;gl_Position=vec4(q.x/T.x*2.-1.,1.-q.y/T.y*2.,0,1);}`;
/* M: x progresso, y modo (0 círculo, 1 sobe, 2 desce, 3 lado), zw centro. Os pontos crescem até fechar */
const COMUM=`#version 300 es
precision highp float;in vec2 uv;out vec4 o;uniform vec2 T;uniform float K;uniform vec4 M;
const mat2 G=mat2(.8660254,.5,-.5,.8660254);
vec2 centro(vec2 x){return transpose(G)*((floor(G*x/K)+.5)*K);}
float ponto(vec2 x,vec2 c,float r){return r<=.002?0.:smoothstep(.9,-.9,length(x-c)-r*K*.76);}
float abre(vec2 x,vec4 m){if(m.x>=1.)return 1.;if(m.x<=0.)return 0.;vec2 c=centro(x);float g;
 if(m.y<.5)g=length(c-m.zw)/max(length(max(m.zw,T-m.zw)),1.);else if(m.y<1.5)g=1.-c.y/T.y;else if(m.y<2.5)g=c.y/T.y;else g=c.x/T.x;
 return ponto(x,c,clamp((m.x*1.42-g)/.42,0.,1.));}
`;
const FUNDO=COMUM+`uniform vec3 A,B,F,S;uniform float Y;uniform vec3 O;uniform vec3 N[3];uniform vec3 NC;
float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float nuvem(vec2 x,vec3 k){vec2 q=(x-k.xy)/k.z;q.y*=2.3;float b=0.;b=max(b,1.-length(q)*1.15);b=max(b,1.-length(q-vec2(.48,.22))*1.7);b=max(b,1.-length(q+vec2(.5,-.26))*1.6);b*=step(q.y,.62);
 return clamp((b+(n(q*4.+k.z)-.5)*.5)*1.9,0.,1.)*smoothstep(.02,.22,b);}
void main(){vec2 x=vec2(gl_FragCoord.x,T.y-gl_FragCoord.y);float m=abre(x,M);if(m<=0.)discard;
 vec3 c=mix(A,B,clamp(x.y/T.y,0.,1.));c+=(h(x)-.5)*.014;vec2 k=centro(x);
 if(O.z>0.){float e=length(k-O.xy)/O.z;c=mix(c,S,ponto(x,k,clamp((1.22-e)/.36,0.,1.)));}
 for(int i=0;i<3;i++)if(N[i].z>0.){float u=nuvem(k,N[i]);c=mix(c,NC,ponto(x,k,u*.86)*step(.06,u));}
 if(Y<T.y)c=mix(c,F+(h(x)-.5)*.014,smoothstep(Y-.8,Y+.8,x.y));
 o=vec4(c*m,m);}`;
const IMG=COMUM+`uniform sampler2D I;uniform vec4 L;uniform vec4 D;uniform vec3 TI,PA;uniform vec4 R;uniform vec3 Z;uniform vec4 C;uniform float SO;
void main(){vec2 x=vec2(gl_FragCoord.x,T.y-gl_FragCoord.y);float m=abre(x,M)*abre(x,L);if(m<=0.)discard;
 if(SO>.5){o=vec4(PA*m,m);return;}
 vec4 t=texture(I,uv);
 /* D: impressão em retícula que vira foto. x progresso, y modo, zw centro */
 if(D.x<1.){float g=abre(x,D);if(g<1.){vec2 k=centro(x);vec2 q=((k-Z.xy)/Z.z+Z.xy-R.xy)/R.zw;vec4 s=texture(I,clamp(C.xy+q*C.zw,0.,1.));float l=s.a>.01?dot(s.rgb/s.a,vec3(.3,.59,.11)):1.;
  vec3 r=mix(PA,TI,ponto(x,k,sqrt(clamp(1.02-l*1.02,0.,1.))*.98));t=mix(vec4(r,1.)*t.a,t,g);}}
 o=t*m;}`;
const prog=(fs)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,fs]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}
  gl.bindAttribLocation(p,0,'p');gl.linkProgram(p);const u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i);u[a.name]=gl.getUniformLocation(p,a.name)}return{p,u}};
const PF=prog(FUNDO),PI=prog(IMG);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);

/* ---------- imagens ---------- */
let sujo=true;const tex={};
function tx(mip){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);for(const[k,v]of[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_MIN_FILTER,mip?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,k,v);return t}
const sobeTex=(t,b,mip)=>{gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!(b instanceof ImageBitmap));gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,b);if(mip)gl.generateMipmap(gl.TEXTURE_2D)};
const abreImg=async b=>{try{return await createImageBitmap(b,{premultiplyAlpha:'premultiply'})}catch{const i=new Image;i.src=URL.createObjectURL(b);await i.decode();URL.revokeObjectURL(i.src);return i}};
function foto(n,src){const o=tex[n]={w:1,h:1,ok:false,src};return o}
async function pega(o){if(o.ped)return;o.ped=true;try{const b=await abreImg(await(await fetch(o.src)).blob());o.w=b.width;o.h=b.height;o.t=tx(true);sobeTex(o.t,b,true);b.close?.();o.ok=true;sujo=true}catch{o.ped=false}}
/* sequência: guarda os arquivos comprimidos e abre só os quadros próximos, para poupar memória */
class Filme{constructor(p,n){this.p=p;this.n=n;this.b=[];this.v=new Map;this.at=-1;this.w=1;this.h=1;this.ok=false}
  async carrega(){if(this.ped)return;this.ped=true;const ord=[0];for(const s of[8,4,2,1])for(let i=0;i<this.n;i+=s)if(!ord.includes(i))ord.push(i);
    let k=0;const um=async()=>{while(k<ord.length){const i=ord[k++];try{this.b[i]=await(await fetch(`v2/${this.p}/${String(i+1).padStart(3,'0')}.webp`)).blob();if(Math.abs(i-(this.q||0))<9)this.quer(this.q||0)}catch{}}};await Promise.all([um(),um(),um(),um(),um(),um()])}
  abre(i){if(this.v.has(i)||!this.b[i])return;this.v.set(i,null);abreImg(this.b[i]).then(b=>{if(Math.abs(i-this.q)>10){b.close?.();this.v.delete(i);return}this.v.set(i,b);sujo=true})}
  quer(q){this.q=q=Math.round(lim(q,0,this.n-1));for(let k=0;k<7;k++){this.abre(q+k);this.abre(q-k)}for(const[i,b]of this.v)if(b&&Math.abs(i-q)>10){b.close?.();this.v.delete(i)}
    let m=-1;for(const[i,b]of this.v)if(b&&(m<0||Math.abs(i-q)<Math.abs(m-q)))m=i;
    if(m>=0&&m!==this.at&&(this.at<0||Math.abs(m-q)<Math.abs(this.at-q)||this.at!==q)){const b=this.v.get(m);this.t??=tx(false);sobeTex(this.t,b,false);this.at=m;this.w=b.width;this.h=b.height;this.ok=true}}}
const FA=new Filme('a',72),FB=new Filme('b',76);
for(const n of['anda','sobe','senta','tapete','cadeira','planta'])foto(n,`v2/${n}.webp`);
for(const[n,s]of Object.entries({sala:'estudio-pilates-sala-aparelhos',parede:'estudio-pilates-centro-novo-hamburgo',g1:'estudio-pilates-bola-trapezio',g2:'pamela-scarpatti-estudio-aparelhos',g3:'estudio-pilates-cadillac-reformer',g4:'estudio-pilates-movimento-que-cura-espelho',g5:'estudio-pilates-plantas-parede-verde',g6:'pilates-aparelhos-cadillac',solo:'pilates-no-solo-tapete'}))foto(n,`img/${s}.webp`);

/* ---------- desenho ---------- */
let W=1,H=1,dpr=1,alto=false,topo=86,mask=[1,0,0,0],zoom=[0,0,1];
const tela=()=>{dpr=Math.min(devicePixelRatio||1,2,Math.sqrt(4.6e6/(cv.clientWidth*cv.clientHeight)));cv.width=Math.round(cv.clientWidth*dpr);cv.height=Math.round(cv.clientHeight*dpr);W=cv.clientWidth;H=cv.clientHeight;alto=W/H<1;topo=$('.topo').offsetHeight;gl.viewport(0,0,cv.width,cv.height);sujo=true};
const base=(P,r,z)=>{gl.useProgram(P.p);const u=P.u;gl.uniform2f(u.T,cv.width,cv.height);gl.uniform1f(u.K,(alto?7:9)*dpr);gl.uniform4f(u.M,mask[0],mask[1],mask[2]*dpr,mask[3]*dpr);gl.uniform4f(u.R,...r.map(v=>v*dpr));gl.uniform3f(u.Z,z[0]*dpr,z[1]*dpr,z[2]);return u};
function fundo(o){const u=base(PF,[0,0,W,H],[0,0,1]);gl.uniform4f(u.C,0,0,1,1);gl.uniform3f(u.A,...cor(o.a));gl.uniform3f(u.B,...cor(o.b));gl.uniform3f(u.F,...cor(o.piso||o.b));gl.uniform1f(u.Y,(o.y??H+9)*dpr);
  const s=o.sol||[0,0,0];gl.uniform3f(u.O,s[0]*dpr,s[1]*dpr,s[2]*dpr);gl.uniform3f(u.S,...cor(o.cs||'#f7baac'));gl.uniform3f(u.NC,...cor(o.cn||'#fbf6ee'));
  const n=[0,1,2].flatMap(i=>(o.nuv?.[i]||[0,0,0]).map(v=>v*dpr));gl.uniform3fv(u['N[0]'],n);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
const CHEIO=[1,0,0,0];
function poe(t,r,o={}){if(!t.ok){t.carrega?t.carrega():pega(t);if(!o.sombra)return}const c=o.c||[0,0,1,1],k=o.vira?[c[0]+c[2],c[1],-c[2],c[3]]:c,u=base(PI,r,o.z||zoom);
  gl.uniform4f(u.C,...k);const m=(n,v)=>gl.uniform4f(n,v[0],v[1],v[2]*dpr,v[3]*dpr);m(u.L,o.l||CHEIO);m(u.D,o.d||CHEIO);gl.uniform3f(u.TI,...cor(o.ti||'#26443a'));gl.uniform3f(u.PA,...cor(o.pa||'#fbf6ee'));gl.uniform1f(u.SO,0);
  gl.bindTexture(gl.TEXTURE_2D,t.t);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
function faixa(y,c){const u=base(PI,[0,y,W,H-y+2],[0,0,1]);gl.uniform4f(u.C,0,0,1,1);gl.uniform4f(u.L,...CHEIO);gl.uniform4f(u.D,...CHEIO);gl.uniform1f(u.SO,1);gl.uniform3f(u.PA,...cor(c));gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
/* figura em pé: centro x, base y, altura */
const fig=(n,x,y,h,o)=>{const t=tex[n],w=h*t.w/t.h;poe(t,[x-w/2,y-h,w,h],o)};
const cobre=(t,x,y,w,h,e=1,px=.5,py=.5)=>{const a=t.w/t.h,b=w/h;let cw=1,ch=1;if(a>b)cw=b/a;else ch=a/b;cw/=e;ch/=e;return[(1-cw)*px,(1-ch)*py,cw,ch]};
const quadro=(n,x,y,w,h,o={})=>poe(tex[n],[x,y,w,h],{...o,c:cobre(tex[n],x,y,w,h,o.e||1,o.px,o.py)});
const troca=(p,n)=>{/* divide a cena em n passos; devolve [passo, transição para o próximo] */const v=p*n,i=Math.min(n-1,Math.floor(v)),r=v-i;return[i,i<n-1?lim((r-.68)/.32):0]};

const cenas=[
{id:'inicio',t:1.35,m:[0],desenha(p){
  const y=alto?H*.86:H*.845,s=alto?Math.min(W*.52,H*.24):Math.min(H*.32,W*.2),sx=alto?W*.52:W*.745,sy=alto?H*.61:H*.47;
  fundo({a:'#3d6c58',b:'#8db09d',piso:'#2f5747',y,sol:[sx,mix(sy+H*.05,sy-H*(alto?0:.05),p),s*mix(.94,1.06,p)],nuv:alto?[[W*mix(.06,.14,p),H*.52,W*.24],[W*mix(1.02,.92,p),H*.47,W*.22]]:[[W*mix(.55,.6,p),H*.2,W*.095],[W*mix(.97,.91,p),H*.24,W*.12],[W*mix(.47,.43,p),H*.68,W*.07]]});
  FA.quer(p*71);const h=alto?Math.min(H*.56,W*1.36):H*.86,w=h*FA.w/FA.h;poe(FA,[W-w+1,(alto?H*.965:H*.985)-h,w,h],{z:[W,H*.8,zoom[2]]})}},
{id:'para-quem',t:2.3,n:4,m:[0,.7,.47],desenha(p){
  const l=alto?H*.57:H;fundo({a:'#f29f8d',b:'#fbd5ca',nuv:alto?[[W*mix(.14,.3,p),H*.2,W*.3],[W*mix(.9,.7,p),H*mix(.44,.3,p),W*.34]]:[[W*mix(.1,.17,p),H*mix(.62,.2,p),W*.13],[W*mix(.45,.42,p),H*mix(.9,.7,p),W*.07],[W*mix(.92,.86,p),H*mix(.19,.1,p),W*.08]]});
  const h=(alto?l*1.62:H*1.72),x=alto?W*.5:W*.3,y=mix(topo+h*1.0+(alto?14:30),topo+h*.0+l+h*.12,sua(p));
  fig('sobe',x,Math.max(y,l+2),h,{d:[lim(p*1.5+.02),2,0,0]});if(alto)faixa(l,'#fbd9cf')}},
{id:'depoimentos',t:2.3,n:4,m:[1],desenha(p){
  const l=alto?H*.5:H;fundo({a:'#f3efe8',b:'#eadfce',sol:alto?[W*.5,l*.78,l*.42]:[W*.8,H*.56,H*.34],cs:'#f7baac'});
  const L=['senta','cadeira','tapete','senta'],[i,t]=troca(p,4),x=alto?W*.5:W*.8,al=n=>alto?(l-topo)*(n=='senta'?.97:1.24):H*(n=='senta'?.8:.86),b=n=>alto?(n=='senta'?l+2:l+(l-topo)*.3):(n=='senta'?H*.965:H+2);
  const por=(k,l1)=>{const n=L[k];k==3?fig('cadeira',x,b('cadeira'),al('cadeira'),{l:l1,vira:1}):fig(n,x,b(n),al(n),{l:l1})};
  if(t<1)por(i,t>0?[1-t,2,0,0]:CHEIO);if(t>0)por(i+1,[t,1,0,0]);if(alto)faixa(l,'#eee5d7')}},
{id:'metodo',t:2.2,n:4,m:[3],desenha(p){
  const l=alto?H*.6:H,y=alto?l*.8:H*.77;fundo({a:'#1d372e',b:'#4a7463',piso:'#172c25',y,sol:alto?[W*.24,l*.42,W*.2]:[W*.56,H*mix(.4,.3,p),H*.13],cs:'#f7baac',nuv:alto?0:[[W*mix(.94,.86,p),H*.22,W*.12]]});
  FB.quer(p*75);const h=alto?Math.min((l-topo)*1.02,W*1.12):H*.88,w=h*FB.w/FB.h;poe(FB,[W-w+1,(alto?l-6:H*.985)-h,w,h],{z:[W,H*.8,zoom[2]]});if(alto)faixa(l,'#172c25')}},
{id:'estudio',t:2.5,n:3,m:[2],desenha(p){
  const[i,t]=troca(p,3),l=alto?H*.62:H,f=(k,o)=>quadro(k?'parede':'sala',0,topo-2,W,l-topo+4,{...o,e:mix(1.12,1,lim(p*3-k)),px:k?mix(.2,.62,lim(p*3-1)):mix(.75,.45,lim(p*3))});
  fundo({a:'#f1ede6',b:'#f1ede6'});
  if(i<2)f(i,{d:i==0?[lim(p*5.4+.1),3,0,0]:CHEIO,z:zoom});if(i==0&&t>0)f(1,{l:[t,0,W*.7,l*.5]});
  if(alto&&(i<2))faixa(l,'#f1ede6');
  if(i==2||(i==1&&t>0)){const l2=i==2?CHEIO:[t,1,0,0],r=i==2?p*3-2:0,v=(i==2?r:0);
    if(i<2){const g=mask;mask=t>=1?g:[g[0]>=1?t:Math.min(g[0],t),1,0,0];fundo({a:'#f1ede6',b:'#e8dfd0'});galeria(-.12+t*.12,l);mask=g}else{fundo({a:'#f1ede6',b:'#e8dfd0'});galeria(v,l)}
    if(alto)faixa(l,'#f1ede6')}}},
{id:'servicos',t:1.9,n:3,m:[0,.2,.4],desenha(p){
  const l=alto?H*.52:H;fundo({a:'#3a6552',b:'#7ba38f',nuv:alto?0:[[W*mix(.53,.57,p),H*.19,W*.08],[W*mix(.98,.9,p),H*.86,W*.13]]});
  const L=['g6','solo','g2'],[i,t]=troca(p,3),h=alto?l-topo-34:H*.66,w=alto?W-40:Math.min(h*1.02,W*.4),x=alto?20:W*.92-w,y=alto?topo+20:topo+(H-topo-h)/2;
  const q=(k,o)=>quadro(L[k],x,y,w,h,{...o,e:1.06,py:k==1?.62:.4,px:k==2?.8:.5});q(i,{d:i==0?[lim(p*6+.15),1,0,0]:CHEIO});if(t>0)q(i+1,{l:[t,0,x+w/2,y+h/2]})}},
{id:'sobre',t:1.35,m:[1],desenha(p){
  const l=alto?H*.56:H;fundo({a:'#fbe3da',b:'#f3efe8',piso:'#e3d6c3',y:alto?l*.9:H*.86,sol:alto?[W*mix(.2,.32,p),l*.45,W*.2]:[W*mix(.62,.7,p),H*.4,H*.2],nuv:alto?[[W*mix(.9,.7,p),l*.4,W*.3]]:[[W*mix(.96,.9,p),H*.26,W*.12],[W*mix(.52,.56,p),H*.2,W*.07]],cn:'#ffffff'});
  const h=alto?(l-topo)*.95:H*.8;fig('anda',mix(W*(alto?.86:.95),W*(alto?.5:.7),p),alto?l*.965:H*.955,h);if(alto)faixa(l,'#efe6d9')}},
{id:'duvidas',t:2.9,n:6,m:[0,.5,.5],desenha(p){
  fundo({a:'#274a3c',b:'#6b9883',sol:[W*.5,alto?topo+H*mix(.075,.06,p):mix(H*.235,H*.19,p),alto?W*.085:H*.075],nuv:[[W*mix(.36,.42,p),alto?topo+H*.085:H*.235,alto?W*.16:W*.075],[W*mix(.68,.62,p),alto?topo+H*.05:H*.18,alto?W*.15:W*.07]]});
  const h=alto?H*.44:Math.min(H*1.32,W*.82),s=mix(0,H*.06,p),o=alto?W*.02:-W*.05;
  fig('planta',o,H+h*.42-s,h);fig('planta',W-o,H+h*.42-s,h,{vira:1});}},
{id:'comece',t:1.25,m:[1],desenha(p){
  fundo({a:'#e58f7d',b:'#f9c9bd',sol:alto?[W*.5,H*.4,W*.5]:[W*.44,H*.56,H*.34],cs:'#fbe3da',nuv:alto?0:[[W*mix(.12,.18,p),H*.78,W*.11],[W*mix(.34,.31,p),H*.2,W*.07]]});
  if(!alto)fig('tapete',W*.44,H+H*.1,H*.92)}},
{id:'visita',t:1.5,m:[0],desenha(p){
  const s=lim((p-.35)/.65);fundo({a:'#14261f',b:'#3f6b58',sol:alto?[W*.52,mix(H*1.42,H*1.23,sua(s)),H*.24]:[W*.7,mix(H*1.5,H*1.12,sua(s)),H*.33],nuv:alto?0:[[W*.9,H*.24,W*.1]],cn:'#8db09d'})}}];
function galeria(p,l){const g=alto?[['g1',.04,.44,.1,1.5],['g2',.52,.44,.34,1.35],['g3',.04,.44,.98,1.5],['g4',.52,.44,1.16,1.35],['g5',.04,.44,1.84,1.5]]:[['g1',.38,.18,.02,1],['g2',.58,.18,.3,1.28],['g3',.78,.18,.06,.92],['g4',.38,.18,.7,1],['g5',.58,.18,.98,1.28],['g6',.78,.18,.74,.92]];
  const A=alto?l:H;for(const[n,x,w,y,v]of g){const t=tex[n],pw=w*W,ph=pw*(alto?1.28:1.34),yy=topo+A*.12+y*A*(alto?.62:.7)-p*A*v*.62;if(yy>A||yy+ph<topo){if(!t.ok)pega(t);continue}
    quadro(n,x*W,yy,pw,ph,{e:1.04,d:[lim((A*1.02-yy)/(A*.4)),1,0,0]})}}

/* ---------- percurso e volta infinita ---------- */
const TR=.62,VOLTAS=5;cenas.forEach(c=>{c.el=d.getElementById(c.id);c.ps=$$('[data-p]',c.el)});
let U=1,L=1,volta=0,larg=0;const trilho=$('#trilho');
const mede=()=>{const y=scrollY,ant=L>1?(y%L)/L:0,v=L>1?Math.floor(y/L):0,primeira=L===1;tela();if(!primeira&&W===larg)return;larg=W;U=innerHeight;let s=0;cenas.forEach(c=>{c.i=s;s+=c.t*U;c.f=s});L=Math.round(s);trilho.style.height=L*VOLTAS+innerHeight+'px';if(!primeira)salta((v+ant)*L)};
let lenis;const salta=y=>{if(lenis){lenis.resize();lenis.scrollTo(y,{immediate:true,force:true})}else scrollTo(0,y)};
if(window.Lenis&&matchMedia('(pointer:fine)').matches)lenis=new Lenis({lerp:.12,wheelMultiplier:1.05});
const alvo=id=>{const c=cenas.find(c=>c.id===id)||cenas.find(c=>c.el.contains(d.getElementById(id)));if(!c)return;const v=Math.floor(scrollY/L);salta(v*L+c.i+(c.i?2:0))};
d.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a){e.preventDefault();alvo(a.hash.slice(1));if(a.classList.contains('pular'))$('#inicio a').focus({preventScroll:true})}});
/* teclado: o foco leva a página até a cena do elemento */
d.addEventListener('focusin',e=>{const c=cenas.find(c=>c.el.contains(e.target));if(c&&!c.el.classList.contains('on')){const k=c.ps.findIndex(p=>p.contains(e.target));alvo(c.id);if(k>0)salta(scrollY+k/c.n*(c.t-TR)*U+20)}});
let parado=0;const ocioso=()=>{const v=Math.floor(scrollY/L);if(v!==2&&(scrollY>L*.5||v>0)&&!menu.open)salta(scrollY+(2-v)*L)};

const luz=$('#linhas');let atual=-1;
function desenha(){
  const y=((scrollY%L)+L)%L;let k=cenas.findIndex(c=>y<c.f);if(k<0)k=0;const c=cenas[k],px=cenas[(k+1)%cenas.length],dentro=(y-c.i)/U,t=lim((dentro-(c.t-TR))/TR),p=lim(dentro/(c.t-TR));
  mask=CHEIO;zoom=[W*.5,H*.5,1+sua(t)*.2];c.desenha(p);
  if(t>0){const m=px.m;mask=[t,m[0],(m[1]??.5)*W,(m[2]??.5)*H];zoom=[W*.5,H*.5,mix(1.1,1,sua(t))];px.desenha(0)}
  const v=t<.3?k:t>.62?(k+1)%cenas.length:-1;
  if(v!==atual){atual=v;cenas.forEach((o,i)=>o.el.classList.toggle('on',i===v));if(v>=0){luz.dataset.c=cenas[v].id;raiz.dataset.cena=cenas[v].id}}
  for(const o of[c,px])if(o.n){const pp=o===c?p:0;let i=Math.min(o.n-1,Math.floor(pp*o.n+(o.id==='estudio'||o.id==='servicos'||o.id==='depoimentos'?.16:0)));if(i!==o.at){o.at=i;o.ps.forEach((e,j)=>e.classList.toggle('on',j===i));$$('.marca i',o.el).forEach((e,j)=>e.classList.toggle('on',j<=i))}}
}
/* pré-carga em ordem de aparição */
const fila=async()=>{await FA.carrega();for(const n of['sobe','senta','cadeira'])await pega(tex[n]);FB.carrega();for(const n of['tapete','sala','parede','g1','g2','g3','g4','g5','g6','solo','anda','planta'])await pega(tex[n])};
mede();addEventListener('resize',()=>{mede();sujo=true});
let uy=-1;const passo=t=>{lenis?.raf(t);const y=scrollY;if(y!==uy){uy=y;sujo=true;parado=t}else if(t-parado>220&&parado){parado=0;ocioso()}if(sujo&&!d.hidden){sujo=false;desenha()}requestAnimationFrame(passo)};
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();raiz.classList.remove('vivo');trilho.style.height='';lenis?.destroy()});
history.scrollRestoration='manual';
salta(2*L);if(location.hash)requestAnimationFrame(()=>alvo(location.hash.slice(1)));
requestAnimationFrame(passo);fila();
}
}
