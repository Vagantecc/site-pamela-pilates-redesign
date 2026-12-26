{
const d=document,$=(s,r=d)=>r.querySelector(s),$$=(s,r=d)=>[...r.querySelectorAll(s)];
const parado=matchMedia('(prefers-reduced-motion:reduce)').matches;
const lim=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
if(parado)d.documentElement.classList.remove('js');

/* rolagem suave no computador */
let lenis;
if(!parado&&window.Lenis&&matchMedia('(pointer:fine)').matches){lenis=new Lenis({lerp:.13,anchors:true});const r=t=>{lenis.raf(t);requestAnimationFrame(r)};requestAnimationFrame(r)}

/* textos: cada linha sobe de dentro da própria máscara */
function dividir(e){
  const anda=n=>{for(const c of[...n.childNodes])if(c.nodeType===3){const f=d.createDocumentFragment();
    c.data.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){f.append(' ');return}const m=d.createElement('span'),s=d.createElement('span');m.className='m';s.textContent=w;m.append(s);f.append(m)});c.replaceWith(f)}else if(c.nodeType===1&&c.tagName!=='BR')anda(c)};
  anda(e);linhas(e)}
function linhas(e){let y=null,l=-1;$$('.m',e).forEach(m=>{if(y===null||Math.abs(m.offsetTop-y)>4){y=m.offsetTop;l++}m.style.setProperty('--l',l)})}
if(!parado){
  $$('[data-t]').forEach(dividir);
  const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){io.unobserve(x.target);x.target.classList.add('viu')}}),{rootMargin:'0px 0px -9% 0px'});
  /* a máscara zera a área visível: observa o pai das imagens recortadas */
  $$('[data-t],[data-f],.rot').forEach(e=>{if(!e.closest('.passos,.pal'))io.observe(e)});
  const ip=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){ip.unobserve(x.target);$$(':scope>[data-i]',x.target).forEach(i=>i.classList.add('viu'))}}),{rootMargin:'0px 0px -12% 0px'});
  new Set($$('[data-i]').map(e=>e.parentNode)).forEach(p=>ip.observe(p));
  d.fonts?.ready.then(()=>$$('[data-t]').forEach(linhas));addEventListener('resize',()=>$$('[data-t]').forEach(linhas));
}

/* vídeo em quadros, controlado pela rolagem */
class Sequencia{
  constructor(cena){
    this.cena=cena;this.cv=$('canvas',cena);this.cx=this.cv.getContext('2d');this.foco=+this.cv.dataset.foco;this.curso=+this.cv.dataset.curso;
    this.pasta=this.cv.dataset.quadros;this.n=+this.cv.dataset.total;this.img=[];this.pos=0;this.ult=-1;
    this.reg=this.cv.dataset.reg;if(this.reg){this.fundo=$('.capa',cena);this.fundo.addEventListener('load',()=>{this.ult=-1;acorda()})}
    this.passos=$$('.passos li',cena);this.barras=$$('.barra i',cena);this.k=-1;
    this.salto=navigator.connection?.saveData?6:innerWidth<820?2:1;
    new ResizeObserver(()=>{const r=Math.min(devicePixelRatio||1,2);this.cv.width=this.cv.clientWidth*r;this.cv.height=this.cv.clientHeight*r;this.ult=-1;acorda()}).observe(this.cv);
    new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();this.carregar()}},{rootMargin:'200% 0px'}).observe(cena);
  }
  carregar(){
    const fila=[],visto=new Set,por=i=>{if(i<this.n&&!visto.has(i)){visto.add(i);fila.push(i)}};
    for(const s of[24,8,4,2,1])if(s>=this.salto)for(let i=0;i<this.n;i+=s)por(i);por(this.n-1);
    const prox=()=>{const i=fila.shift();if(i===undefined)return;const m=new Image;m.onload=()=>{this.img[i]=m;this.ult=-1;acorda();prox()};m.onerror=prox;m.src=`${this.pasta}/${String(i+1).padStart(3,0)}.webp`};
    for(let k=0;k<8;k++)prox()}
  atualizar(){
    const b=this.cena.getBoundingClientRect(),H=innerHeight;if(b.bottom<-100||b.top>H*1.2)return false;
    const p=lim(-b.top/(H*this.curso)),alvo=p*(this.n-1);
    this.pos+=(alvo-this.pos)*.34;if(Math.abs(alvo-this.pos)<.1)this.pos=alvo;
    if(this.passos.length){const t=this.passos.length,k=Math.min(t-1,Math.floor(p*t));
      if(k!==this.k){this.k=k;this.passos.forEach((l,i)=>{l.classList.toggle('on',i===k);$$('[data-t]',l).forEach(e=>{e.classList.remove('viu');if(i===k)requestAnimationFrame(()=>requestAnimationFrame(()=>e.classList.add('viu')))})})}
      this.barras.forEach((x,i)=>x.style.setProperty('--p',lim(p*t-i)))}
    let f=-1;const q=Math.round(this.pos);for(let k=0;k<this.n&&f<0;k++)f=this.img[q-k]?q-k:this.img[q+k]?q+k:-1;
    if(f>=0&&f!==this.ult){this.ult=f;const m=this.img[f],W=this.cv.width,A=this.cv.height;
      if(this.reg){const g=this.fundo;if(!g.complete||!g.naturalWidth){this.ult=-1;return false}
        /* fundo fixo + recorte em movimento, no mesmo enquadramento */
        const s=Math.max(W/g.naturalWidth,A/g.naturalHeight),x=W-g.naturalWidth*s,y=(A-g.naturalHeight*s)*this.foco,[rx,ry]=(/alto/.test(g.currentSrc)?this.cv.dataset.regAlto:this.reg).split(',').map(Number);
        this.cx.drawImage(g,x,y,g.naturalWidth*s,g.naturalHeight*s);this.cx.drawImage(m,x+rx*s,y+ry*s,m.width*s,m.height*s);return this.pos!==alvo}
      const s=Math.max(W/m.width,A/m.height),w=m.width*s,h=m.height*s;this.cx.drawImage(m,(W-w)/2,(A-h)*this.foco,w,h)}
    return this.pos!==alvo}
}
let cenas=[],roda=false;
function quadro(){let s=false;for(const c of cenas)s=c.atualizar()||s;roda=s;if(s)requestAnimationFrame(quadro)}
function acorda(){if(!roda){roda=true;requestAnimationFrame(quadro)}}
if(!parado)cenas=$$('.cena').map(c=>new Sequencia(c));

