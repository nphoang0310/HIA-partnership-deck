/* Bảng tính doanh thu và chia doanh thu của trải nghiệm tương tác. Khung 864 x 572 trở lên, dùng chung cho bản tương tác và bản nhúng. */
function tinhVe(root){
const R=root.attachShadow({mode:'open'}),$=q=>R.querySelector(q),F=[
['gia','Giá vé một lượt',50000,500000,10000,150000],['kh','Lượt khách trong năm',2000,100000,1000,20000],['tl','Tỷ lệ chia doanh thu',10,70,5,30]];
R.innerHTML=`<style>
*{box-sizing:border-box;margin:0}
.w{width:864px;height:100%;display:grid;align-content:center;padding:0 44px;color:#EAD9C6;font:400 24px/1.35 'Be Vietnam Pro',Arial,sans-serif}
.f{display:grid;grid-template-columns:1fr auto;column-gap:24px;align-items:end}
.big{font:600 78px/1.05 'Playfair Display',Georgia,serif;color:#F3D27A;white-space:nowrap;font-variant-numeric:lining-nums}.big small{font-size:36px}
.s p+p{margin-top:8px}.s{text-align:right;line-height:1.2}.s b{display:block;font:600 34px/1.15 'Playfair Display',Georgia,serif;color:#F3D27A;font-variant-numeric:lining-nums;white-space:nowrap}
.r{margin-top:10px}.f+.r{margin-top:28px}label{display:flex;justify-content:space-between;align-items:baseline;font-size:25px}
output{font-weight:700;font-size:28px;color:#F7F3EA;font-variant-numeric:tabular-nums;white-space:nowrap}
input{-webkit-appearance:none;appearance:none;display:block;width:100%;height:36px;background:none;cursor:grab;touch-action:none;outline:0}input:active{cursor:grabbing}
input::-webkit-slider-runnable-track{height:8px;border-radius:9px;background:linear-gradient(90deg,#E8BC42 var(--p),rgba(243,210,122,.28) var(--p))}
input::-webkit-slider-thumb{-webkit-appearance:none;width:32px;height:32px;margin-top:-12px;border-radius:50%;background:#F3D27A}
input::-moz-range-track{height:8px;border-radius:9px;background:linear-gradient(90deg,#E8BC42 var(--p),rgba(243,210,122,.28) var(--p))}
input::-moz-range-thumb{width:32px;height:32px;border:0;border-radius:50%;background:#F3D27A}
input:focus-visible{outline:2px solid #F3D27A;outline-offset:2px;border-radius:8px}
.n{margin-top:12px;padding-top:12px;border-top:1px solid rgba(243,210,122,.35);font-size:24px;line-height:1.34;color:#D9B79A}
</style><div class="w"><div class="f"><div><p>Bảo tàng nhận trong năm (giả định)</p><p class="big" id="bt" aria-live="polite"></p></div><div class="s"><p>Tổng doanh thu vé<b id="dt"></b></p><p>Phần của HIA<b id="ha"></b></p></div></div>
${F.map(([i,l,a,b,s,v])=>`<div class="r"><label for="${i}">${l}<output id="${i}-v" for="${i}"></output></label><input id="${i}" type="range" min="${a}" max="${b}" step="${s}" value="${v}"></div>`).join('')}
<p class="n">Phần của HIA dùng cho nội dung, thiết bị và vận hành. Giá vé tham chiếu tour đêm ở Bảo tàng Chứng tích Chiến tranh; lượt khách, tỷ lệ chia là giả định, chưa trừ thuế, không phải cam kết.</p></div>`;
const vn=n=>n.toLocaleString('vi-VN'),tien=t=>t>=1e9?[(t/1e9).toLocaleString('vi-VN',{maximumFractionDigits:2}),'tỷ đồng']:[(t/1e6).toLocaleString('vi-VN',{maximumFractionDigits:t<1e8?1:0}),'triệu đồng'];
const tinh=()=>{const [g,k,l]=F.map(f=>+$('#'+f[0]).value),t=g*k,b=tien(t*l/100);$('#bt').innerHTML=`${b[0]} <small>${b[1]}</small>`;$('#dt').textContent=tien(t).join(' ');$('#ha').textContent=tien(t*(100-l)/100).join(' ');
$('#gia-v').textContent=vn(g)+' đ';$('#kh-v').textContent=vn(k)+' lượt';$('#tl-v').textContent=`Bảo tàng ${l}%, HIA ${100-l}%`;
for(const [i] of F){const e=$('#'+i);e.style.setProperty('--p',(e.value-e.min)/(e.max-e.min)*100+'%');e.setAttribute('aria-valuetext',$(`#${i}-v`).textContent)}};
R.addEventListener('input',tinh);
/* phím mũi tên chỉ kéo thanh, không chuyển slide */
R.addEventListener('keydown',e=>{if(e.target.tagName==='INPUT'&&/Arrow|Home|End|Page/.test(e.key))e.stopPropagation()});tinh()}
