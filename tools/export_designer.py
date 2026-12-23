import json, re, base64, os, sys
# Xuat deck nha thiet ke ra mot file HTML doc lap (anh nhung base64, font Google Fonts).
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=R+'/deck-designer'; P=D+'/project'
M=json.load(open(D+'/assets.json'))
cache={}
def uri(i):
    if i not in cache:
        b=open(D+'/assets/'+M[i],'rb').read()
        mt='image/png' if b[:4]==b'\x89PNG' else 'image/jpeg'
        cache[i]=f'data:{mt};base64,'+base64.b64encode(b).decode()
    return cache[i]
sub=lambda t: re.sub(r'/_blob/([0-9a-f]{32})', lambda m: uri(m[1]), t)
deck=json.load(open(P+'/deck.json')); order=deck['order']
css=sub(open(P+'/deck.css').read())
links=''.join(f'<link rel="stylesheet" href="{f["href"]}">' for f in deck['faces'].values())
def slide(n):
    t=open(f'{P}/slides/{n}.html').read()
    t=re.sub(r'<aside[\s\S]*?</aside>','',t)
    return sub(t)
order=[n for n in order if os.path.exists(f'{P}/slides/{n}.html')]
body='\n'.join(slide(n) for n in order)
base='''*{margin:0}html,body{height:100%;background:#0d1f1c;overflow:hidden}body{font:32px/1.2 sans-serif}
#stage{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:0 0}
#stage>section{position:absolute;inset:0;width:1920px;height:1080px;overflow:hidden;box-sizing:border-box;isolation:isolate;visibility:hidden}
#stage>section.cur{visibility:visible}
h1{font-size:96px;font-weight:600}h2{font-size:64px;font-weight:600}h3{font-size:44px;font-weight:600}
p,li,h1,h2,h3,td,th{overflow-wrap:break-word;text-wrap:pretty}
table{width:100%;border-collapse:separate;border-spacing:0;border:solid #0003;border-width:2px 0 0 2px}th,td{padding:.35em .6em;text-align:left;border:solid #0003;border-width:0 2px 2px 0}
x-shape,x-icon,x-embed{display:block}x-icon{width:1em;height:1em}x-icon svg{display:block}
#hud{position:fixed;right:16px;bottom:12px;font:14px/1 system-ui,sans-serif;color:#fff9;background:#0006;padding:6px 10px;border-radius:6px;user-select:none}
@media print{html,body{overflow:visible;height:auto;background:none}#hud{display:none}#stage{position:static;transform:none!important}#stage>section{position:relative;visibility:visible!important;page-break-after:always}.fragment{opacity:1!important;transform:none!important}@page{size:1920px 1080px;margin:0}}'''
js='''(()=>{const st=document.getElementById('stage'),S=[...st.children],hud=document.getElementById('hud');
const steps=S.map(s=>{const f=[...s.querySelectorAll('.fragment')];let auto=1000;const g=new Map();f.forEach(e=>{const k=e.hasAttribute('data-fragment-index')?+e.dataset.fragmentIndex:auto++;if(!g.has(k))g.set(k,[]);g.get(k).push(e)});return [...g.keys()].sort((a,b)=>a-b).map(k=>g.get(k))});
let i=0,f=0;const fit=()=>{const k=Math.min(innerWidth/1920,innerHeight/1080);st.style.transform=`scale(${k}) translate(-50%,-50%)`};
const show=()=>{S.forEach((s,n)=>s.classList.toggle('cur',n===i));steps[i].forEach((g,n)=>g.forEach(e=>e.classList.toggle('visible',n<f)));hud.textContent=`${i+1} / ${S.length}`;history.replaceState(null,'','#'+(i+1))};
const go=(n,end)=>{if(n<0||n>=S.length)return;i=n;f=end?steps[i].length:0;show()};
const next=()=>f<steps[i].length?(f++,show()):go(i+1);const prev=()=>f>0?(f--,show()):go(i-1,true);
addEventListener('keydown',e=>{if(['ArrowRight','ArrowDown',' ','PageDown','Enter'].includes(e.key)){e.preventDefault();next()}else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(e.key)){e.preventDefault();prev()}else if(e.key==='Home')go(0);else if(e.key==='End')go(S.length-1,true);else if(e.key==='f')document.documentElement.requestFullscreen?.()});
addEventListener('click',e=>{const a=e.target.closest('a[href^="#"],[data-href^="#"]');if(a){const id=(a.getAttribute('href')||a.dataset.href).slice(1),n=S.findIndex(s=>s.id===id);if(n>=0){e.preventDefault();go(n);return}}(e.clientX<innerWidth/3?prev:next)()});
let tx=null;addEventListener('touchstart',e=>tx=e.touches[0].clientX);addEventListener('touchend',e=>{if(tx==null)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>40)(d<0?next:prev)();tx=null});
addEventListener('resize',fit);addEventListener('beforeprint',()=>S.forEach(s=>s.querySelectorAll('.fragment').forEach(e=>e.classList.add('visible'))));
fit();const h=parseInt(location.hash.slice(1));go(h>0&&h<=S.length?h-1:0)})();'''
out=f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{deck['title']}</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>{links}<style>{base}</style><style>{css}</style></head><body><div id="stage">{body}</div><div id="hud"></div><script>{js}</script></body></html>'''
os.makedirs(R+'/export',exist_ok=True)
dst=sys.argv[1] if len(sys.argv)>1 else R+'/export/HIA-designer-deck.html'
open(dst,'w').write(out); print(dst, len(out)//1024,'KB', len(order),'slides')
