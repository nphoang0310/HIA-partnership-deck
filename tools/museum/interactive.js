(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const btn=(e,f,role='button')=>{e.setAttribute('role',role);e.tabIndex=0;e.addEventListener('click',()=>f(e));e.addEventListener('keydown',v=>{if(v.key==='Enter'||v.key===' '){v.preventDefault();f(e)}})};
const pick=(els,n,a='aria-pressed')=>els.forEach((e,i)=>{e.classList.toggle('on',i===n);e.setAttribute(a,i===n)});
const vn=n=>n.toLocaleString('vi-VN');

/* mục lục */
$$('[data-go]').forEach(e=>btn(e,()=>deckGo(e.dataset.go)));

/* thách thức -> hướng xử lý */
const AN=["Bàn chạm, AR đưa bối cảnh, công dụng của hiện vật đến ngay trước tủ kính. Cùng câu chuyện đó được phát triển thành sản phẩm bán tại cửa hàng bảo tàng và HIA Store.", "Dùng lại dữ liệu đã số hoá cho trưng bày, truyền thông và thiết kế sản phẩm.", "Bảo tàng thẩm định nội dung trước khi công bố và đồng ý bằng văn bản trước khi dữ liệu đến bên thứ ba.", "Không gian immersive, trò chơi và nhiệm vụ theo lứa tuổi để khách tham gia trực tiếp.", "Bắt đầu từ một hiện vật, một căn phòng, mở rộng khi đã có số liệu về khách. Vé trải nghiệm riêng và phí bản quyền sản phẩm bổ sung cho tiền vé tham quan.", "HIA đảm nhận thiết kế, sản xuất, đào tạo và bảo trì, ghi rõ trong phạm vi hợp đồng."];
$$('[data-ch]').forEach(e=>{e.insertAdjacentHTML('beforeend',`<div class="an"><p class="k">Hướng xử lý của HIA</p><p class="v">${AN[e.dataset.ch]}</p></div>`);e.setAttribute('aria-expanded',false);btn(e,()=>e.setAttribute('aria-expanded',e.getAttribute('aria-expanded')!=='true'))});
$('#thach-thuc .foot img')?.insertAdjacentHTML('afterend','<p class="hint">Bấm vào từng dòng để xem hướng xử lý</p>');

/* dịch vụ: khung phối cảnh ở phong-canh.js, danh sách bên trái và số trong khung cùng điều khiển */
const items=$$('[data-dv]'),dr0=$('.dv-r');dr0.innerHTML='';dr0.dataset.hold=1;
const PC=moPhong(dr0,IMGS,{onchange:n=>pick(items,n)});items.forEach((e,i)=>{if(i!==2)btn(e,()=>PC.go(i))});
document.addEventListener('dragstart',e=>e.preventDefault());
/* đổi toạ độ con trỏ về hệ 1920x1080 của phần tử */
const at=(el,e)=>{const r=el.getBoundingClientRect();return[(e.clientX-r.left)/r.width*el.offsetWidth,(e.clientY-r.top)/r.height*el.offsetHeight]};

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

/* bốn lớp dữ liệu */
const qs=$$('[data-qh]'),QT=['Quyền sở hữu và quản lý hiện vật không thay đổi trong suốt quá trình hợp tác.','HIA bàn giao đầy đủ cho bảo tàng, giữ bản sao để phát triển sản phẩm trong danh mục đã thống nhất.','Bảo tàng nhận bản sao để lưu trữ, nghiên cứu. Khai thác ngoài phạm vi thoả thuận cần hai bên đồng ý bằng văn bản.','Quyền này không bao gồm tài liệu gốc, dữ liệu số hoá và dữ liệu chuẩn hoá đã dùng để sáng tạo.'];
const qi=n=>{pick(qs,n);$('[data-qh-out]').textContent=QT[n]};
qs.forEach((e,i)=>{e.setAttribute('aria-label',$('h3',e).textContent+': '+$('.o',e).textContent);btn(e,()=>qi(i))});qi(0);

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
