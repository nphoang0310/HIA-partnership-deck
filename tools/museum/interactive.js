(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const btn=(e,f,role='button')=>{e.setAttribute('role',role);e.tabIndex=0;e.addEventListener('click',()=>f(e));e.addEventListener('keydown',v=>{if(v.key==='Enter'||v.key===' '){v.preventDefault();f(e)}})};
const pick=(els,n,a='aria-pressed')=>els.forEach((e,i)=>{e.classList.toggle('on',i===n);e.setAttribute(a,i===n)});
const vn=n=>n.toLocaleString('vi-VN');

/* mục lục */
$$('[data-go]').forEach(e=>btn(e,()=>deckGo(e.dataset.go)));

/* thách thức -> hướng xử lý */
const AN=["Bàn chạm, AR và thẻ kể chuyện đưa bối cảnh, công dụng của hiện vật đến ngay trước tủ kính.", "Dùng lại dữ liệu đã số hoá cho trưng bày, truyền thông và thiết kế sản phẩm.", "Phát triển sản phẩm từ hiện vật, bán tại cửa hàng bảo tàng và HIA Store.", "Bảo tàng duyệt nội dung, cấp quyền theo từng mục đích và có quyền dừng khi có sai lệch.", "Không gian immersive, trò chơi và nhiệm vụ theo lứa tuổi để khách tham gia trực tiếp.", "Bắt đầu từ một hiện vật, một căn phòng, mở rộng khi đã có số liệu về khách.", "Vé trải nghiệm riêng và phí bản quyền sản phẩm bổ sung cho tiền vé tham quan.", "HIA đảm nhận thiết kế, sản xuất, đào tạo và bảo trì, ghi rõ trong phạm vi hợp đồng."];
$$('[data-ch]').forEach(e=>{e.insertAdjacentHTML('beforeend',`<div class="an"><p class="k">Hướng xử lý của HIA</p><p class="v">${AN[e.dataset.ch]}</p></div>`);e.setAttribute('aria-expanded',false);btn(e,()=>e.setAttribute('aria-expanded',e.getAttribute('aria-expanded')!=='true'))});
$('#thach-thuc .foot img')?.insertAdjacentHTML('afterend','<p class="hint">Bấm vào từng dòng để xem hướng xử lý</p>');

/* dịch vụ */
const DV=[['Bước vào không gian hoa văn chuyển động theo mạch chuyện, có âm thanh và ánh sáng.','Bảo tàng có một phòng trống hoặc cần điểm nhấn cho trưng bày chuyên đề.'],
['Đưa điện thoại trước tủ kính, thấy cây đèn được thắp sáng như khi còn sử dụng.','Hiện vật đã mất một phần, phai màu hoặc khó hình dung cách dùng.'],
['Xoay hiện vật, đọc hồ sơ và xem trưng bày ở bất cứ đâu.','Cần tiếp cận người chưa đến được bảo tàng và lưu lại trưng bày đã kết thúc.'],
['Di tay để phóng to từng chi tiết hoa văn mà mắt thường khó nhìn qua kính.','Sưu tập lớn, nhiều hiện vật chưa có chỗ trưng bày.'],
['Chạm thẻ hoặc quét mã, nghe chuyện bằng ngôn ngữ của mình.','Có nhiều khách quốc tế, cần triển khai nhanh và không can thiệp hiện vật.'],
['Xoay ba vòng cho hoa văn khớp nhau rồi trả lời câu hỏi về hiện vật.','Có đoàn học sinh thường xuyên, cần hoạt động đi kèm giờ học.']];
const st=$('.dv-st'),items=$$('[data-dv]');
st.insertAdjacentHTML('beforeend',`
<div class="dv-p off" data-pane="1"><div class="ar"><img src="${IMGS.lamp}" alt="Đèn đồng hình người quỳ"><div class="gl"></div><div class="fr"></div></div><p class="stg-t" style="left:430px;top:110px;width:430px"><b>Đèn đồng hình người quỳ</b><br>Người quỳ nâng đĩa đèn. Thắp thử để xem ánh sáng từ đĩa đèn chiếu lên khuôn mặt.</p><button type="button" class="bt" id="ar-b" aria-pressed="false" style="position:absolute;left:430px;top:290px">Thắp đèn</button></div>
<div class="dv-p off" data-pane="2"><div class="web" data-hold="1"><img src="${IMGS.drum3d}" alt="Mô hình trống đồng"><p class="tn">Kéo ngang để đổi góc nhìn</p></div></div>
<div class="dv-p off" data-pane="3"><div class="tch" data-hold="1"><img src="${IMGS.drum}" alt="Mặt trống đồng"><div class="lens" style="background-image:url(${IMGS.drum})"></div></div><p class="stg-t" style="left:590px;top:130px;width:300px"><b>Kính soi hoa văn</b><br>Di chuột hoặc kéo tay trên mặt trống để phóng to chi tiết.</p></div>
<div class="dv-p off" data-pane="4"><div class="phn"><img src="${IMGS.lamp}" alt=""><h4></h4><p></p></div><p class="stg-t" style="left:400px;top:96px;width:470px"><b>Một lần chạm, ba ngôn ngữ</b><br>Chọn ngôn ngữ để xem nội dung đổi trên điện thoại của khách.</p><div style="position:absolute;left:400px;top:260px;display:flex;gap:12px"><button type="button" class="bt" data-lg="0">Tiếng Việt</button><button type="button" class="bt" data-lg="1">English</button><button type="button" class="bt" data-lg="2">한국어</button></div></div>
<div class="dv-p off" data-pane="5"><div class="pz"></div><p class="stg-t" style="left:510px;top:110px;width:370px" aria-live="polite" id="pz-t"></p><button type="button" class="bt" id="pz-n" style="position:absolute;left:510px;top:300px">Xáo lại</button></div>`);
const cap=$('.dv-cap');st.append(cap);cap.style.pointerEvents='none';
const dv=n=>{pick(items,n);$$('.dv-p').forEach(p=>{const on=+p.dataset.pane===n;p.classList.toggle('off',!on);p.inert=!on});$('[data-f=v]').textContent=DV[n][0];$('[data-f=p]').textContent=DV[n][1];cap.textContent=n?'Mô phỏng':'Phối cảnh minh hoạ';cap.style.cssText=n&&n!==2?'left:auto;right:24px;pointer-events:none':'pointer-events:none'};
items.forEach((e,i)=>btn(e,()=>dv(i)));dv(0);
$('#ar-b').onclick=e=>{const l=$('.ar').classList.toggle('lit');e.target.setAttribute('aria-pressed',l);e.target.textContent=l?'Tắt đèn':'Thắp đèn'};
document.addEventListener('dragstart',e=>e.preventDefault());
/* đổi toạ độ con trỏ về hệ 1920x1080 của phần tử */
const at=(el,e)=>{const r=el.getBoundingClientRect();return[(e.clientX-r.left)/r.width*el.offsetWidth,(e.clientY-r.top)/r.height*el.offsetHeight]};
const T=$('.tch'),L=$('.lens');const lens=(x,y)=>{L.style.left=x+'px';L.style.top=y+'px';L.style.backgroundPosition=`${-((x-60)*2.2-111)}px ${-(y*2.2-111)}px`};lens(382,132);
T.addEventListener('pointermove',e=>lens(...at(T,e)));T.addEventListener('pointerdown',e=>lens(...at(T,e)));
const W=$('.web'),wi=$('img',W);let wx=null,wa=0;W.addEventListener('pointerdown',e=>{wx=e.clientX;W.setPointerCapture(e.pointerId)});W.addEventListener('pointermove',e=>{if(wx===null)return;wa=Math.max(-26,Math.min(26,wa+(e.clientX-wx)/8));wx=e.clientX;wi.style.transform=`perspective(1200px) translateX(${wa*5}px) rotateY(${wa}deg)`});['pointerup','pointercancel'].forEach(v=>W.addEventListener(v,()=>wx=null));
const LG=[['Đèn người quỳ','Cây đèn đồng tạo hình người quỳ, hai tay nâng đĩa đèn.'],['Kneeling lamp','A bronze lamp shaped as a kneeling figure, holding up an oil dish.'],['무릎 꿇은 인물 등잔','무릎을 꿇은 인물이 등잔 접시를 받쳐 든 청동 등잔.']];
const lb=$$('[data-lg]'),lg=n=>{lb.forEach((b,i)=>b.setAttribute('aria-pressed',i===n));$('.phn h4').textContent=LG[n][0];$('.phn p').textContent=LG[n][1]};lb.forEach((b,i)=>b.onclick=()=>lg(i));lg(0);
/* ghép hoa văn: ba đĩa đồng tâm, mỗi lần bấm xoay 45 độ */
const pz=$('.pz'),R=[420,284,170];let ang;
R.forEach((d,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',['Vòng ngoài','Vòng giữa','Vòng trong'][i]+', bấm để xoay');b.style.cssText=`width:${d}px;height:${d}px;left:${(420-d)/2}px;top:${(420-d)/2}px;background-image:url(${IMGS.drum});background-color:#15140f`;b.onclick=()=>{ang[i]+=45;draw()};pz.append(b)});
const draw=()=>{[...pz.children].forEach((b,i)=>b.style.transform=`rotate(${ang[i]}deg)`);const ok=ang.every(a=>(a-ang[0])%360===0);$('#pz-t').innerHTML=ok?'<b>Hoa văn đã khớp!</b><br>Câu hỏi tiếp theo: vành nào có nhà sàn và người giã gạo?':'<b>Ghép hoa văn</b><br>Bấm từng vòng để xoay cho tới khi hoa văn thẳng hàng.'};
const mix=()=>{ang=[0,135,225];if(pz.dataset.m){ang=[0,45*(1+Math.floor(Math.random()*7)),45*(1+Math.floor(Math.random()*7))]}pz.dataset.m=1;draw()};$('#pz-n').onclick=mix;mix();

/* hành trình theo nhóm khách */
const base=$$('.ht-c .d').map(p=>p.textContent),HT=[base,
['Giáo viên chọn chủ đề theo khối lớp, học sinh xem trước hiện vật trên triển lãm số.','Mỗi nhóm nhận một thẻ nhiệm vụ. Lớp chia lộ trình để tránh dồn vào một phòng.','Tìm hiện vật theo gợi ý, dùng bàn chạm để so sánh và trả lời câu hỏi.','Cả lớp cùng xem một câu chuyện lịch sử, sau đó thảo luận với cán bộ giáo dục.','Bộ học liệu, đồ chơi lắp ghép phát triển từ hiện vật vừa học.','Giáo viên nhận kết quả nhiệm vụ của lớp để dùng cho bài học tiếp theo.'],
['Phụ huynh chọn lộ trình ngắn, xem trước điểm nghỉ và khu tương tác cho trẻ.','Trẻ nhận nhân vật dẫn đường, phụ huynh nhận bản đồ của cả nhà.','Trẻ chơi ghép hoa văn, phụ huynh nghe chuyện đầy đủ trên điện thoại.','Trẻ di chuyển để hoa văn trên sàn chuyển động theo bước chân.','Chọn một món quà nhỏ gắn với hiện vật trẻ thích nhất.','Trẻ tô màu, ghép lại hoa văn đã gặp trên triển lãm số tại nhà.']];
const GET=[$('[data-ht-get]').textContent,'Số lớp tham gia, nhiệm vụ hoàn thành và hiện vật học sinh quan tâm, ở dạng tổng hợp. Đây là căn cứ để làm việc với nhà trường và hoàn thiện chương trình giáo dục.','Khung giờ, khu vực gia đình dừng lâu và hoạt động được chọn nhiều, ở dạng tổng hợp. Đây là căn cứ để bố trí không gian, nhân sự và chương trình cuối tuần.'];
const ON=[[2,3],[1,2,3],[2,3,5]],who=$$('[data-ht]');
const ht=n=>{pick(who,n);$$('.ht-c').forEach((c,i)=>{$('.d',c).textContent=HT[n][i];c.classList.toggle('on',ON[n].includes(i))});$('[data-ht-get]').textContent=GET[n]};who.forEach((e,i)=>btn(e,()=>ht(i)));ht(0);

/* mặt trống: chọn vành, đèn soi, kéo xoay */
const D=$('.hv-d'),im=$('img',D),sh=$('.hv-sh'),rg=$('.hv-rg'),hv=$$('[data-hv]'),RG=[[0,94],[128,190],[190,242],[242,294]];let tor=false,rot=0,dr=null;
const ringOn=n=>{pick(hv,n);const[a,b]=RG[n],k='rgba(20,6,2,.82)';sh.style.background=`radial-gradient(circle at 50% 50%,${a?`${k} 0,${k} ${a-2}px,`:''}rgba(20,6,2,0) ${a}px,rgba(20,6,2,0) ${b}px,${k} ${b+2}px)`;rg.innerHTML=[a,b].filter(Boolean).map(r=>`<circle cx="410" cy="410" r="${r}" fill="none" stroke="#F3D27A" stroke-width="3" stroke-dasharray="4 8"/>`).join('')};
const torch=(x,y)=>{sh.style.background=`radial-gradient(circle at ${x}px ${y}px,rgba(20,6,2,0) 0,rgba(20,6,2,.12) 105px,rgba(16,5,2,.95) 190px)`};
$('[data-hv-hint]').outerHTML='<div class="hv-tl"><button type="button" class="bt" id="hv-t" aria-pressed="false">Bật đèn soi</button><button type="button" class="bt" id="hv-a">Xem toàn bộ</button><p class="hint" style="margin-left:10px">Kéo mặt trống để xoay</p></div>';
const tb=$('#hv-t');D.dataset.hold=1;
const tset=v=>{tor=v;tb.setAttribute('aria-pressed',v);tb.textContent=v?'Tắt đèn soi':'Bật đèn soi';D.classList.toggle('tor',v);if(v){pick(hv,-1);rg.innerHTML='';torch(410,150)}};
hv.forEach((e,i)=>btn(e,()=>{tset(false);ringOn(i)}));ringOn(0);
tb.onclick=()=>{tset(!tor);if(!tor)ringOn(0)};$('#hv-a').onclick=()=>{tset(false);pick(hv,-1);rg.innerHTML='';sh.style.background='none'};
const an=e=>{const[x,y]=at(D,e);return Math.atan2(y-410,x-410)*180/Math.PI};
D.addEventListener('pointerdown',e=>{if(tor){torch(...at(D,e));return}dr=an(e)-rot;D.classList.add('drag');D.setPointerCapture(e.pointerId)});
D.addEventListener('pointermove',e=>{if(tor)return torch(...at(D,e));if(dr!==null){rot=an(e)-dr;im.style.transform=`rotate(${rot}deg)`}});
['pointerup','pointercancel'].forEach(v=>D.addEventListener(v,()=>{dr=null;D.classList.remove('drag')}));

/* phòng immersive */
const pp=$$('.pi-pin'),pl=$$('.pi-i'),pi=n=>{pick(pp,n);pick(pl,n)};pp.forEach((e,i)=>{e.setAttribute('aria-label',`Điểm ${i+1}: ${$('h3',pl[i]).textContent}`);btn(e,()=>pi(i))});pl.forEach((e,i)=>btn(e,()=>pi(i)));pi(0);

/* phạm vi sử dụng */
const qs=$$('[data-qh]'),qn=['trưng bày tương tác','giáo dục','thiết kế sản phẩm','truyền thông của bên thứ ba'];
const qo=()=>{const a=qn.filter((_,i)=>qs[i].classList.contains('on'));$('[data-qh-out]').textContent=a.length?`Cho phép: ${a.join(', ')}. ${a.length<4?'Các mục đích khác phải xin phép bảo tàng.':'Mỗi lần sử dụng vẫn cần ghi nguồn bảo tàng.'}`:'Hiện vật đang đóng: mọi mục đích sử dụng đều phải xin phép bảo tàng.'};
qs.forEach(e=>{e.setAttribute('aria-checked',e.classList.contains('on'));e.setAttribute('aria-label',$('h3',e).textContent);btn(e,()=>{e.setAttribute('aria-checked',e.classList.toggle('on'));qo()},'switch')});

/* bảng tính nguồn thu */
const N=k=>$(`[data-nt=${k}]`),pr=[],mk=(k,lb,min,max,step,v)=>{const r=N(k),i=document.createElement('input');Object.assign(i,{type:'range',min,max,step,value:v});i.setAttribute('aria-label',lb);r.append(i);pr.push(()=>{const x=(i.value-min)/(max-min)*640+16;$('.f',r).style.width=x+'px';$('.b',r).style.left=x+'px'});i.oninput=calc;return i};
const calc=()=>{const o=+ip.value*+iq.value*.05/1e6;N('out').textContent=o.toLocaleString('vi-VN',{maximumFractionDigits:o<100?1:0});N('pv').textContent=vn(+ip.value)+' đ';N('qv').textContent=vn(+iq.value)+' sản phẩm';ip.setAttribute('aria-valuetext',N('pv').textContent);iq.setAttribute('aria-valuetext',N('qv').textContent);pr.forEach(f=>f())};
const ip=mk('p','Giá bán một sản phẩm',50000,1000000,10000,250000),iq=mk('q','Số lượng bán trong năm',500,20000,500,5000);calc();

/* phương án */
/* quy trình: làm nổi phần việc của một bên */
let qw='';const qb=$$('[data-qt]');qb.forEach(e=>{e.setAttribute('aria-pressed',false);btn(e,()=>{qw=qw===e.dataset.qt?'':e.dataset.qt;qb.forEach(x=>{const o=x.dataset.qt===qw;x.classList.toggle('on',o);x.setAttribute('aria-pressed',o)});$$('[data-who]').forEach(x=>x.classList.toggle('dim',!!qw&&x.dataset.who!==qw))})});
$('#quy-trinh .foot img')?.insertAdjacentHTML('afterend','<p class="hint">Bấm tên từng bên để xem phần việc tương ứng</p>');
const pq=$$('[data-pa]'),pc=$$('[data-pac]');const sel=new Set();pq.forEach((e,i)=>{e.setAttribute('aria-pressed',false);btn(e,()=>{sel.has(i)?sel.delete(i):sel.add(i);e.classList.toggle('on',sel.has(i));e.setAttribute('aria-pressed',sel.has(i));pc.forEach((c,n)=>c.classList.toggle('on',sel.has(n)))})});
})();