/* manifesto: as palavras acendem com a rolagem */
const mani=$('.mani p');if(mani&&!parado){for(const c of[...mani.childNodes])if(c.nodeType===3){const f=d.createDocumentFragment();c.data.split(/(\s+)/).forEach(w=>{if(!w.trim()){f.append(w);return}const i=d.createElement('i');i.textContent=w;f.append(i)});c.replaceWith(f)}else{const i=d.createElement('i');c.replaceWith(i);i.append(c)}}
const pal=mani?$$('i',mani):[];

const zap=$('.zap-so'),cresce=$('.cresce'),fecho=$('.fecho'),cartao=$('.cartao'),abertura=$('.abertura'),fim=$('.fim'),metodo=$('.metodo');
function rolar(){
  const y=scrollY,H=innerHeight,ease=t=>1-(1-t)**3;
  
  const ff=fecho?.getBoundingClientRect(),emFecho=ff&&ff.top<H*.5&&ff.bottom>H*.4;
  const mt=metodo?.getBoundingClientRect(),emMetodo=mt&&mt.top<H*.3&&mt.bottom>H*.7,dp=$('.depo')?.getBoundingClientRect(),emDepo=dp&&dp.top<H*.4&&dp.bottom>H*.5;
  zap.classList.toggle('on',y>H*(abertura?1.4:.7)&&!emFecho&&!emMetodo&&!emDepo&&fim.getBoundingClientRect().top>H*.8);
  if(!parado){
    if(mani){const b=mani.getBoundingClientRect(),p=lim((H*.82-b.top)/(b.height+H*.22));pal.forEach((i,k)=>i.classList.toggle('on',k<p*pal.length))}
    if(cresce){const b=cresce.getBoundingClientRect(),p=ease(lim((H*.55-b.top)/(H*1.2)));cresce.style.setProperty('--x',30*(1-p)+'%');cresce.style.setProperty('--y',20*(1-p)+'%')}
    if(fecho){const p=lim(-ff.top/(H*.95)),L=innerWidth>1100,a=ease(lim(p*1.25)),g=$$('h2 span',fecho),v=innerWidth;
      if(L){const m=v*.026,cabe=v/2-260-m-30;g.forEach((x,i)=>{const w=x.offsetWidth,k=1-a*(1-Math.min(1,cabe/w)),dx=i?v-m-x.offsetLeft-w:m-x.offsetLeft;x.style.transformOrigin=i?'100% 50%':'0 50%';x.style.transform=`translateX(${a*dx}px) scale(${k})`})}else g.forEach(x=>{x.style.transform='';x.style.opacity=H<860?1-a:1})
      cartao.style.setProperty('--sobe',(1-ease(lim((p-.12)/.75)))*105+'vh');$('.fundo',fecho).style.transform=`scale(${1.18-.18*p})`}
  }
  acorda();
}
addEventListener('scroll',rolar,{passive:true});addEventListener('resize',rolar);rolar();

