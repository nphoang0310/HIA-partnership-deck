import json, re, base64, os, sys
S='/tmp/claude-0/s/934989420463/scratchpad'; P=S+'/deck/project'; A=S+'/claude-0/a/00000000-0000-0000-0000-000000000000/scratchpad/artifact-files/b3519e4c-cbb6-4732-8ac0-baef0dc37a1c'
H='/home/user/nphoang0310/hst-merch-demo/assets/img/'
M={'a1cf973ead8c82c1d6bb11985db6c978':S+'/up/logo-full-green.png','2848648921a3797faad0784aff6288bc':S+'/up/logo-full-ivory.png','81d57a82fe334eedabc93f4ef7a4111e':S+'/up/logo-mark-green.png','a633937ec84dbb2d5b83619ea3a9ff93':S+'/up/logo-mark-ivory.png','a366a12493e152b243457f9f6a36f140':S+'/up/logo-mark-gold.png','a6010def17b70404925b7411841abb80':S+'/up/box_closed.jpg','f2662a63846684f169e24dc5b1a483fd':S+'/up/box_open.jpg','78c6f2a5e6a5a22702a799bfe62cf2e9':S+'/up/hub-home.jpg','bd5756374a11dd7c7a62403ebf4fca41':S+'/up/store-home.jpg','88577b7ffcc91d6ffa146c16eb0d936d':H+'sp-vong-tay.jpg','12d01c9c29001f898632f53a7cdb6cd8':H+'sp-khan-lua.jpg','8bc6beba996a9deb91a6cec3ba4e7179':H+'sp-so-tay.jpg','962db4344a798709188df57179e22523':H+'sp-khuyen-tai.jpg','b45c7fbcfc38b03dabb4e633c6fc3f76':H+'sp-tui-vai.jpg','436c320668805820ccf35bad99de2b0f':H+'sp-moc-khoa.jpg','1f7404b2c4400ad272760c1a9df6c4bf':H+'sp-quat-lua.jpg','a750dbd34e63e14749c539408915de44':H+'sp-but-ky.jpg','dad911b63ab537a02de5b894a7f12280':H+'hero-trong-dong.jpg','feedcf158ada60e338e089e932b8ed66':S+'/gen/popup.jpg','e6fd7ea4b6f375cc00d20c32305e5d90':S+'/mkt/big/sb2.jpg','d05393ab24521fc0bbac6b07c39087ca':S+'/mkt/big/rs_full.jpg','6257a7195a15dde2ee487b2e4fd6283b':S+'/mkt/img/m1.jpg','77957b25694b6dc92d9e1190c6b5cadf':S+'/mkt/img/m2.jpg','47984b7cfea803d247b8a1bda5572393':S+'/mkt/img/m3.jpg','039657ba42c0937b70f15a48a99c10ea':S+'/mkt/img/m4.jpg','b4cf6bebd7d5f70e35c10c26fe23e32e':S+'/mkt/img/m5.jpg','6c7333b2922aed2829523ff8ec6df1b6':S+'/mkt/img/m6.jpg','c934f29eb9855f6a848de9aab332e610':S+'/mkt/img/m7.jpg','606e6b9043a7501d80f45a9daf97ec37':S+'/mkt/img/m8.jpg','5008be1321434076ee976f4bb1eb48c0':S+'/mkt/new/sb_reserve.jpg','75aa20ae822da30175e40a319a80101a':S+'/mkt/new/gamay_ngua.jpg','f1444a3d417302adadba876af7e1bfed':S+'/mkt/new/de_btma.jpg','6859323ee732b6374971c481e2ef30d9':S+'/mkt/new/de_229.jpg','464d42c7af2e8d63a47285b8af2518ae':S+'/brand/logo-red.png','f301027e1e690813fb0dc4f74f543605':S+'/brand/logo-ivory.png','286bf4571fdf210083bf80d8c6c02fa6':S+'/brand/logo-mark-gold.png','8b1506b7017c0204441e04f8a22c018f':S+'/brand/box_closed_new.jpg','c677a111f38ed96260d2d1181766209d':S+'/brand/box_open_new.jpg','6c920bbc92c2e1d66abe2303c1a15a17':S+'/brand/box_closed_v3.jpg','c539ff561b0713fe9a0e1089f601b7d0':S+'/brand/box_open_v3.jpg',}
def path(i):
    if i in M: return M[i]
    for e in ('jpg','png','webp'):
        p=f'{A}/{i}.{e}'
        if os.path.exists(p): return p
    sys.exit('missing '+i)
