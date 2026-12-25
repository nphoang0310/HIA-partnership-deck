(()=>{const st=document.getElementById('stage'),S=[...st.children],$=i=>document.getElementById(i),toc=$('toc');let i=0;
const fit=()=>{const k=Math.min(innerWidth/1920,innerHeight/1080);st.style.transform=`translate(${(innerWidth-1920*k)/2}px,${(innerHeight-1080*k)/2}px) scale(${k})`};
const show=()=>{S.forEach((s,n)=>{s.classList.toggle('cur',n===i);s.inert=n!==i;s.querySelectorAll('svg').forEach(v=>{if(v.pauseAnimations)n===i&&!matchMedia('(prefers-reduced-motion:reduce)').matches?v.unpauseAnimations():v.pauseAnimations()})});
$('b-toc').textContent=`${i+1} / ${S.length}`;$('b-prev').disabled=i===0;$('b-next').disabled=i===S.length-1;try{history.replaceState(null,'','#'+(i+1))}catch(e){}
document.dispatchEvent(new CustomEvent('slide',{detail:S[i].id}))};
const go=n=>{n=typeof n==='string'?S.findIndex(s=>s.id===n):n;if(n<0||n>=S.length||n===i)return;i=n;show()};
window.deckGo=go;
S.forEach((s,n)=>{const b=document.createElement('button');b.type='button';const h=s.querySelector('h1,h2')||s.querySelector('.kicker');b.innerHTML=`<span>${n+1}</span>${h.textContent.replace(/\s+/g,' ')}`;b.onclick=()=>{toc.close();go(n)};toc.append(b)});
$('b-prev').onclick=()=>go(i-1);$('b-next').onclick=()=>go(i+1);
$('b-toc').onclick=()=>{[...toc.children].forEach((b,n)=>b.setAttribute('aria-current',n===i));toc.showModal();toc.children[i].focus()};
toc.addEventListener('click',e=>{if(e.target===toc)toc.close()});
const ctl=e=>e.target.closest?.('button,input,a,[role=button],[role=tab],[role=switch],[data-hold]');
addEventListener('keydown',e=>{if(toc.open||e.metaKey||e.ctrlKey||e.altKey)return;const c=ctl(e),k=e.key;
if(c&&(k===' '||k==='Enter'))return;if(c&&c.tagName==='INPUT'&&/Arrow|Home|End|Page/.test(k))return;
if(['ArrowRight','ArrowDown',' ','PageDown','Enter'].includes(k)){e.preventDefault();go(i+1)}else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(k)){e.preventDefault();go(i-1)}
else if(k==='Home')go(0);else if(k==='End')go(S.length-1);else if(k==='f')document.documentElement.requestFullscreen?.()});
let t=null;addEventListener('touchstart',e=>t=ctl(e)||e.touches.length>1?null:[e.touches[0].clientX,e.touches[0].clientY],{passive:true});
addEventListener('touchend',e=>{if(!t)return;const x=e.changedTouches[0].clientX-t[0],y=e.changedTouches[0].clientY-t[1];if(Math.abs(x)>60&&Math.abs(x)>2*Math.abs(y))go(i+(x<0?1:-1));t=null});
addEventListener('resize',fit);addEventListener('hashchange',()=>{const h=parseInt(location.hash.slice(1));if(h)go(h-1)});
fit();const h=parseInt(location.hash.slice(1));if(h>0&&h<=S.length)i=h-1;show()})();