/* menu e foto ampliada */
const abrir=x=>{x.showModal();lenis?.stop()};$$('dialog').forEach(x=>{x.addEventListener('close',()=>lenis?.start());x.addEventListener('click',e=>{if(e.target===x||e.target.closest('.fe,nav a'))x.close()})});
$('.ab').onclick=()=>abrir($('#menu'));
const foto=$('#foto');$$('.trilho button').forEach(b=>b.onclick=()=>{const i=$('img',b),g=$('img',foto);g.src=i.src;g.alt=i.alt;abrir(foto)});
const tr=$('.trilho');if(tr)$$('.gal .nav button').forEach((b,i)=>b.onclick=()=>tr.scrollBy({left:(i?1:-1)*tr.clientWidth*.6,behavior:parado?'auto':'smooth'}));

/* depoimentos */
const deps=$$('.pal>div');if(deps.length>1&&!parado){let k=0;const out=$('.depo output');
  const vai=n=>{k=(n+deps.length)%deps.length;deps.forEach((x,i)=>{x.classList.toggle('on',i===k);const q=$('[data-t]',x);q.classList.remove('viu');if(i===k)setTimeout(()=>q.classList.add('viu'),120)});out.textContent=`${k+1} / ${deps.length}`};
  $$('.depo .nav button').forEach((b,i)=>b.onclick=()=>vai(k+(i?1:-1)));let x0;const pl=$('.pal');pl.addEventListener('touchstart',e=>x0=e.touches[0].clientX,{passive:true});pl.addEventListener('touchend',e=>{const v=e.changedTouches[0].clientX-x0;if(Math.abs(v)>50)vai(k+(v<0?1:-1))});
  new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();vai(0)}},{threshold:.15}).observe(pl)}

/* serviços */
const abas=$$('.abas>div'),fts=$$('.fotos img');abas.forEach((a,i)=>$('button',a).onclick=()=>{if(a.classList.contains('on'))return;fts.forEach(f=>f.classList.remove('antes'));const v=abas.findIndex(x=>x.classList.contains('on'));fts[v].classList.add('antes');abas.forEach((x,j)=>{x.classList.toggle('on',j===i);$('button',x).setAttribute('aria-expanded',j===i);fts[j].classList.toggle('on',j===i)})});

/* três perguntas que montam a mensagem do WhatsApp */
const f=$('#triagem-form');
if(f){const qs=$$('.q',f),et=$('#et-n'),vt=$('#et-v');let q=0;
  const monta=()=>{const v=n=>f.elements[n].value;let t='Olá, Pâmela! Vim pelo site.';
    if(v('motivo'))t+=` Procuro o Pilates por causa de: ${v('motivo')}.`;if(v('turno'))t+=` Prefiro horário ${v('turno')}.`;
    if(v('cidade'))t+=v('cidade')==='outra cidade'?' Sou de outra cidade.':` Sou de ${v('cidade')}.`;
    t+=' Quero agendar uma avaliação.';$('#triagem-msg').textContent=t;$('#triagem-ir').href='https://wa.me/5551992831379?text='+encodeURIComponent(t)};
  const vai=n=>{q=n;qs.forEach((x,i)=>x.classList.toggle('on',i===q));et.textContent=q<3?`Pergunta ${q+1} de 3`:'Sua mensagem está pronta';vt.hidden=!q;$('#et-p').hidden=q>2};
  /* avança no clique ou toque; pelas setas do teclado a escolha não pula de etapa */
  let toque=false;f.addEventListener('pointerdown',()=>toque=true);f.addEventListener('keydown',e=>{toque=false;if(e.key==='Enter'&&e.target.type==='radio'){e.preventDefault();monta();vai(Math.min(3,q+1));$('input,a',qs[q])?.focus()}});
  f.addEventListener('change',()=>{monta();if(toque&&!parado)setTimeout(()=>vai(Math.min(3,q+1)),260)});vt.onclick=()=>vai(q-1);$('#et-p').onclick=()=>vai(Math.min(3,q+1));f.addEventListener('submit',e=>e.preventDefault());monta();if(!parado)vai(0)}

const dia=new Intl.DateTimeFormat('en-US',{weekday:'short',timeZone:'America/Sao_Paulo'}).format(new Date);
$$('tr[data-d]').forEach(t=>t.classList.toggle('hoje',t.dataset.d.includes(dia)));
window.dataLayer=window.dataLayer||[];
d.addEventListener('click',e=>{const a=e.target.closest('a[data-cta]');if(a)window.dataLayer.push({event:/wa\.me/.test(a.href)?'clique_whatsapp':'clique_mapa',origem:a.dataset.cta,pagina:location.pathname})});
}