cache={}
def uri(i):
    if i not in cache:
        p=path(i); b=open(p,'rb').read()
        mt='image/png' if b[:4]==b'\x89PNG' else 'image/webp' if b[8:12]==b'WEBP' else 'image/jpeg'
        cache[i]=f'data:{mt};base64,'+base64.b64encode(b).decode()
    return cache[i]
sub=lambda t: re.sub(r'/_blob/([0-9a-f]{32})', lambda m: uri(m[1]), t)
# fonts
fc=open(S+'/prev/local.css').read()
fc=re.sub(r'url\(/fonts/(f\d+\.woff2)\)', lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open(S+'/prev/fonts/'+m[1],'rb').read()).decode()+')', fc)
I={ # simple line icons, 24 viewBox
'Book':'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5v14z"/><path d="M6.5 17A2.5 2.5 0 0 0 4 19.5 2.5 2.5 0 0 0 6.5 22H20v-5"/>','Search':'<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>','Lock':'<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>','Database':'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
'Globe':'<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
'Verified':'<path d="M12 2l2.4 1.8 3-.2.9 2.9 2.5 1.7-1 2.8 1 2.8-2.5 1.7-.9 2.9-3-.2L12 22l-2.4-1.8-3 .2-.9-2.9-2.5-1.7 1-2.8-1-2.8 2.5-1.7.9-2.9 3 .2z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
'CheckCircle':'<circle cx="12" cy="12" r="10"/><path d="M8 12.5l3 3 5-6"/>',
'Warning':'<path d="M12 3L2 20h20z"/><path d="M12 10v4M12 17v.5"/>',
'Lightbulb':'<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.3 1 2.1V17h6v-.2c0-.8.4-1.6 1-2.1A7 7 0 0 0 12 2z"/>',
'Users':'<circle cx="9" cy="7" r="4"/><path d="M2 21v-2a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v2M16 3.1a4 4 0 0 1 0 7.8M22 21v-2a4 4 0 0 0-3-3.9"/>',
'Key':'<circle cx="7.5" cy="15.5" r="4.5"/><path d="M10.7 12.3L21 2M16 7l3 3M18.5 4.5l2 2"/>',
'Chart':'<path d="M3 3v18h18"/><path d="M7 15v3M12 10v8M17 6v12"/>',
'Tool':'<path d="M14.7 6.3a4 4 0 0 0 5.3 5.3L21 13l-8 8-3-3 8-8-1.3-1a4 4 0 0 1-5.3-5.3l2.6 2.6 2-2z"/>'}
def icon(m):
    n=re.search(r'name="(\w+)"',m[1])[1]
    return f'{m[0]}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" width="100%" height="100%">{I[n]}</svg>'
deck=json.load(open(P+'/deck.json')); order=deck['order']
css=sub(open(P+'/deck.css').read())
def slide(n):
    t=open(f'{P}/slides/{n}.html').read()
    t=re.sub(r'<aside[\s\S]*?</aside>','',t)
    t=re.sub(r'<x-icon([^>]*)>',icon,t)
    return sub(t)
body='\n'.join(slide(n) for n in order)
which=sys.argv[1] if len(sys.argv)>1 else None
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
addEventListener('click',e=>{(e.clientX<innerWidth/3?prev:next)()});
let tx=null;addEventListener('touchstart',e=>tx=e.touches[0].clientX);addEventListener('touchend',e=>{if(tx==null)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>40)(d<0?next:prev)();tx=null});
addEventListener('resize',fit);addEventListener('beforeprint',()=>S.forEach(s=>s.querySelectorAll('.fragment').forEach(e=>e.classList.add('visible'))));
fit();const h=parseInt(location.hash.slice(1));go(h>0&&h<=S.length?h-1:0)})();'''
out=f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{deck['title']}</title>
<style>{fc}</style><style>{base}</style><style>{css}</style></head><body><div id="stage">{body}</div><div id="hud"></div><script>{js}</script></body></html>'''
os.makedirs('/home/user/HIA-partnership-deck/export',exist_ok=True)
dst='/home/user/HIA-partnership-deck/export/HIA-partnership-deck.html'
open(dst,'w').write(out); print(dst, len(out)//1024,'KB', len(order),'slides')
