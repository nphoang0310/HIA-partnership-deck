/* Phối cảnh tương tác của sáu dịch vụ. Khung thiết kế 1040 x 784, dùng chung cho bộ slide tương tác và bản nhúng.
   moPhong(root, ảnh, {onchange}) trả về {go(n)}. */
function moPhong(root,IM,opt={}){
const W=1040,H=784,K=H/864,RW=1536*K,still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const TX=[
['Phòng chiếu immersive','Bước vào không gian hoa văn chuyển động theo mạch chuyện, có âm thanh và ánh sáng.','Bảo tàng có một phòng trống hoặc cần điểm nhấn cho trưng bày chuyên đề.'],
['AR tại hiện vật','Đưa điện thoại trước tủ kính, thấy cây đèn được thắp sáng như khi còn sử dụng.','Hiện vật đã mất một phần, phai màu hoặc khó hình dung cách dùng.'],
['Triển lãm số trên web','Xoay hiện vật, đọc hồ sơ và xem trưng bày ở bất cứ đâu.','Cần tiếp cận người chưa đến được bảo tàng và lưu lại trưng bày đã kết thúc.'],
['Bàn chạm khám phá sưu tập','Di tay để phóng to từng chi tiết hoa văn mà mắt thường khó nhìn qua kính.','Sưu tập lớn, nhiều hiện vật chưa có chỗ trưng bày.'],
['Thẻ chạm kể chuyện NFC/QR','Chạm thẻ hoặc quét mã, nghe chuyện bằng ngôn ngữ của mình.','Có nhiều khách quốc tế, cần triển khai nhanh và không can thiệp hiện vật.'],
['Trò chơi học đường','Xoay ba vòng cho hoa văn khớp nhau rồi trả lời câu hỏi về hiện vật.','Có đoàn học sinh thường xuyên, cần hoạt động đi kèm giờ học.']];
const R=root.attachShadow({mode:'open'}),$=q=>R.querySelector(q),$$=q=>[...R.querySelectorAll(q)];
R.innerHTML=`<style>
*{box-sizing:border-box;margin:0;text-wrap:pretty}
.w{position:absolute;left:0;top:0;width:${W}px;height:${H}px;overflow:hidden;background:#150703;color:#EAD9C6;font:400 25px/1.36 'Be Vietnam Pro',Arial,sans-serif;user-select:none;-webkit-user-select:none}
.p{position:absolute;inset:0;transition:opacity .4s ease-out;background:radial-gradient(circle at 30% 38%,#4A1D0E 0,#240D05 48%,#150703 78%)}.p.off{opacity:0;visibility:hidden}
canvas{position:absolute;inset:0;width:100%;height:100%;cursor:crosshair;touch-action:none}
.cap{position:absolute;left:0;right:0;bottom:0;height:270px;padding:88px 36px 0;background:linear-gradient(rgba(21,7,3,0),rgba(21,7,3,.9) 36%,#150703);display:grid;grid-template-columns:1fr 1fr;column-gap:40px;pointer-events:none}
.cap b{display:block;color:#F3D27A;font-weight:600;margin-bottom:6px}
.tag{position:absolute;left:28px;top:28px;padding:8px 18px;border-radius:999px;background:rgba(21,7,3,.78);color:#EAD9C6;font-size:24px;line-height:1.3;pointer-events:none}
.tabs{position:absolute;right:28px;top:22px;display:flex;gap:8px;padding:6px;border-radius:999px;background:rgba(21,7,3,.78)}
button{font:600 24px/1.1 'Be Vietnam Pro',Arial,sans-serif;color:#F3D27A;cursor:pointer}
button:focus-visible{outline:3px solid #fff;outline-offset:2px}
.tabs button{width:48px;height:48px;border:0;border-radius:50%;background:none}.tabs button:hover{background:rgba(243,210,122,.2)}.tabs button[aria-pressed=true]{background:#E8BC42;color:#1E0A04}
.bt{min-height:54px;padding:0 24px;border:2px solid #E8BC42;border-radius:999px;background:rgba(30,10,4,.86)}.bt:hover{background:#7F3D11}.bt[aria-pressed=true]{background:#E8BC42;color:#1E0A04}
.md{position:absolute;left:36px;top:514px;display:flex;gap:12px;align-items:center}
.tip{position:absolute;left:36px;top:466px;font-size:24px;color:#FFF4DC;text-shadow:0 1px 8px #000,0 0 3px #000;pointer-events:none}
.t{position:absolute}.t b{display:block;font:600 40px/1.15 'Playfair Display',Georgia,serif;color:#F3D27A;margin-bottom:14px}
.ar{position:absolute;left:64px;top:92px;width:396px;height:470px;overflow:hidden;border-radius:22px;cursor:pointer}.ar img{position:absolute;left:0;top:-46px;width:396px;filter:brightness(.6);transition:filter .7s}.ar.lit img{filter:brightness(1.12)}
.gl{position:absolute;inset:0;opacity:0;transition:opacity .6s;mix-blend-mode:screen;background:radial-gradient(circle at 92px 99px,rgba(255,214,120,1) 0,rgba(255,160,50,.7) 44px,rgba(255,130,30,.26) 170px,rgba(255,130,30,0) 330px)}.ar.lit .gl{opacity:1;animation:fl 1.7s ease-in-out infinite alternate}
@keyframes fl{0%,60%{opacity:1}30%,85%{opacity:.84}}
.fr{position:absolute;inset:18px;pointer-events:none;background:linear-gradient(#F3D27A,#F3D27A) 0 0/46px 4px,linear-gradient(#F3D27A,#F3D27A) 0 0/4px 46px,linear-gradient(#F3D27A,#F3D27A) 100% 0/46px 4px,linear-gradient(#F3D27A,#F3D27A) 100% 0/4px 46px,linear-gradient(#F3D27A,#F3D27A) 0 100%/46px 4px,linear-gradient(#F3D27A,#F3D27A) 0 100%/4px 46px,linear-gradient(#F3D27A,#F3D27A) 100% 100%/46px 4px,linear-gradient(#F3D27A,#F3D27A) 100% 100%/4px 46px;background-repeat:no-repeat}
.web{position:absolute;inset:0;background:#F1EFEC;cursor:grab;touch-action:none;overflow:hidden}.web:active{cursor:grabbing}.web img{position:absolute;left:-300px;top:20px;width:1340px;pointer-events:none}
.web p{position:absolute;left:36px;top:514px;padding:10px 20px;border-radius:999px;background:rgba(30,10,4,.88);color:#F3D27A;font-size:24px;line-height:1.3}
.tch{position:absolute;left:40px;top:84px;width:520px;height:500px;cursor:zoom-in;touch-action:none}.tch img{position:absolute;left:10px;top:0;width:500px;height:500px;border-radius:50%;pointer-events:none}
.lens{position:absolute;width:270px;height:270px;margin:-135px 0 0 -135px;border-radius:50%;border:5px solid #F3D27A;background-repeat:no-repeat;background-size:1200px 1200px;box-shadow:0 14px 34px rgba(0,0,0,.6);pointer-events:none}
.ph{position:absolute;left:110px;top:92px;width:300px;height:430px;border:9px solid #6B4A35;border-radius:40px;background:#F7F3EA;overflow:hidden;box-shadow:0 24px 50px rgba(0,0,0,.5)}.ph img{display:block;width:100%;height:190px;object-fit:cover;object-position:50% 12%}.ph h4{font-size:26px;line-height:1.2;color:#591B0E;padding:16px 18px 0}.ph p{font-size:23px;line-height:1.34;color:#5A3F30;padding:8px 18px}
.pz{position:absolute;left:60px;top:92px;width:480px;height:480px}.pz button{position:absolute;border:0;padding:0;border-radius:50%;background:#15140f center/480px 480px no-repeat;transition:transform .5s cubic-bezier(.2,.7,.2,1);box-shadow:0 0 0 3px #150703}.pz button:hover{filter:brightness(1.18)}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style><div class="w">
<div class="p" data-pane="0"><canvas width="1300" height="980" role="img" aria-label="Phối cảnh phòng chiếu immersive với hoa văn trống đồng trên tường cong"></canvas><p class="tip">Di chuột để rọi sáng, bấm vào tường để hoa văn lan ra</p><div class="md"><button type="button" class="bt" data-md="0">Đồng cổ</button><button type="button" class="bt" data-md="1">Sông nước</button><button type="button" class="bt" data-md="2">Lễ hội</button></div></div>
<div class="p" data-pane="1"><div class="ar"><img src="${IM.lamp}" alt="Đèn đồng hình người quỳ"><div class="gl"></div><div class="fr"></div></div><div class="t" style="left:510px;top:150px;width:470px"><b>Đèn người quỳ</b>Người quỳ nâng đĩa đèn. Thắp thử để xem ánh sáng từ đĩa đèn chiếu lên khuôn mặt.<br><button type="button" class="bt" id="ar-b" aria-pressed="false" style="margin-top:28px">Thắp đèn</button></div></div>
<div class="p" data-pane="2"><div class="web"><img src="${IM.drum3d}" alt="Mô hình trống đồng"><p>Kéo ngang để đổi góc nhìn</p></div></div>
<div class="p" data-pane="3"><div class="tch"><img src="${IM.drum}" alt="Mặt trống đồng"><div class="lens" style="background-image:url(${IM.drum})"></div></div><div class="t" style="left:640px;top:190px;width:350px"><b>Kính soi hoa văn</b>Di chuột hoặc kéo tay trên mặt trống để phóng to chi tiết.</div></div>
<div class="p" data-pane="4"><div class="ph"><img src="${IM.lamp}" alt=""><h4></h4><p></p></div><div class="t" style="left:480px;top:160px;width:510px"><b>Một lần chạm, ba ngôn ngữ</b>Chọn ngôn ngữ để xem nội dung đổi trên điện thoại của khách.<div style="display:flex;gap:12px;margin-top:28px"><button type="button" class="bt" data-lg="0">Tiếng Việt</button><button type="button" class="bt" data-lg="1">English</button><button type="button" class="bt" data-lg="2">한국어</button></div></div></div>
<div class="p" data-pane="5"><div class="pz"></div><div class="t" style="left:600px;top:170px;width:390px"><div id="pz-t" aria-live="polite"></div><button type="button" class="bt" id="pz-n" style="margin-top:28px">Xáo lại</button></div></div>
<div class="cap"><div><b>Khách tham quan</b><span data-f="v"></span></div><div><b>Phù hợp khi</b><span data-f="p"></span></div></div>
<p class="tag"></p><div class="tabs" role="group" aria-label="Chọn dịch vụ">${TX.map((t,i)=>`<button type="button" data-tab="${i}" aria-label="${i+1}. ${t[0]}" title="${t[0]}">${i+1}</button>`).join('')}</div></div>`;
let cur=0;
const go=n=>{cur=n;$$('.p').forEach((p,i)=>{p.classList.toggle('off',i!==n);p.inert=i!==n});$$('[data-tab]').forEach((b,i)=>b.setAttribute('aria-pressed',i===n));$('[data-f=v]').textContent=TX[n][1];$('[data-f=p]').textContent=TX[n][2];$('.tag').textContent=n?'Mô phỏng':'Phối cảnh minh hoạ';opt.onchange?.(n)};
$$('[data-tab]').forEach((b,i)=>b.onclick=()=>go(i));
/* đổi toạ độ con trỏ về hệ của phần tử, đúng cả khi khung bị thu phóng */
const at=(el,e)=>{const r=el.getBoundingClientRect();return[(e.clientX-r.left)/r.width*el.offsetWidth,(e.clientY-r.top)/r.height*el.offsetHeight]};

/* 1. phòng chiếu: ảnh tối làm nền, ảnh sáng chỉ hiện trong quầng đèn và các vòng sóng */
const cv=$('canvas'),c=cv.getContext('2d'),Q=cv.width/W,room=new Image(),mk=()=>Object.assign(document.createElement('canvas'),{width:Math.round(RW*Q),height:H*Q});
const dim=mk(),lit=mk(),tmp=mk(),SUN=[312*K,305*K,66*K];let ready=false,mood=0,lx=300,ly=270,tx=300,ty=270,pan=0,tpan=0,last=-9e9,waves=[],raf=0,beat=0;
const wall=g=>{g.beginPath();[[0,0],[40,8],[110,72],[240,128],[400,152],[540,148],[656,118],[658,538],[690,542],[560,592],[400,628],[200,655],[0,672]].forEach(([x,y],i)=>g[i?'lineTo':'moveTo'](x*K*Q,y*K*Q));g.closePath()};
const paint=()=>{for(const [k,bright] of [[dim,0],[lit,1]]){const g=k.getContext('2d'),w=k.width,h=k.height;g.globalCompositeOperation='source-over';g.globalAlpha=1;g.drawImage(room,0,0,w,h);
if(mood){g.save();wall(g);g.clip();g.globalCompositeOperation='color';g.globalAlpha=.78;g.fillStyle=mood===1?'#2E9BC9':'#E0482A';g.fillRect(0,0,w,h);g.restore()}
if(bright){g.globalCompositeOperation='lighter';g.globalAlpha=.6;g.drawImage(k,0,0)}else{g.globalAlpha=.32;g.fillStyle='#0E0402';g.fillRect(0,0,w,h)}g.globalAlpha=1;g.globalCompositeOperation='source-over'}};
/* mặt trời giữa trống sáng dịu theo nhịp thở */
const glow=t=>{const[x,y,r]=SUN.map(v=>v*Q),k=still?.3:.3+.22*Math.sin(t/900),gg=c.createRadialGradient(x,y,0,x,y,r*2.6);const col=['255,196,84','90,200,245','255,120,80'][mood];gg.addColorStop(0,`rgba(${col},${k})`);gg.addColorStop(.35,`rgba(${col},${k*.45})`);gg.addColorStop(1,`rgba(${col},0)`);c.globalCompositeOperation='lighter';c.fillStyle=gg;c.fillRect(x-r*2.6,y-r*2.6,r*5.2,r*5.2);c.globalCompositeOperation='source-over'};
const draw=t=>{const g=tmp.getContext('2d'),o=-pan*Q;
c.setTransform(1,0,0,1,0,0);c.translate(o,0);c.drawImage(dim,0,0);
g.globalCompositeOperation='source-over';g.clearRect(0,0,tmp.width,tmp.height);
const r=230*Q,gr=g.createRadialGradient(lx*Q,ly*Q,0,lx*Q,ly*Q,r);gr.addColorStop(0,'#000');gr.addColorStop(.45,'rgba(0,0,0,.82)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(lx*Q-r,ly*Q-r,2*r,2*r);
waves=waves.filter(w=>t-w.t<2600);for(const w of waves){const p=Math.max(0,(t-w.t)/2600),rr=(40+p*820)*Q,x=w.x*Q,y=w.y*Q,wg=g.createRadialGradient(x,y,Math.max(0,rr-190*Q),x,y,rr);wg.addColorStop(0,'rgba(0,0,0,0)');wg.addColorStop(.7,`rgba(0,0,0,${1-p})`);wg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=wg;g.beginPath();g.arc(x,y,rr,0,7);g.fill()}
g.globalCompositeOperation='source-in';g.drawImage(lit,0,0);c.drawImage(tmp,0,0);glow(t)};
const loop=t=>{raf=requestAnimationFrame(loop);if(!ready||cur||root.closest('section')?.inert)return;
if(t-last>3500){if(t-beat>6500){beat=t;waves.push({x:SUN[0],y:SUN[1],t})}tx=320+230*Math.sin(t/2600);ty=290+110*Math.sin(t/1700);tpan=0}
lx+=(tx-lx)*.09;ly+=(ty-ly)*.09;pan+=(tpan-pan)*.05;draw(t)};
const move=e=>{const[x,y]=at(cv,e);tpan=Math.max(0,Math.min(1,(x-420)/520))*(RW-W);tx=x+(still?0:pan);ty=y;last=performance.now();if(still){pan=tpan=0;tx=x;lx=tx;ly=ty;draw(0)}};
cv.addEventListener('pointermove',move);cv.addEventListener('pointerdown',e=>{move(e);if(!still)waves.push({x:at(cv,e)[0]+pan,y:at(cv,e)[1],t:performance.now()})});
const md=n=>{mood=n;$$('[data-md]').forEach((b,i)=>b.setAttribute('aria-pressed',i===n));if(ready){paint();if(still)draw(0);else waves.push({x:SUN[0],y:SUN[1],t:performance.now()})}};$$('[data-md]').forEach((b,i)=>b.onclick=()=>md(i));md(0);
room.onload=()=>{ready=true;paint();draw(0);if(!still)raf=requestAnimationFrame(loop)};room.src=IM.room;

/* 2. thắp đèn */
const ab=$('#ar-b'),light=()=>{const l=$('.ar').classList.toggle('lit');ab.setAttribute('aria-pressed',l);ab.textContent=l?'Tắt đèn':'Thắp đèn'};ab.onclick=light;$('.ar').onclick=light;
/* 3. xoay trống */
const w=$('.web'),wi=$('.web img');let wx=null,wa=0;w.addEventListener('pointerdown',e=>{wx=e.clientX;w.setPointerCapture(e.pointerId)});w.addEventListener('pointermove',e=>{if(wx===null)return;wa=Math.max(-26,Math.min(26,wa+(e.clientX-wx)/8));wx=e.clientX;wi.style.transform=`perspective(1200px) translateX(${wa*5}px) rotateY(${wa}deg)`});['pointerup','pointercancel'].forEach(v=>w.addEventListener(v,()=>wx=null));
/* 4. kính soi: phóng 2,4 lần */
const T=$('.tch'),L=$('.lens'),lens=(x,y)=>{L.style.left=x+'px';L.style.top=y+'px';L.style.backgroundPosition=`${-((x-10)*2.4-130)}px ${-(y*2.4-130)}px`};lens(385,150);['pointermove','pointerdown'].forEach(v=>T.addEventListener(v,e=>lens(...at(T,e))));
/* 5. ngôn ngữ */
const LG=[['Đèn người quỳ','Cây đèn đồng tạo hình người quỳ, hai tay nâng đĩa đèn.'],['Kneeling lamp','A bronze lamp shaped as a kneeling figure, holding up an oil dish.'],['무릎 꿇은 인물 등잔','무릎을 꿇은 인물이 등잔 접시를 받쳐 든 청동 등잔.']],lb=$$('[data-lg]'),lg=n=>{lb.forEach((b,i)=>b.setAttribute('aria-pressed',i===n));$('.ph h4').textContent=LG[n][0];$('.ph p').textContent=LG[n][1]};lb.forEach((b,i)=>b.onclick=()=>lg(i));lg(0);
/* 6. ghép hoa văn: ba đĩa đồng tâm, mỗi lần bấm xoay 45 độ */
const pz=$('.pz');let ang,first=true;[480,324,194].forEach((d,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',['Vòng ngoài','Vòng giữa','Vòng trong'][i]+', bấm để xoay');b.style.cssText=`width:${d}px;height:${d}px;left:${(480-d)/2}px;top:${(480-d)/2}px;background-image:url(${IM.drum})`;b.onclick=()=>{ang[i]+=45;turn()};pz.append(b)});
const turn=()=>{[...pz.children].forEach((b,i)=>b.style.transform=`rotate(${ang[i]}deg)`);$('#pz-t').innerHTML=ang.every(a=>(a-ang[0])%360===0)?'<b>Hoa văn đã khớp!</b>Câu hỏi tiếp theo: vành nào có nhà sàn và người giã gạo?':'<b>Ghép hoa văn</b>Bấm từng vòng để xoay cho tới khi hoa văn thẳng hàng.'};
const mix=()=>{const r=()=>45*(1+Math.floor(Math.random()*7));ang=first?[0,135,225]:[0,r(),r()];first=false;turn()};$('#pz-n').onclick=mix;mix();
R.addEventListener('dragstart',e=>e.preventDefault());go(0);return{go}}
