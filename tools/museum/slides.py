TITLE = 'HIA – Mời bảo tàng cùng kiến tạo trải nghiệm di sản'
P1, P2, P3 = 'Giới thiệu về HIA', 'Cơ hội, thách thức của bảo tàng', 'Giải pháp của HIA'
MK = '<div class="mk tl"></div><div class="mk tr"></div><div class="mk bl"></div><div class="mk br"></div>'
SLIDES = []

def S(id, cls, part, kicker, title, body, note, foot='', grid=False, w=False):
    dark = cls in ('dark', 'night')
    sn = '' if not part else f'<div class="sn" aria-label="Phần {part}: {(P1, P2, P3)[part-1]}">' + ''.join(f'<p class="{"on" if n == part else ""}">{n}</p>' for n in (1, 2, 3)) + '</div>\n'
    logo = 'logo-ivory' if dark else 'logo-red'
    f = f'<div class="foot"><img src="{{{{{logo}}}}}" alt="Logo HIA">' + (f'<p>{foot}</p>' if foot else '') + '<p class="pg"></p></div>'
    SLIDES.append((id, f'''<section id="{id}"{f' class="{cls}"' if cls else ''} lang="vi" data-transition="fade">
{'<div class="grid12"></div>' if grid else ''}
<div class="eyebrow rise"><div class="rule"></div><p class="kicker">{kicker}</p></div>
<h2 class="title{' w' if w else ''} rise" style="--i:1">{title}</h2>
{body}
{sn}{MK}
{f}
<aside>{note}</aside>
</section>
'''))

# ---------- 1. Bìa ----------
SLIDES.append(('cover', f'''<section id="cover" class="night cover" lang="vi" data-transition="fade">
<div class="cv-spin"><img class="cv-drum" src="{{{{drum}}}}" alt="Hoa văn mặt trống đồng Ngọc Lũ, tông đồng trên nền tối"></div>
<svg class="cv-lines" style="left:940px;top:40px" width="1000" height="1000" viewBox="0 0 1000 1000" data-alt="decorative"><g fill="none" stroke="#E8BC42"><circle cx="500" cy="500" r="470" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="6 10"/><circle cx="500" cy="500" r="430" stroke-opacity="0.8" stroke-width="2"/></g><circle cx="20" cy="500" r="6" fill="#F3D27A"><animateMotion dur="40s" begin="0s" repeatCount="indefinite" path="M0 0 A480 480 0 1 1 960 0 A480 480 0 1 1 0 0"/></circle></svg>
<div class="cv-col">
<img class="cv-logo rise" style="--i:1" src="{{{{logo-ivory}}}}" alt="Logo HIA Heritage Innovation Alliance">
<p class="cv-kicker rise" style="--i:2;margin-top:64px">Lời mời hợp tác dành cho bảo tàng</p>
<h1 class="rise" style="--i:3">Kết nối di sản,<br><i>kiến tạo giá trị</i></h1>
<p class="cv-sub rise" style="--i:4">Dịch vụ truyền thông tương tác và trải nghiệm immersive, xây dựng từ chính hiện vật của bảo tàng.</p>
</div>
{MK}
<aside>Mở đầu bằng lời mời. Tài liệu này dành cho bảo tàng, ban quản lý di tích và các đơn vị đang quản lý tài sản trí tuệ di sản. HIA đề nghị hợp tác ở hai việc gắn với nhau: đưa truyền thông tương tác và trải nghiệm immersive vào không gian trưng bày, và khai thác hợp pháp giá trị của hiện vật sau trưng bày. Bìa là hoa văn mặt trống đồng Ngọc Lũ, hiện vật xuất hiện lại ở phần trình diễn tương tác.</aside>
</section>
'''))

# ---------- 2. Mục lục ----------
SLIDES.append(('muc-luc', f'''<section id="muc-luc" class="alt" lang="vi" data-transition="fade">
<div class="grid12"></div>
<h2 class="title rise" style="--i:1;margin-top:60px">Mục lục</h2>
<div class="ml" style="top:360px">
<div class="ml-row rise" style="--i:2" data-go="gioi-thieu"><p class="n">01</p><p class="t">{P1}</p><p class="r">Trang 3–5</p></div>
<div class="ml-row rise" style="--i:3" data-go="doi-tuong"><p class="n">02</p><p class="t">{P2}</p><p class="r">Trang 6–10</p></div>
<div class="ml-on rise" style="--i:4"><div class="ml-row on" data-go="giai-phap"><p class="n">03</p><p class="t">{P3}</p><p class="r">Trang 11–23</p></div>
<div class="ml-sub" data-go="quy-trinh"><p class="t">Số hoá &amp; khai thác hiện vật</p><p class="r">Trang 12–15</p></div>
<div class="ml-sub" data-go="kha-thi"><p class="t">Trải nghiệm immersive</p><p class="r">Trang 16–21</p></div></div>
</div>
{MK}
<div class="foot"><img src="{{{{logo-red}}}}" alt="Logo HIA"><p class="pg"></p></div>
<aside>Tài liệu có ba phần. Một, giới thiệu HIA. Hai, cơ hội và thách thức của bảo tàng khi đổi mới trải nghiệm. Ba, phần chính: giải pháp của HIA, gồm hai mảng. Mảng thứ nhất là số hoá và khai thác hiện vật: quy trình, IP Hub, quyền của bảo tàng và nguồn thu. Mảng thứ hai là trải nghiệm immersive: các mô hình khả thi, trình diễn trên hiện vật, dịch vụ, hành trình tham quan và cách triển khai. Phần này khép lại bằng phương án hợp tác và lời mời. Trang cuối là nguồn số liệu.</aside>
</section>
'''))

# ---------- 3. Giới thiệu ----------
SLIDES.append(('gioi-thieu', f'''<section id="gioi-thieu" lang="vi" data-transition="fade">
<div class="grid12"></div>
<div class="eyebrow rise"><div class="rule"></div><p class="kicker">{P1}</p></div>
<img class="gt-logo rise" style="--i:1;position:absolute;left:128px;top:220px" src="{{{{logo-red}}}}" alt="Logo HIA Heritage Innovation Alliance">
<div class="gt-left" style="top:370px">
<h2 class="title rise" style="--i:2">Sứ mệnh <i>của HIA</i></h2>
<p class="gt-def rise" style="--i:3">Liên minh kết nối đơn vị sở hữu bản quyền, nhà thiết kế, làng nghề và kênh phân phối, nhằm gia tăng giá trị cho nền công nghiệp văn hoá Việt Nam.</p>
<div class="spec rise" style="--i:4">
<div class="spec-row"><p class="k">Đơn vị phát triển</p><p class="v">Tổng công ty Truyền thông đa phương tiện (VTC)</p></div>
<div class="spec-row"><p class="k">Đối tác chuyên môn</p><p class="v">Bảo tàng Lịch sử Quốc gia</p></div>
</div>
</div>
<div class="gt-win" style="--i:0;left:1000px;top:250px;width:680px"><div class="gt-bar"><i></i><i></i><i></i><p>HIA IP Hub</p></div><img src="{{{{hub}}}}" alt="Trang chủ HIA IP Hub" style="height:402px"></div>
<div class="gt-win" style="--i:1;left:1170px;top:490px;width:622px"><div class="gt-bar"><i></i><i></i><i></i><p>HIA Store</p></div><img src="{{{{store}}}}" alt="Trang chủ HIA Store" style="height:350px"></div>
<p class="gt-pill" style="--i:0;left:1000px;top:190px">HIA IP Hub: kho tư liệu di sản có bản quyền</p>
<p class="gt-pill" style="--i:1;left:1170px;top:892px">HIA Store: kênh bán sản phẩm có tem truy xuất</p>
<div class="sn" aria-label="Phần 1: {P1}"><p class="on">1</p><p class="">2</p><p class="">3</p></div>
{MK}
<div class="foot"><p></p><p class="pg"></p></div>
<aside>HIA là liên minh kết nối đơn vị sở hữu bản quyền, nhà thiết kế, làng nghề và kênh phân phối. Đơn vị phát triển là Tổng công ty Truyền thông đa phương tiện VTC, đối tác chuyên môn là Bảo tàng Lịch sử Quốc gia. Hai nền tảng đang có: HIA IP Hub lưu và cấp quyền tư liệu di sản, HIA Store bán sản phẩm có tem truy xuất. Với bảo tàng, hai nền tảng này là phần nối tiếp của trải nghiệm tại chỗ.</aside>
</section>
'''))

# ---------- 4. Vòng giá trị ----------
import math
def seg(a0, a1, r0, r1, cx=960, cy=600):
    p = lambda r, a: f'{cx + r*math.sin(math.radians(a)):.1f} {cy - r*math.cos(math.radians(a)):.1f}'
    return f'M{p(r1,a0)} A{r1} {r1} 0 0 1 {p(r1,a1)} L{p(r0,a1)} A{r0} {r0} 0 0 0 {p(r0,a0)} Z'
ring = ''.join(f'<path d="{seg(-36+72*k+1, 36+72*k-1, 122, 232)}" fill="{"#591B0E" if k == 0 else ("#E3CFA2" if k % 2 else "#EAD9B2")}"/>' for k in range(5))
lab = ''.join(f'<div class="vg-seg{" on" if k == 0 else ""}" style="left:{960+177*math.sin(math.radians(72*k))-90:.0f}px;top:{600-177*math.cos(math.radians(72*k))-34:.0f}px"><p class="n">{k+1}</p><p>{t}</p></div>' for k, t in enumerate(['Tư liệu', 'Thiết kế', 'Sản xuất', 'Phân phối', 'Dữ liệu']))
def vc(x, y, b, h, d, i, me=False): return f'<div class="vg-card{" me" if me else ""} rise" style="--i:{i};left:{x}px;top:{y}px"><div class="vg-h"><p class="b">{b}</p><h3>{h}</h3></div><p class="d">{d}</p></div>'
S('vong-gia-tri', 'alt', 1, 'Hệ sinh thái HIA', 'Nối mắt xích đang đứt, <i>mỗi bên thêm giá trị</i>',
  f'''<svg style="position:absolute;left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080" aria-label="Vòng hệ sinh thái HIA gồm năm khâu tư liệu, thiết kế, sản xuất, phân phối, dữ liệu; khâu tư liệu của bảo tàng được tô đậm"><defs><marker id="vgah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#A88C5E"/></marker><marker id="vgahd" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#591B0E"/></marker></defs><circle cx="960" cy="600" r="262" fill="none" stroke="#C98A1F" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="4 8"/>{ring}<path d="M588 381 C700 372 800 366 866 384" fill="none" stroke="#591B0E" stroke-width="3" marker-end="url(#vgahd)"/><path d="M588 601 C640 601 680 580 724 560" fill="none" stroke="#A88C5E" stroke-width="3" marker-end="url(#vgah)"/><path d="M588 821 C680 830 760 810 806 780" fill="none" stroke="#A88C5E" stroke-width="3" marker-end="url(#vgah)"/><path d="M1332 381 C1260 390 1200 420 1168 468" fill="none" stroke="#A88C5E" stroke-width="3" marker-end="url(#vgah)"/><path d="M1332 601 C1290 601 1240 601 1206 601" fill="none" stroke="#A88C5E" stroke-width="3" marker-end="url(#vgah)"/><path d="M1332 821 C1240 830 1160 810 1112 782" fill="none" stroke="#A88C5E" stroke-width="3" marker-end="url(#vgah)"/><circle cx="960" cy="600" r="106" fill="#7F3D11" stroke="#F3D27A" stroke-width="3"/></svg>
{lab}
<div class="vg-hub"><img src="{{{{mark}}}}" alt="Biểu tượng HIA"><p>Nền tảng HIA</p></div>
''' + vc(128,296,1,'Bảo tàng, đơn vị quản lý di sản','Thêm nguồn thu bản quyền, trải nghiệm tương tác, lan toả di sản.',2,True) + vc(128,516,5,'Khách tham quan, người mua','Trải nghiệm và sản phẩm chính thống, có nguồn gốc rõ ràng.',3) + vc(128,736,4,'Kênh phân phối','Đa dạng nguồn hàng, nguồn hàng chính thống.',4)
  + vc(1332,296,2,'Nhà thiết kế','Kho dữ liệu hiện vật, bản quyền được bảo vệ.',5) + vc(1332,516,'+','Doanh nghiệp đầu tư','Thiết kế mới, đa dạng danh mục sản phẩm, nguồn đối tác uy tín.',6) + vc(1332,736,3,'Xưởng sản xuất','Thêm đơn hàng ổn định, nâng cao uy tín trong ngành.',7),
  'Hệ sinh thái HIA nối năm khâu: tư liệu, thiết kế, sản xuất, phân phối và dữ liệu. Vòng này bắt đầu từ tư liệu, tức là từ bảo tàng. Khi hiện vật được số hoá và cấp quyền rõ ràng, các khâu sau mới có chất liệu chính thống để làm việc, và phần giá trị tạo ra quay lại bảo tàng dưới dạng phí bản quyền và công chúng mới.')

# ---------- 5. Chuỗi giá trị ----------
X = [266, 543, 820, 1098, 1375, 1652]
IC = ['<circle cx="14" cy="26" r="8"/><path d="M20 20 L34 6 M28 12 L32 16 M24 16 L28 20"/>', '<path d="M20 4 C11 4 6 11 6 17 C6 23 11 26 13 30 H27 C29 26 34 23 34 17 C34 11 29 4 20 4 Z M14 34 H26"/>', '<circle cx="20" cy="20" r="16"/><path d="M13 20 L18 25 L27 15"/>', '<path d="M6 34 L22 18 M20 8 L32 20 L28 24 L16 12 Z M26 6 L34 14"/>', '<circle cx="20" cy="20" r="16"/><path d="M4 20 H36 M20 4 C13 12 13 28 20 36 C27 28 27 12 20 4"/>', '<path d="M5 35 H35 M10 30 V20 M17 30 V12 M24 30 V16 M31 30 V8"/>']
nodes = ''.join(f'<circle cx="{x}" cy="360" r="46" fill="{"#F3D27A" if i == 0 else "#3A1208"}" stroke="#F3D27A" stroke-width="3"/><g transform="translate({x-20} 340)" fill="none" stroke="{"#591B0E" if i == 0 else "#F3D27A"}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{IC[i]}</g>' for i, x in enumerate(X))
gaps = ''.join(f'<p class="cg-gap" style="--i:{i};left:{X[i]+56}px">{t}</p>' for i, t in enumerate(['Tiếp cận dữ liệu gốc', 'Bảo vệ bản quyền', 'Bảo chứng chất lượng', 'Công cụ hỗ trợ', 'Gắn kết giá trị']))
cols = ''.join(f'<div class="cg-col{" me" if i == 0 else ""} rise" style="--i:{i+2};left:{X[i]-132}px"><p class="n">{i+1}</p><h3>{h}</h3><p class="d">{d}</p></div>' for i, (h, d) in enumerate([
  ('Nguồn sở hữu &amp; quản lý di sản', 'Bảo tàng, ban quản lý di tích, v.v.'), ('Thiết kế, sáng tạo', 'Studio, hoạ sĩ, nhà thiết kế, v.v.'), ('Thẩm định, bảo chứng', 'Hội đồng chuyên gia, cơ quan quản lý bản quyền, v.v.'), ('Sản xuất', 'Làng nghề, xưởng thủ công, OEM/ODM, v.v.'), ('Phân phối', 'Cửa hàng bảo tàng, khu di tích, kênh trực tuyến, v.v.'), ('Truy xuất, đo lường', 'Tem QR/NFC, đối soát minh bạch.')]))
S('chuoi-gia-tri', 'dark', 1, 'Vai trò của HIA', 'Sáu mắt xích rời rạc, <i>HIA kết nối và liên kết</i>',
  f'''<svg style="position:absolute;left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080" aria-label="Chuỗi sáu mắt xích, HIA lấp năm khoảng trống giữa chúng"><path d="M266 360 H1652" stroke="#F3D27A" stroke-width="3" stroke-dasharray="6 8"/>{nodes}</svg>
{gaps}
<p class="cg-here" style="left:128px;width:276px;text-align:center">Quý đơn vị ở đây</p>
{cols}
<p class="cg-lg fade" style="--i:6"><span></span>Phần HIA tham gia để lấp khoảng trống giữa hai mắt xích trong chuỗi giá trị</p>
<div class="cg-role rise" style="--i:7"><p class="k">Vai trò của HIA</p><p class="v">Xây dựng trải nghiệm và kho tài nguyên số từ hiện vật, tổ chức thẩm định yếu tố văn hoá, kết nối nhà thiết kế, xưởng sản xuất và kênh phân phối, đối soát minh bạch cho các bên.</p></div>''',
  'Chuỗi giá trị sản phẩm văn hoá có sáu mắt xích đang rời nhau. Bảo tàng đứng ở mắt xích đầu tiên, là nơi giữ hiện vật và tri thức gốc. HIA lấp năm khoảng trống ở giữa. Nếu mắt xích đầu tiên không tham gia, các mắt xích sau thiếu nguồn chính thống; vì vậy tài liệu này đi thẳng vào điều bảo tàng cần và điều HIA có thể làm.')

# ---------- 6. Đối tượng ----------
ic = {'bt': '<path d="M12 46 L60 14 L108 46 Z M20 100 H100 M12 110 H108 M28 54 V92 M50 54 V92 M70 54 V92 M92 54 V92"/>',
      'dt': '<path d="M14 40 C34 38 46 28 60 14 C74 28 86 38 106 40 M26 42 V104 M94 42 V104 M12 104 H108 M44 104 V72 C44 62 76 62 76 72 V104 M26 58 H94"/>',
      'st': '<path d="M22 30 H98 V100 H22 Z M22 30 L34 14 H86 L98 30 M60 44 C48 56 46 70 60 88 C74 70 72 56 60 44 Z"/>'}
def sg(no, bg, i, h, p, fit): return f'<div class="segc rise" style="--i:{int(no)+1}"><div class="seg-vis" style="background:{bg}"><p class="seg-no">{no}</p><svg style="left:auto;right:36px" width="120" height="120" viewBox="0 0 120 120" data-alt="decorative"><g fill="none" stroke="#F3D27A" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">{ic[i]}</g></svg></div><div class="seg-body"><h3>{h}</h3><p>{p}</p><p class="fit">{fit}</p></div></div>'
S('doi-tuong', '', 2, 'Đơn vị quản lý di sản', 'Ba nhóm đơn vị <i>HIA mong muốn đồng hành</i>',
  '<div class="seg4 seg3">' + sg('01','#591B0E','bt','Bảo tàng công lập','Giữ sưu tập lớn và đội ngũ chuyên môn. Cần làm mới cách kể chuyện, phục vụ học sinh và khách quốc tế trong khuôn khổ ngân sách.','Phù hợp: phòng trải nghiệm, trưng bày tương tác, chương trình học đường.')
  + sg('02','#7F3D11','dt','Ban quản lý di tích, di sản','Không gian gốc là hiện vật lớn nhất và cũng dễ tổn thương nhất. Cần thêm nội dung mà không can thiệp vào kết cấu di tích.','Phù hợp: AR tại điểm, trình chiếu không chạm, thuyết minh số đa ngữ.')
  + sg('03','#9E3412','st','Bảo tàng tư nhân, nhà sưu tập','Sưu tập riêng, câu chuyện riêng, quyết định nhanh. Cần đưa sưu tập ra công chúng rộng hơn và có nguồn thu để duy trì.','Phù hợp: triển lãm số, trải nghiệm lưu động, cấp quyền thiết kế sản phẩm.') + '</div>',
  'HIA hướng tới ba nhóm. Bảo tàng công lập có sưu tập và chuyên gia nhưng phải tính theo ngân sách. Ban quản lý di tích cần giải pháp không xâm lấn. Bảo tàng ngoài công lập và nhà sưu tập cần đưa sưu tập ra công chúng rộng hơn. Khi trình bày, hỏi người nghe thuộc nhóm nào để chọn ví dụ phù hợp ở các trang sau.', grid=True)

# ---------- 7. Cơ hội ----------
S('co-hoi', '', 2, 'Cơ hội', 'Chính sách mới trong thời kỳ <i>công nghiệp Văn hoá</i>',
  '''<div class="op3 op4">
<div class="op rise" style="--i:2"><p class="big">31/12/2027</p><p class="what">Thời hạn phải số hoá di sản và chia sẻ dữ liệu với Kho dữ liệu văn hoá số quốc gia</p><p class="so">Mỗi hiện vật được số hoá có thể dùng tiếp cho trưng bày tương tác, giáo dục và thiết kế sản phẩm.</p></div>
<div class="op rise" style="--i:3"><p class="big">7% GDP</p><p class="what">Mục tiêu đóng góp của công nghiệp văn hoá vào năm 2030</p><p class="so">Hiện vật trong kho là tài nguyên sẵn có. Số hoá và cấp quyền khai thác giúp bảo tàng tăng nguồn thu.</p></div>
<div class="op rise" style="--i:4"><p class="big">100%</p><p class="what">Học sinh tham gia hoạt động văn hoá, nghệ thuật, giáo dục di sản ít nhất một lần mỗi năm học, đến năm 2030</p><p class="so">Bảo tàng có nhu cầu trực tiếp về chương trình tương tác dành cho nhà trường.</p></div>
<div class="op rise" style="--i:5"><p class="big">3/2027</p><p class="what">Thời điểm dự kiến ban hành bộ tiêu chí hiệu quả hoạt động bảo tàng</p><p class="so">Số liệu về khách và mức độ tham gia sẽ cần được ghi nhận thường xuyên.</p></div>
</div>
<div class="op-so rise" style="--i:6"><p class="k">Luật Di sản văn hoá</p><p class="v">Hoạt động trưng bày của bảo tàng bao gồm trưng bày điện tử. Luật cũng ghi nhận hoạt động trải nghiệm tại bảo tàng và cho phép bảo tàng công lập sử dụng tài sản công để cung cấp dịch vụ theo quy định.</p></div>''',
  'Bốn mốc này lấy từ văn bản của Đảng và Chính phủ. Quyết định 1956 năm 2026 đặt hạn cuối năm 2027 cho việc số hoá và chia sẻ dữ liệu di sản, và dự kiến ban hành bộ tiêu chí hiệu quả hoạt động bảo tàng vào tháng 3 năm 2027. Nghị quyết 299 năm 2026 đặt mục tiêu 80 phần trăm người học vào năm 2028 và 100 phần trăm vào năm 2030; đây là chỉ tiêu chung về hoạt động văn hoá và giáo dục di sản, không phải chỉ tiêu riêng về thăm bảo tàng. Luật Di sản văn hoá 2024 có hiệu lực từ 1/7/2025, các điều 74, 75 và 77. Mục tiêu công nghiệp văn hoá đóng góp 7 phần trăm GDP vào năm 2030 nằm trong Nghị quyết 80 của Bộ Chính trị năm 2026 và Quyết định 2486 năm 2025 của Thủ tướng; đây là mục tiêu của cả ngành, không phải của riêng bảo tàng. Phần của bảo tàng là đưa hiện vật đang lưu kho vào khai thác: số hoá một lần, sau đó cấp quyền cho trưng bày, trải nghiệm và sản phẩm.', grid=True, w=True)

# ---------- 8. Tiềm năng thương mại ----------
TN = [('21,55 triệu', 'khách quốc tế trong 11 tháng năm 2026, cao nhất từ trước tới nay'),
  ('162 USD', 'mỗi khách chi mua sắm một chuyến, Thái Lan khoảng 300 USD'),
  ('77,3%', 'Gen Z được khảo sát sẵn sàng mua sản phẩm mang bản sắc Việt'),
  ('2,5 lần', 'giá hàng chính hãng tại di tích so với hàng trôi nổi')]
TB = [('MU:DS', 'Bảo tàng Quốc gia Hàn Quốc', [('2024', '21,3', 101), ('2025', '41,3', 196), ('2026*', '44,2', 210)], 'Doanh thu, tỷ won. *Tính đến 7/12', '2.288 mẫu', 'sản phẩm đang bán, tháng 8/2025'),
  ('Cố Cung', 'Bắc Kinh, Trung Quốc', [('2013', '0,6', 84), ('2016', 'gần 1', 138), ('2017', '1,5', 210)], 'Doanh thu, tỷ tệ', 'Hơn 9.600 mẫu', 'sản phẩm văn hoá, năm 2018')]
S('so-sanh', '', 2, 'Tiềm năng thương mại', 'Hiện vật là tài sản <i>có thể tạo nguồn thu</i>',
  '<div class="tn">' + ''.join(f'<div class="tn-c rise" style="--i:{n}"><h3>{a}</h3><p class="tn-n">{b}</p><div class="tn-bars">'
  + ''.join(f'<div class="tn-col"><p class="tn-bv">{v}</p><div class="tn-b" style="height:{h}px"></div><p class="tn-by">{y}</p></div>' for y, v, h in bars)
  + f'</div><p class="tn-s">{cap}</p><div class="tn-cc"><p class="tn-big">{big}</p><p class="tn-s">{d}</p></div></div>' for n, (a, b, bars, cap, big, d) in enumerate(TB, 2))
  + '<div class="tn-c me rise" style="--i:4"><h3>Việt Nam đang có nhu cầu</h3>' + ''.join(f'<div class="tn-r"><p class="tn-rv">{v}</p><p class="tn-rd">{d}</p></div>' for v, d in TN) + '</div></div>',
  'Hai cột đầu là bằng chứng hiện vật tạo ra doanh thu lớn. MU:DS tăng từ 21,3 lên 41,3 tỷ won trong năm 2025, một phần nhờ làn sóng văn hoá Hàn. Cố Cung đạt khoảng 1,5 tỷ tệ năm 2017 theo lời giám đốc khi đó; có nguồn khác nêu trên 1 tỷ tệ do khác phạm vi tính. Số năm 2013 và 2016 lấy từ báo cáo tư vấn được báo chí dẫn lại. Hai số khác năm và khác phạm vi, không dùng để xếp hạng. Cột bên phải cho thấy Việt Nam có khách và có nhu cầu, nhưng thiếu sản phẩm chính hãng. Số Gen Z và mức chênh giá lấy từ khảo sát của HIA. Khi được hỏi về cách tổ chức: MU:DS do một quỹ điều hành toàn bộ, Cố Cung để nhiều đơn vị cùng khai thác và năm 2018 từng gây nhầm lẫn về nguồn chính thức, vì vậy HIA đề xuất một đầu mối cấp quyền.')

# ---------- 9. Tiềm năng của immersive ----------
IM = [('Indianapolis, Hoa Kỳ', 'THE LUME, Bảo tàng Newfields', '235.000', 'lượt khách', 'Hơn 8.600 lượt mua, gia hạn thẻ hội viên trong bốn tháng đầu', 'Triển lãm đông khách nhất trong 140 năm của bảo tàng'),
  ('Paris, Pháp', 'Chuyến đi VR, Bảo tàng Orsay', 'Gần 80.000', 'lượt khách', 'Nội dung làm một lần, sau đó bán vé tiếp tại Atlanta, Hoa Kỳ', '96% khách được hỏi muốn tìm hiểu thêm về hội hoạ Ấn tượng'),
  ('Tokyo, Nhật Bản', 'teamLab Planets', '2,5 triệu', 'lượt khách một năm', 'Kỷ lục Guinness: bảo tàng của một nhóm nghệ sĩ đông khách nhất', 'Khoảng 70% khách đến từ nước ngoài')]
S('kinh-nghiem', 'dark', 2, 'Tiềm năng của immersive', 'Immersive lan toả di sản, <i>tạo nguồn thu</i>',
  '<div class="im">' + ''.join(f'<div class="im-c rise" style="--i:{i+2}"><p class="im-p">{p}</p><h3>{h}</h3><p class="im-n">{n} <span>{u}</span></p><p class="im-k">Thương mại</p><p class="im-d">{a}</p><p class="im-k">Lan toả</p><p class="im-d">{b}</p></div>' for i, (p, h, n, u, a, b) in enumerate(IM)) + '</div>'
  + '<div class="im-v"><div class="im-g rise" style="--i:5;min-width:0;width:821px;height:223px;box-sizing:border-box"><h3>Khoảng trống tại Việt Nam</h3><p>Nhiều bảo tàng, khu di tích có không gian rộng, nhiều chỗ cho trải nghiệm tương tác. Một số nơi đã có 3D mapping, VR, nhưng triển khai còn sơ sài, vận hành công nghệ chưa mượt mà và thiếu yếu tố sáng tạo.</p></div>'
  + '<div class="im-g me rise" style="--i:6;min-width:0;width:821px;height:219px;box-sizing:border-box"><h3>Nguồn thu mới cho thiết chế văn hoá</h3><p>Tour đêm 3D mapping ở Bảo tàng Chứng tích Chiến tranh: vé <b>150.000 đ</b>, vé tham quan thường <b>40.000 đ</b>. Gần <b>2.000 vé</b> được đặt trong chưa đầy hai tuần.</p></div></div>',
  'Ba trường hợp cho thấy immersive vừa bán được vé, vừa đưa bảo tàng đến công chúng mới. Newfields: số khách do đơn vị vận hành công bố, báo Indianapolis Business Journal dẫn lại; triển lãm Van Gogh, 7/2021 đến 5/2022. Triển lãm sau còn khoảng 120.000 khách, nên nội dung cần làm mới đều đặn. Orsay: trải nghiệm VR “Một tối với các hoạ sĩ Ấn tượng, Paris 1874”, năm 2024; tỷ lệ 96% là khảo sát do bảo tàng đặt hàng một viện độc lập. teamLab Planets: 4/2023 đến 3/2024, là bảo tàng nghệ thuật số, không trưng bày hiện vật. Ba nơi đều không công bố doanh thu riêng của phần immersive. Việt Nam có 177 bảo tàng, hơn 4 triệu tài liệu, hiện vật. Nhận xét về cách triển khai hiện nay là đánh giá của HIA, nên nói về mặt bằng chung và không nêu tên bảo tàng cụ thể. Chưa tìm thấy bảo tàng nào công bố doanh thu riêng từ immersive, đây là điều HIA có thể giúp đo từ dự án đầu tiên. Tour đêm tại Bảo tàng Chứng tích Chiến tranh không phải dự án của HIA.', 'Nguồn đầy đủ ở trang cuối')

# ---------- 11. Thách thức ----------
svg = lambda p: f'<svg width="72" height="72" viewBox="0 0 96 96" data-alt="decorative"><g fill="none" stroke="#9E3412" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{p}</g></svg>'
CH = [('Hiện vật và thương mại hoá', '<path d="M18 12 H78 V84 H18 Z M18 66 H78 M48 24 C38 34 38 44 48 54 C58 44 58 34 48 24"/>', [
    ('Câu chuyện hiện vật chưa được khai thác', 'Khách xem lướt qua tủ kính, ít thấy bối cảnh và công dụng. Cửa hàng lưu niệm cũng thiếu sản phẩm riêng từ sưu tập.'),
    ('Dữ liệu số hoá nằm yên', 'Ảnh, bản quét 3D đã có nhưng chưa thành nội dung và thiết kế sản phẩm.'),
    ('Lo ngại sai lệch và mất quyền', 'Hình ảnh bị phóng tác quá mức hoặc bị dùng ngoài phạm vi cho phép.')]),
  ('Khai thác trải nghiệm tương tác', '<path d="M12 20 H84 V66 H12 Z M34 82 H62 M48 66 V82 M40 32 L60 43 L40 54 Z"/>', [
    ('Du khách chưa thực sự đắm chìm', 'Phần lớn trưng bày vẫn dừng ở việc xem, khách chưa hoà vào không gian.'),
    ('Chi phí cao, tiền vé không đủ bù', 'Thiết bị, nội dung cần vốn lớn ngay từ đầu. Nguồn thu từ vé khó đủ để đầu tư thêm và duy trì sau khi khánh thành.'),
    ('Thiếu nguồn lực triển khai', 'Chưa đủ tài nguyên, con người, công cụ để nghiên cứu và đầu tư.')])]
S('thach-thuc', 'alt', 2, 'Thách thức', 'Hai nhóm thách thức <i>của bảo tàng</i>',
  '<div class="tt">' + ''.join(f'<div class="tt-g{" b" if g else ""} rise" style="--i:{g+2}"><div class="tt-h">{svg(p).replace("#9E3412", "#F3D27A") if g else svg(p)}<h3>{t}</h3></div>' + ''.join(f'<div class="tt-r" data-ch="{g*3+k}"><p class="n">{k+1}</p><div><p class="t">{h}</p><p class="d">{d}</p></div></div>' for k, (h, d) in enumerate(R)) + '</div>' for g, (t, p, R) in enumerate(CH)) + '</div>',
  'Hai nhóm thách thức. Nhóm bên trái là hiện vật và việc thương mại hoá hiện vật. Nhóm bên phải là khai thác trải nghiệm tương tác: khách chưa đắm chìm, chi phí cao, tiền vé không đủ để đầu tư thêm và duy trì, thiếu nguồn lực để tự nghiên cứu và triển khai. Nên hỏi người nghe đang vướng nhất ở điểm nào. Trong bản tương tác, bấm vào từng dòng để xem hướng xử lý của HIA. Đây là nhận định của HIA để cùng trao đổi, chưa phải kết quả khảo sát.', grid=True)

# ---------- 10. Giải pháp ----------
GP = [('Trải nghiệm tương tác và immersive', 'Thiết kế, sản xuất và lắp đặt phòng chiếu immersive, bàn chạm, AR, trò chơi khám phá, xây dựng từ chính hiện vật và hồ sơ khoa học của bảo tàng.'),
  ('Số hoá một lần, dùng nhiều lần', 'Bản quét 3D, ảnh và hoa văn vector dùng chung cho trưng bày, giáo dục, truyền thông và thiết kế sản phẩm.'),
  ('Nội dung được bảo tàng thẩm định', 'Kịch bản, hình ảnh phục dựng và lời thuyết minh chỉ công bố sau khi cán bộ chuyên môn của bảo tàng phê duyệt.'),
  ('Vận hành, bảo trì và đo lường', 'Đào tạo nhân sự tại chỗ, bảo trì thiết bị, làm mới nội dung theo mùa trưng bày, báo cáo mức độ tham gia của khách.'),
  ('Nguồn thu từ tài sản trí tuệ', 'Cấp quyền thiết kế sản phẩm qua HIA IP Hub, bán tại cửa hàng bảo tàng và HIA Store, đối soát bằng tem truy xuất.')]
S('giai-phap', 'alt', 3, 'Giải pháp', '05 giải pháp của HIA <i>cho bảo tàng</i>',
  '<div class="g5" style="top:300px;width:1580px">' + ''.join(f'<div class="g5-row rise" style="--i:{i+2};padding:16px 0 17px"><p class="n">0{i+1}</p><div class="g5-h"><h3>{h}</h3></div><p class="g5-d">{d}</p></div>' for i, (h, d) in enumerate(GP)) + '</div>',
  'Năm giải pháp. Giải pháp đầu tiên là trọng tâm của lời mời này và được trình bày kỹ ở mảng trải nghiệm immersive, từ trang 16. Các trang ngay sau đây nói về số hoá và khai thác hiện vật. Các giải pháp còn lại bảo đảm trải nghiệm chính xác, bền và có nguồn thu quay về bảo tàng.')

# ---------- 11. Dịch vụ ----------
DV = [('Phòng chiếu immersive', 'Tường, sàn và âm thanh dựng lại bối cảnh hiện vật.'),
  ('AR tại hiện vật', 'Xem phần đã mất, cách dùng ngay trước tủ kính.'),
  ('Triển lãm số trên web', 'Xoay hiện vật 3D, xem trưng bày từ xa.'),
  ('Bàn chạm khám phá sưu tập', 'Phóng to hoa văn, so sánh, tra cứu theo chủ đề.'),
  ('Thẻ chạm kể chuyện NFC/QR', 'Thuyết minh đa ngữ, không cần cài ứng dụng.'),
  ('Trò chơi học đường', 'Nhiệm vụ theo tuổi, gắn với giờ học tại bảo tàng.')]
di = lambda i: f'<div class="dv-i{" on" if i == 0 else ""}" data-dv="{i}"><p class="n">{i+1}</p><div><h3>{DV[i][0]}</h3><p class="d">{DV[i][1]}</p></div></div>'
S('dich-vu', 'alt', 3, 'Dịch vụ dành cho bảo tàng', 'Sáu dịch vụ <i>interactive media và immersive</i>',
  f'''<div class="dv-l rise" style="--i:2"><p class="dv-g">Trải nghiệm immersive</p>{di(0)}{di(1)}{di(2)}<p class="dv-g b">Truyền thông tương tác (interactive media)</p>{di(3)}{di(4)}{di(5)}</div>
<div class="dv-r rise" style="--i:4"><div class="dv-st"><div class="dv-p" data-pane="0"><img class="dv-room" src="{{{{room}}}}" alt="Phối cảnh phòng chiếu immersive với hoa văn trống đồng trên tường cong"></div><p class="tag-mh dv-cap">Phối cảnh minh hoạ</p></div>
<div class="dv-f"><div><p class="k">Khách tham quan</p><p class="v" data-f="v">Bước vào không gian hoa văn chuyển động theo mạch chuyện, có âm thanh và ánh sáng.</p></div><div><p class="k">Phù hợp khi</p><p class="v" data-f="p">Bảo tàng có một phòng trống hoặc cần điểm nhấn cho trưng bày chuyên đề.</p></div></div></div>''',
  'Đây là danh mục dịch vụ HIA cung cấp, chia hai nhóm. Nhóm immersive đưa khách vào bên trong câu chuyện: phòng chiếu, AR, triển lãm số. Nhóm truyền thông tương tác để khách chủ động khám phá: bàn chạm, thẻ chạm NFC/QR, trò chơi học đường. Trong bản tương tác, bấm từng dịch vụ để xem mô phỏng; dịch vụ số 6 có trò ghép hoa văn trống đồng chơi được ngay. Hình ảnh là phối cảnh và mô phỏng, chưa phải công trình đã lắp đặt.', w=True)

# ---------- 12. Hành trình ----------
HT = [('Trước chuyến đi', 'Xem trước ba hiện vật tiêu biểu trên triển lãm số, chọn ngôn ngữ và lộ trình.'), ('Đón khách', 'Nhận thẻ chạm bằng ngôn ngữ đã chọn. Bản đồ gợi ý lộ trình theo thời gian của khách.'), ('Tại hiện vật', 'Chạm thẻ để nghe chuyện. AR cho thấy hiện vật khi còn nguyên vẹn.'),
  ('Phòng immersive', 'Hiểu bối cảnh lịch sử qua hình ảnh và âm thanh, không phụ thuộc rào cản ngôn ngữ.'), ('Cửa hàng', 'Chọn sản phẩm làm từ hiện vật vừa xem, quét tem để biết nguồn gốc.'), ('Sau chuyến đi', 'Xem lại hiện vật đã lưu, chia sẻ, mua thêm trên HIA Store.')]
S('hanh-trinh', '', 3, 'Một hành trình tham quan', 'Trải nghiệm nối liền <i>từ trước đến sau chuyến thăm</i>',
  '''<div class="ht-who rise" style="--i:2"><p class="ht-lab">Xem theo nhóm khách:</p><p class="ht-w on" data-ht="0">Khách quốc tế</p><p class="ht-w" data-ht="1">Đoàn học sinh</p><p class="ht-w" data-ht="2">Gia đình có trẻ nhỏ</p></div>
<div class="ht-ln"></div>
<div class="ht6">''' + ''.join(f'<div class="ht-c{" on" if i in (2, 3) else ""} rise" style="--i:{i+3}"><p class="ht-dot">{i+1}</p><h3>{h}</h3><p class="d">{d}</p></div>' for i, (h, d) in enumerate(HT)) + '''</div>
<div class="ht-get rise" style="--i:9"><p class="k">Bảo tàng nhận được</p><p class="v" data-ht-get="1">Số liệu tổng hợp, không định danh: hiện vật được chạm nhiều, thời lượng tại từng điểm, ngôn ngữ sử dụng. Đây là căn cứ để điều chỉnh trưng bày và báo cáo hiệu quả.</p></div>''',
  'Các dịch vụ có giá trị nhất khi nối thành một hành trình. Trang này đi theo khách quốc tế từ trước chuyến đi đến sau khi về nhà. Trong bản tương tác, đổi nhóm khách để xem cùng sáu điểm chạm nhưng nội dung khác cho đoàn học sinh và gia đình. Dữ liệu chỉ thu ở dạng tổng hợp, không định danh; cách thu cụ thể do hai bên thống nhất theo quy định về bảo vệ dữ liệu cá nhân.', w=True)

# ---------- 14. Mô hình khả thi ----------
KT = [('Làm trước', 'Một hiện vật, một căn phòng', 'Bản sao độ nét cao, trình chiếu, bàn chạm. Không đụng đến hiện vật gốc.', 'Nhật Bản', '732.690 lượt khách', '20 hoạt động trải nghiệm di sản, 2018–2022'),
  ('Bước hai', 'Tour đêm 3D mapping', 'Dùng sân và kiến trúc sẵn có, bán vé riêng.', 'TP. Hồ Chí Minh', 'Gần 2.000 vé', 'đặt trong chưa đầy hai tuần, Bảo tàng Chứng tích Chiến tranh'),
  ('Bước ba', 'Bộ trải nghiệm lưu động', 'Làm một lần, luân chuyển qua nhiều bảo tàng để chia chi phí.', 'Paris, REVIVRE', 'Từ 150 m²', 'trải nghiệm AR 15 phút, có bản lưu động'),
  ('Dài hạn', 'Phòng immersive cố định', 'Đầu tư khi thí điểm đã có số liệu về khách.', 'Singapore Odyssea', 'Mở từ 8/2025', 'vòng tay RFID cá nhân hoá hành trình')]
S('kha-thi', 'dark', 3, 'Khả thi tại Việt Nam', '4 mô hình trải nghiệm tương tác theo từng giai đoạn',
  '<div class="kt4">' + ''.join(f'<div class="kt rise" style="--i:{i+2};margin-top:{(3-i)*42}px"><p class="b">{b}</p><h3>{h}</h3><p class="d">{d}</p><div class="rf"><p class="pl">{pl}</p><p class="num">{n}</p><p class="s">{x}</p></div></div>' for i, (b, h, d, pl, n, x) in enumerate(KT)) + '</div>',
  'Bốn mô hình xếp theo thứ tự nên làm. Đọc từ trái sang phải: quy mô và mức đầu tư tăng dần. Nhật Bản: số liệu của Trung tâm Khai thác Di sản Văn hoá, cộng 20 hoạt động có đếm khách. TP. Hồ Chí Minh: tour đêm của Bảo tàng Chứng tích Chiến tranh, vé người lớn 150.000 đồng, không phải dự án của HIA. Không tìm thấy số khách công bố của Singapore Odyssea. Thứ tự ưu tiên là đánh giá sơ bộ, chưa có báo giá kỹ thuật; cần khảo sát từng bảo tàng.',
  foot='Thứ tự ưu tiên là đánh giá sơ bộ, sẽ xác nhận sau khảo sát')

# ---------- 13. Chạm hiện vật ----------
HV = [('Ngôi sao 14 cánh', 'Tâm mặt trống, vị trí của mặt trời trong hoa văn Đông Sơn.'), ('Vành người và nhà sàn', 'Người múa, giã gạo, đánh trống: một ngày hội được khắc lại.'), ('Vành hươu và chim', 'Đàn hươu đi thành hàng, xen giữa là chim đang bay.'), ('Vành chim Lạc', 'Chim mỏ dài sải cánh, nối nhau quanh mặt trống.')]
S('cham-hien-vat', 'night', 3, 'Trình diễn trên một hiện vật', 'Một mặt trống, <i>bốn câu chuyện</i>',
  '''<div class="hv-d rise" style="--i:1"><img src="{{drum}}" alt="Mặt trống đồng Ngọc Lũ, các vành hoa văn đồng tâm quanh ngôi sao 14 cánh"><div class="hv-sh"></div></div>
<svg class="hv-rg" width="820" height="820" viewBox="0 0 820 820" data-alt="decorative"><circle cx="410" cy="410" r="300" fill="none" stroke="#140602" stroke-opacity="0.82" stroke-width="220"/><circle cx="410" cy="410" r="190" fill="none" stroke="#F3D27A" stroke-width="3" stroke-dasharray="4 8"/></svg>
<div class="hv-l">''' + ''.join(f'<div class="hv-i{" on" if i < 2 else ""} rise" style="--i:{i+2}" data-hv="{i}"><p class="n">{i+1}</p><div><h3>{h}</h3><p class="d">{d}</p></div></div>' for i, (h, d) in enumerate(HV)) + '''</div>
<p class="hv-tl hint" data-hv-hint="1">Trống Ngọc Lũ, văn hoá Đông Sơn, Bảo tàng Lịch sử Quốc gia</p>''',
  'Trang trình diễn. Một hiện vật có thể kể nhiều câu chuyện, tuỳ lớp hoa văn khách chọn. Trong bản tương tác: bấm từng lớp để mặt trống tối đi và chỉ sáng vành hoa văn đó; bật đèn soi rồi di tay để tự khám phá; kéo để xoay mặt trống. Cùng nội dung này chạy được trên bàn chạm, điện thoại hoặc tường chiếu. Phần diễn giải hoa văn cần cán bộ chuyên môn của bảo tàng duyệt trước khi dùng chính thức.')

# ---------- 14. Phòng immersive ----------
PI = [('Tường chiếu cong', 'Hoa văn chuyển động theo kịch bản bảo tàng đã duyệt.', 330, 520), ('Điểm tương tác', 'Khách đứng đúng vị trí, lớp hoa văn trước mặt được kể.', 560, 790), ('Góc nghệ nhân', 'Trình diễn nghề, workshop theo lịch.', 1130, 560), ('Kệ sản phẩm từ hiện vật', 'Chạm NFC để nghe chuyện, quét tem để xem nguồn gốc.', 1010, 790)]
SLIDES.append(('phong-immersive', f'''<section id="phong-immersive" class="night" lang="vi" data-transition="fade">
<img class="pi-pic fade" src="{{{{room}}}}" alt="Phối cảnh không gian immersive tại bảo tàng: tường chiếu hoa văn trống đồng, bàn nghệ nhân và kệ sản phẩm">
<div class="pi-sh"></div><div class="pi-top"></div>
<div style="position:relative"><div class="eyebrow rise"><div class="rule"></div><p class="kicker">Không gian immersive tại bảo tàng</p></div>
<h2 class="title w rise" style="--i:1">Bước vào hoa văn, <i>bước ra cùng câu chuyện</i></h2></div>
{''.join(f'<p class="pi-pin{" on" if i == 0 else ""} fade" style="--i:{i+4};left:{x}px;top:{y}px" data-pi="{i}">{i+1}</p>' for i, (h, d, x, y) in enumerate(PI))}
<div class="pi-l">{''.join(f'<div class="pi-i{" on" if i == 0 else ""} rise" style="--i:{i+3}" data-pi="{i}"><p class="n">{i+1}</p><div><h3>{h}</h3><p class="d">{d}</p></div></div>' for i, (h, d, x, y) in enumerate(PI))}</div>
<p class="tag-mh" style="position:absolute;left:1240px;top:850px">Phối cảnh minh hoạ</p>
<div class="sn" aria-label="Phần 3: {P3}"><p class="">1</p><p class="">2</p><p class="on">3</p></div>
{MK}
<div class="foot"><img src="{{{{logo-ivory}}}}" alt="Logo HIA"><p class="pg"></p></div>
<aside>Phối cảnh một không gian immersive đặt trong bảo tàng, có thể làm cố định hoặc theo đợt trưng bày. Bốn thành phần: tường chiếu cong, điểm tương tác, góc nghệ nhân, và kệ sản phẩm phát triển từ chính hiện vật. Với di tích không thể can thiệp, có thể dùng kết cấu tự đứng và máy chiếu di động. Hình ảnh là phối cảnh, quy mô thật tính theo mặt bằng của từng bảo tàng.</aside>
</section>
'''))

# ---------- 15. Triển khai ----------
TK = [('Khảo sát', 'Mặt bằng, sưu tập, nhóm khách mục tiêu, hạ tầng điện và mạng.', 'Chọn hiện vật và câu chuyện ưu tiên'), ('Kịch bản nội dung', 'Mạch chuyện, bản phác trải nghiệm, lời thuyết minh.', 'Duyệt nội dung khoa học'), ('Số hoá, sản xuất', 'Quét 3D, dựng hình, âm thanh, phần mềm tương tác.', 'Cấp quyền tư liệu, duyệt bản dựng'), ('Lắp đặt, chạy thử', 'Lắp thiết bị, thử với khách thật, chỉnh sửa.', 'Nghiệm thu, cử nhân sự tiếp nhận'), ('Vận hành', 'Bảo trì, làm mới nội dung, báo cáo số liệu định kỳ.', 'Đánh giá và quyết định bước tiếp theo')]
S('trien-khai', '', 3, 'Cách triển khai', 'Năm bước, <i>bảo tàng phê duyệt ở từng bước</i>',
  '<div class="tk"><p></p>' + ''.join(f'<div class="hd rise" style="--i:{i+2}"><p class="n">{i+1}</p><h3>{h}</h3></div>' for i, (h, a, b) in enumerate(TK)) + '<p class="rl">HIA thực hiện</p>' + ''.join(f'<p class="c rise" style="--i:{i+4}">{a}</p>' for i, (h, a, b) in enumerate(TK)) + '<p class="rl">Bảo tàng quyết định</p>' + ''.join(f'<p class="c m rise" style="--i:{i+6}">{b}</p>' for i, (h, a, b) in enumerate(TK)) + '''</div>
<div class="op-so rise" style="--i:12;top:756px"><p class="k">Bắt đầu nhỏ</p><p class="v">HIA đề xuất thí điểm với một nhóm hiện vật hoặc một phòng, thống nhất trước tiêu chí đánh giá, sau đó mới mở rộng. Thời gian và kinh phí được lập riêng cho từng dự án sau bước khảo sát.</p></div>''',
  'Quy trình năm bước. Hàng trên là việc HIA làm, hàng dưới là điểm bảo tàng quyết định. Không bước nào đi tiếp khi chưa có phê duyệt của bảo tàng. Bước năm quan trọng ngang các bước trước: hợp đồng cần ghi rõ phạm vi bảo trì, thời gian khắc phục sự cố và lịch làm mới nội dung. Đề xuất bắt đầu bằng thí điểm.', grid=True)

# ---------- 18. Quy trình làm việc với bảo tàng ----------
# v = HIA, b = bảo tàng, h = cả hai bên (sơ đồ gốc ghi VTC)
IC = {'tay': '<path d="M6 30 L24 24 L46 34 L70 24 L90 30 M6 62 L20 62 L44 82 L56 76 L66 70 L74 62 L90 62 M46 34 L34 50 L44 54 L56 46 L74 62 M44 68 L56 76 M54 60 L66 70"/>',
  'bang': '<path d="M22 18 H74 V86 H22 Z M38 10 H58 V24 H38 Z M32 42 L37 47 L45 37 M52 42 H64 M32 64 L37 69 L45 59 M52 64 H64"/>',
  'soi': '<path d="M66 40 V12 H18 V84 H42 M30 28 H54 M30 42 H44"/><circle cx="62" cy="62" r="15"/><path d="M73 73 L86 86"/>',
  'ds': '<path d="M70 48 V12 H20 V84 H48 M32 28 H58 M32 44 H58 M32 60 H46 M56 72 L66 82 L86 60"/>',
  'cot': '<path d="M12 84 H84 M22 84 V60 M40 84 V46 M58 84 V32 M54 14 L64 24 L82 6"/>',
  'khung': '<path d="M10 30 V10 H30 M66 10 H86 V30 M86 66 V86 H66 M30 86 H10 V66 M26 30 H70 M26 48 H70 M26 66 H54"/>',
  'rang': '<path d="M62 34 V10 H18 V84 H42 M30 28 H50 M30 44 H42"/><circle cx="64" cy="66" r="11"/><path d="M64 46 V55 M64 77 V86 M44 66 H53 M75 66 H84"/>',
  'may': '<path d="M10 28 H30 L38 16 H58 L66 28 H86 V78 H10 Z"/><circle cx="48" cy="52" r="15"/>',
  'lich': '<path d="M12 20 H84 V84 H12 Z M12 40 H84 M30 10 V28 M66 10 V28 M28 54 H36 M46 54 H54 M64 54 H70 M28 70 H36 M46 70 H54"/>',
  'duyet': '<path d="M20 12 H76 V84 H20 Z M32 28 H64 M34 56 L44 66 L64 44"/>',
  'nha': '<path d="M12 36 L48 12 L84 36 Z M22 36 V72 M39 36 V72 M57 36 V72 M74 36 V72 M12 84 H84 M16 72 H80"/>',
  'binh': '<path d="M36 12 H60 M40 12 V24 C22 34 20 60 36 84 H60 C76 60 74 34 56 24 V12 M26 46 H70 M29 60 H67"/>',
  'nhan': '<path d="M38 8 H58 M42 8 V16 C30 24 30 40 40 50 H56 C66 40 66 24 54 16 V8 M8 64 H26 L44 70 H60 L84 60 M8 84 H56 L88 68"/>',
  'dat': '<path d="M38 12 H58 M42 12 V20 C28 30 28 50 40 64 H56 C68 50 68 30 54 20 V12 M20 64 H76 V76 H20 Z M12 86 H84 M8 30 L20 40 M88 30 L76 40"/>',
  'quet': '<path d="M10 28 V10 H28 M68 10 H86 V28 M86 68 V86 H68 M28 86 H10 V68 M6 48 H90 M40 24 H56 M42 24 V30 C32 38 32 58 42 72 H54 C64 58 64 38 54 30 V24"/>',
  'man': '<path d="M42 66 H10 V14 H86 V38 M34 82 H50"/><circle cx="62" cy="56" r="13"/><path d="M72 66 L86 80"/>',
  'nt': '<path d="M10 14 H86 V66 H10 Z M34 84 H62 M48 66 V84 M34 40 L44 50 L64 28"/>',
  'ky': '<path d="M62 30 V10 H16 V84 H70 V66 M28 26 H50 M28 40 H42 M28 70 H44 M50 58 L80 28 L88 36 L58 66 L48 68 Z"/>',
  'kho': '<ellipse cx="48" cy="20" rx="32" ry="10"/><path d="M16 20 V76 C16 90 80 90 80 76 V20 M16 39 C16 53 80 53 80 39 M16 58 C16 72 80 72 80 58"/>'}
QT = [('Chọn lọc', [('h', 'tay', 'Thoả thuận hợp tác'), ('v', 'bang', 'Xây dựng tiêu chí lựa chọn'), ('b', 'soi', 'Rà soát danh sách hiện vật, tư liệu'), ('h', 'ds', 'Danh sách ngắn hiện vật, tư liệu'), ('b', 'cot', 'Xác nhận khả năng khai thác'), ('h', 'khung', 'Danh sách cần số hoá')]),
  ('Chuẩn bị', [('v', 'rang', 'Yêu cầu kỹ thuật số hoá'), ('h', 'may', 'Khảo sát cụ thể'), ('v', 'lich', 'Xây dựng kế hoạch'), ('v', 'duyet', 'HIA duyệt kế hoạch'), ('b', 'nha', 'Đơn vị quản lý di sản duyệt'), ('b', 'binh', 'Hiện vật, tư liệu')]),
  ('Số hoá', [('v', 'nhan', 'Tiếp nhận hiện vật, tư liệu'), ('v', 'dat', 'Chuẩn bị quét hiện vật, tư liệu'), ('v', 'quet', 'Quét hiện vật, tư liệu, tiền xử lý dữ liệu'), ('v', 'man', 'Kiểm tra dữ liệu'), ('b', 'nt', 'Nghiệm thu dữ liệu'), ('b', 'ky', 'Ký số hồ sơ'), ('b', 'kho', 'Kho dữ liệu gốc')])]
WHO = {'v': 'HIA', 'b': 'Bảo tàng', 'h': 'Cả hai bên'}
def qt():
    Y, D = 362, 190; o = ''; k = 0; path = f'M292 {Y+36}'; ar = ''
    for n in range(3):
        y = Y + 36 + D*n; g = y + 143
        path += ' H1800' if n < 2 else ' H1640'
        if n < 2: path += f' Q1812 {y} 1812 {y+12} V{g-12} Q1812 {g} 1800 {g} H122 Q110 {g} 110 {g+12} V{y+D-12} Q110 {y+D} 122 {y+D} H292'
        ar += f'<path d="M1622 {y-12} L1642 {y} L1622 {y+12} Z" fill="#C98A1F"/>'
    o += f'<svg style="position:absolute;left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080" data-alt="decorative"><path d="{path}" fill="none" stroke="#C98A1F" stroke-width="4"/>{ar}</svg>'
    for n, (ph, st) in enumerate(QT):
        y = Y + D*n; m = len(st) - 1; w = 1290/m
        o += f'<div class="qt-ph rise" style="--i:{k+2};left:128px;top:{y}px"><p class="n">{n+1}</p><h3>{ph}</h3></div>'
        for i, (a, c, t) in enumerate(st):
            k += 1; out = i == m; ww = 190 if out else round(w) - 6; cx = 1697 if out else 302 + w*(i+.5); ink = '#591B0E' if a == 'b' else '#F7F3EA'
            o += f'<div class="qt-s {a}{" out" if out else ""} rise" data-who="{a}" style="--i:{k+2};left:{round(cx-ww/2)}px;top:{y}px;width:{ww}px"><div class="ic"><svg width="44" height="44" viewBox="0 0 96 96" data-alt="{WHO[a]}"><g fill="none" stroke="{ink}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{IC[c]}</g></svg></div><p>{t}</p></div>'
    return o
S('quy-trinh', '', 3, 'Quy trình số hoá hiện vật', '@@',
  '<div class="ht-who qt-l rise" style="--i:2;top:218px"><p class="ht-lab">Bên thực hiện:</p>' + ''.join(f'<div class="ht-w {a}" data-qt="{a}"><div class="sw"></div><p>{WHO[a]}</p></div>' for a in 'vbh') + '</div>' + qt(),
  'Quy trình ba giai đoạn, đọc từ trái sang phải, hết hàng thì theo đường nối xuống hàng dưới. Chọn lọc: từ thoả thuận hợp tác đến danh sách cần số hoá. Chuẩn bị: từ yêu cầu kỹ thuật đến khi đơn vị quản lý di sản duyệt và hiện vật sẵn sàng. Số hoá: từ tiếp nhận hiện vật đến kho dữ liệu gốc. Bảo tàng rà soát, duyệt kế hoạch, nghiệm thu và ký số hồ sơ. Trong bản tương tác, bấm tên từng bên để làm nổi phần việc của bên đó. Đây là quy trình chi tiết cho phần chọn hiện vật và số hoá, nằm trong năm bước triển khai ở trang 21.')

# người dùng bỏ tiêu đề lớn của trang này trong Slides
SLIDES[-1] = (SLIDES[-1][0], SLIDES[-1][1].replace('<h2 class="title rise" style="--i:1">@@</h2>\n', ''))
assert '@@' not in SLIDES[-1][1]

# ---------- 18b. IP Hub ----------
def ihi(d, c='#F3D27A'): return f'<svg width="44" height="44" viewBox="0 0 96 96" data-alt="decorative"><g fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{d}</g></svg>'
S('ip-hub', 'dark', 3, 'HIA IP Hub', 'Sau số hoá, dữ liệu <i>được đưa lên IP Hub</i>',
  '''<svg style="position:absolute;left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080" data-alt="decorative"><g fill="none" stroke="#C98A1F" stroke-width="3"><path d="M448 535 H512"/><path d="M1260 535 H1300 M1300 410 V660 M1300 410 H1324 M1300 660 H1324"/><path d="M1567 772 V806"/><path d="M288 806 V790"/></g><g fill="#C98A1F"><path d="M508 523 L528 535 L508 547 Z"/><path d="M1320 398 L1340 410 L1320 422 Z"/><path d="M1320 648 L1340 660 L1320 672 Z"/><path d="M276 792 L288 772 L300 792 Z"/></g></svg>
<div class="iu-a rise" style="--i:2"><p class="k">Từ bảo tàng</p><h3>Kho dữ liệu gốc</h3><div class="iu-ls">''' + ''.join(f'<p>{t}</p>' for t in ['Mô hình 3D', 'Ảnh độ nét cao', 'Hoạ tiết vector', 'Video tư liệu', 'Hồ sơ hiện vật']) + '''</div><p class="nt">Bảo tàng chọn phần được đưa lên Hub.</p></div>
<div class="iu-h rise" style="--i:3"><div class="iu-w"><div class="iu-bar"><div></div><div></div><div></div><p>merch.vtc.vn/ip-hub</p></div><div class="iu-im"><img src="{{hub}}" alt="Trang chủ HIA IP Hub với ô tìm kiếm dữ liệu di sản"></div></div>
<div class="iu-f">''' + ''.join(f'<div>{ihi(d)}<p>{t}</p></div>' for d, t in [(IC['soi'], 'Tra cứu theo hiện vật, chủ đề'), (IC['duyet'], 'Mỗi tệp ghi rõ phạm vi sử dụng'), (IC['nt'], 'Hồ sơ nguồn gốc đã thẩm định')]) + '''</div></div>
''' + ''.join(f'<div class="iu-u rise" style="--i:{i+4};top:{300+i*247}px"><h3>{h}</h3><p class="d">{d}</p><p class="o">{o}</p></div>' for i, (h, d, o) in enumerate([
  ('Nhà thiết kế', 'Tìm hiện vật, đọc hồ sơ, tải dữ liệu đúng phạm vi cho phép.', 'Đăng thiết kế đã thẩm định'),
  ('Đơn vị sản xuất', 'Tìm thiết kế đã thẩm định, gửi đề nghị hợp tác và cấp phép.', 'Làm sản phẩm có tem truy xuất')])) + '''
<div class="iu-b rise" style="--i:6"><p class="k" style="text-align:center">Trở lại đơn vị quản lý IP gốc</p><p style="transform:translate(205px, 0)">Phí bản quyền từ sản phẩm</p><p style="transform:translate(409px, 0)">Báo cáo đối soát định kỳ</p></div>''',
  'Trang này trả lời câu hỏi: sau khi số hoá, dữ liệu đi về đâu. Đọc từ trái sang phải. Kho dữ liệu gốc là điểm cuối của quy trình ở trang trước; bảo tàng chọn phần dữ liệu được đưa lên HIA IP Hub. Trên Hub, mỗi tệp ghi rõ phạm vi sử dụng và đi kèm hồ sơ nguồn gốc. Nhà thiết kế tìm hiện vật, đọc hồ sơ, tải dữ liệu trong phạm vi được cấp quyền, rồi đưa thiết kế đã thẩm định lên Hub. Đơn vị sản xuất tìm thiết kế ở đó, gửi đề nghị hợp tác và cấp phép, sau đó làm sản phẩm có tem truy xuất. Hàng dưới là phần quay về bảo tàng: duyệt mẫu, phí bản quyền, báo cáo đối soát. Ảnh giữa là giao diện bản demo. Nguyên tắc về quyền ở trang sau.', 'Giao diện IP Hub trong ảnh là bản demo')

# ---------- 19. Quyền ----------
QH = [('Tài liệu gốc', 'Hiện vật và hồ sơ gắn với hiện vật', 'Sở hữu toàn dân', 'Bảo tàng quản lý'),
  ('Dữ liệu số hoá', 'Ảnh chụp, file quét 3D nguyên bản', 'Đồng sở hữu', 'Bảo tàng là chủ quản'),
  ('Dữ liệu chuẩn hoá', 'Đã làm sạch, phân loại, bổ sung', 'Đồng sở hữu', 'Bảo tàng và HIA'),
  ('Dữ liệu sáng tạo', 'Thiết kế lấy cảm hứng từ dữ liệu gốc', 'Đơn vị thiết kế', 'Với phần tự sáng tạo')]
S('quyen', 'alt', 3, 'Quyền và dữ liệu', 'Quyền với dữ liệu <i>được phân định theo từng lớp</i>',
  '''<div class="qh-win rise" style="--i:2"><div class="qh-bar"><p>Bốn lớp dữ liệu</p><p class="r">Quyền sở hữu, quản lý</p></div>
<div class="qh-r">''' + ''.join(f'<div class="qh-t{" on" if i == 0 else ""}" data-qh="{i}"><div><h3>{h}</h3><p class="d">{d}</p></div><div class="w"><p class="o">{o}</p><p class="d">{m}</p></div></div>' for i, (h, d, o, m) in enumerate(QH)) + '''</div>
<p class="qh-out" data-qh-out="1">Quyền sở hữu và quản lý hiện vật không thay đổi trong suốt quá trình hợp tác.</p></div>
<div class="qh-l">''' + ''.join(f'<div class="qh-p rise" style="--i:{i+3}"><p class="n">{i+1}</p><div><h3>{h}</h3><p class="d">{d}</p></div></div>' for i, (h, d) in enumerate([
  ('Thống nhất danh mục trước khi khai thác', 'Biên bản đồng thuận ghi rõ từng hiện vật, loại dữ liệu, mục đích, phạm vi và thời hạn.'),
  ('Bảo tàng duyệt bên nhận dữ liệu', 'HIA chỉ chia sẻ dữ liệu khi có văn bản đồng ý, hoặc theo biên bản đồng thuận.'),
  ('Thẩm định trước khi công bố', 'Lãnh đạo bảo tàng làm Chủ tịch Hội đồng thẩm định nội dung lịch sử, văn hoá.'),
  ('HIA chi trả kinh phí xây dựng dữ liệu', 'Bảo tàng không phải hoàn trả kinh phí này. Doanh thu sản phẩm được đối soát hằng quý.')])) + '</div>',
  'Trang này trả lời câu hỏi bảo tàng thường đặt ra đầu tiên: dữ liệu số hoá thuộc về ai. Bảng bên trái chia dữ liệu thành bốn lớp. Tài liệu gốc thuộc sở hữu toàn dân, do bảo tàng quản lý, và không thay đổi khi hợp tác. Dữ liệu số hoá là ảnh và file 3D nguyên bản: hai bên đồng sở hữu, bảo tàng là chủ quản, HIA bàn giao đầy đủ và được giữ bản sao để phát triển sản phẩm trong danh mục đã thống nhất. Dữ liệu chuẩn hoá do hai bên đồng sở hữu; bảo tàng nhận bản sao để lưu trữ, nghiên cứu, quản lý. Dữ liệu sáng tạo thuộc đơn vị thiết kế, chỉ với phần do đơn vị đó sáng tạo. Bên phải là bốn nguyên tắc vận hành. Hai bên cùng thống nhất danh mục hiện vật trước khi khai thác. HIA không tự chuyển dữ liệu cho bên thứ ba. Đối tác thiết kế, sản xuất được nhận dữ liệu khi biên bản đồng thuận đã ghi rõ việc cho phép. Với các bên khác, HIA gửi hồ sơ đề nghị; bảo tàng trả lời bằng văn bản trong 10 ngày làm việc kể từ ngày nhận đủ hồ sơ, hết hạn mà chưa có văn bản thì coi là không đồng ý. Sản phẩm làm giống hiện vật phải có ít nhất một đặc điểm khác so với hiện vật, không dùng bản sao di vật, cổ vật, bảo vật quốc gia vì mục đích lợi nhuận. Đây là khung nguyên tắc đề xuất; điều khoản áp dụng theo thoả thuận ký với từng bảo tàng.', 'Khung nguyên tắc đề xuất, điều khoản cụ thể theo thoả thuận với từng bảo tàng', w=True)

# ---------- 17. Nguồn thu ----------
S('nguon-thu', '', 3, 'Nguồn thu của bảo tàng', 'Giá trị hiện vật <i>quay về nuôi hoạt động bảo tàng</i>',
  '''<div class="nt-calc rise" style="--i:2"><p class="k">Phí bản quyền bảo tàng nhận (ước tính)</p><p class="nt-big"><b data-nt="out" style="font-weight:600">62,5</b> <span>triệu đồng</span></p>
<div class="nt-row"><div class="nt-rh"><p>Giá bán một sản phẩm</p><p class="v" data-nt="pv">250.000 đ</p></div><div class="nt-tr" data-nt="p"><div class="t"></div><div class="f" style="width:142px"></div><div class="b" style="left:142px"></div></div></div>
<div class="nt-row"><div class="nt-rh"><p>Số lượng bán trong năm</p><p class="v" data-nt="qv">5.000 sản phẩm</p></div><div class="nt-tr" data-nt="q"><div class="t"></div><div class="f" style="width:155px"></div><div class="b" style="left:155px"></div></div></div>
<p class="nt-nt">Tính theo mức đề xuất 5% doanh thu thuần, giả định doanh thu thuần bằng giá bán nhân số lượng. Ví dụ minh hoạ, không phải cam kết doanh thu. Tỷ lệ chính thức chốt trong hợp đồng.</p></div>
<div class="nt-l">''' + ''.join(f'<div class="nt-i rise" style="--i:{i+3}"><div><h3>{h}</h3><p class="d">{d}</p></div><p class="m">{m}</p></div>' for i, (h, d, m) in enumerate([
  ('Phí bản quyền từ sản phẩm', 'Sản phẩm dùng hình ảnh hiện vật, gồm cả phần bảo chứng và thẩm định chuyên môn.', '5% doanh thu thuần (đề xuất)'),
  ('Vé và gói trải nghiệm', 'Phòng immersive, chương trình học đường, sự kiện riêng.', 'Theo phương án hợp tác'),
  ('Cửa hàng tại bảo tàng', 'Sản phẩm từ chính sưu tập, thêm kênh HIA Store.', 'Biên lợi nhuận bán lẻ, thoả thuận riêng'),
  ('Đối soát bằng tem truy xuất', 'Mỗi sản phẩm một mã QR/NFC. Bảo tàng xem số bán và phần được hưởng.', 'Báo cáo định kỳ')])) + '</div>',
  'Trải nghiệm tại chỗ tạo quan tâm, sản phẩm từ hiện vật biến quan tâm đó thành nguồn thu. Mức 5 phần trăm doanh thu thuần là mức đề xuất đã dùng thống nhất trong tài liệu gửi doanh nghiệp; để tham chiếu, IP bảo tàng tại Mỹ bình quân 6,11 phần trăm theo The Licensing Letter 2018, Bảo tàng Cố cung Đài Bắc 4 đến 10 phần trăm. Bảng tính là minh hoạ: 250 nghìn đồng nhân 5.000 sản phẩm nhân 5 phần trăm bằng 62,5 triệu đồng. Kéo hai thanh để thử con số khác.', w=True)

# ---------- 18. Phương án ----------
PA = [('A', 'Đặt hàng dịch vụ', 'Bảo tàng đặt hàng một hoặc nhiều dịch vụ. HIA thiết kế, sản xuất, lắp đặt và bàn giao.', 'Chi trả theo dự án', 'Thiết kế, sản xuất, bảo trì', 'Bảo tàng hưởng toàn bộ doanh thu vé'),
  ('B', 'Cùng khai thác', 'Hai bên cùng xây dựng một không gian trải nghiệm và chia doanh thu theo thoả thuận.', 'Mặt bằng, hiện vật, chuyên môn', 'Đầu tư nội dung, thiết bị, vận hành', 'Chia theo tỷ lệ trong hợp đồng'),
  ('C', 'Cấp quyền tư liệu', 'Bảo tàng mở một nhóm hiện vật trên HIA IP Hub để phát triển sản phẩm và nội dung.', 'Tư liệu, thẩm định', 'Nền tảng, kết nối, đối soát', '5% doanh thu thuần từ sản phẩm (đề xuất)')]
S('phuong-an', 'alt', 3, 'Phương án hợp tác', 'Ba phương án, <i>có thể kết hợp</i>',
  '''<div class="pa-q rise" style="--i:2"><p class="ht-lab">Ưu tiên của quý đơn vị:</p><p class="ht-w" data-pa="0">Đã có kinh phí dự án</p><p class="ht-w" data-pa="1">Có không gian, cần đối tác đầu tư</p><p class="ht-w" data-pa="2">Muốn khai thác tư liệu sẵn có</p></div>
<div class="pa3">''' + ''.join(f'<div class="pa rise" style="--i:{i+3}" data-pac="{i}"><p class="l">{l}</p><h3>{h}</h3><p class="d">{d}</p><div class="rs"><div class="r"><p>Bảo tàng</p><p>{b}</p></div><div class="r"><p>HIA</p><p>{c}</p></div><div class="r"><p>Doanh thu</p><p>{r}</p></div></div></div>' for i, (l, h, d, b, c, r) in enumerate(PA)) + '</div>',
  'Ba phương án. A dành cho đơn vị đã có kinh phí: đặt hàng dịch vụ, thủ tục theo quy định mua sắm. B dành cho đơn vị có không gian nhưng cần đối tác đầu tư; với bảo tàng công lập, việc dùng tài sản công để liên doanh, liên kết cần đề án được cấp có thẩm quyền phê duyệt (Luật Quản lý, sử dụng tài sản công), nên phải xác nhận với pháp chế và cơ quan chủ quản trước. C là cách bắt đầu nhẹ nhất: mở một nhóm tư liệu và nhận phí bản quyền. Ba phương án là khung để trao đổi, có thể kết hợp, ví dụ A và C.', 'Khung đề xuất. Hình thức hợp tác và lựa chọn đối tác do bảo tàng quyết định theo pháp luật hiện hành.')

# ---------- 19. Lời mời ----------
SLIDES.append(('loi-moi', f'''<section id="loi-moi" class="dark" lang="vi" data-transition="fade">
<div class="lm-spin"><img src="{{{{drum}}}}" alt="" data-alt="decorative"></div>
<div class="eyebrow rise"><div class="rule"></div><p class="kicker">Lời mời</p></div>
<h2 class="title rise" style="--i:1">Bắt đầu từ <i>một hiện vật</i></h2>
<p class="lede rise" style="--i:2">Quý bảo tàng chọn hiện vật, HIA cùng phác thảo trải nghiệm.</p>
<div class="lm-steps" style="top:396px">
<p class="lm-k rise" style="--i:3">Bước tiếp theo</p>
''' + ''.join(f'<div class="lm-st rise" style="--i:{i+4}"><p class="n">0{i+1}</p><div><h3>{h}</h3><p>{d}</p></div></div>' for i, (h, d) in enumerate([('Gặp và khảo sát', 'Tìm hiểu nhu cầu, xem không gian và sưu tập.'), ('Chọn phương án', 'Thống nhất phương án A, B, C và phạm vi thí điểm.'), ('Ký thoả thuận', 'Quyền tư liệu, kinh phí, trách nhiệm vận hành.'), ('Thí điểm', 'Ra mắt trải nghiệm đầu tiên, đánh giá rồi mở rộng.')])) + f'''
</div>
<div class="lm-card">
<div class="lm-cm"></div>
<p class="lm-h">Liên hệ</p>
<div class="lm-f"><p class="k">Người phụ trách</p><p class="v">Mrs. Phương Hoàng</p></div>
<div class="lm-f"><p class="k">Email</p><p class="v">congnghiepvanhoa@vtc.vn</p></div>
<div class="lm-f"><p class="k">Điện thoại</p><p class="v">0365720250</p></div>
<img src="{{{{logo-red}}}}" alt="Logo HIA">
</div>
<div class="sn" aria-label="Phần 3: {P3}"><p class="">1</p><p class="">2</p><p class="on">3</p></div>
{MK}
<div class="foot"><img src="{{{{logo-ivory}}}}" alt="Logo HIA"><p class="pg"></p></div>
<aside>Kết thúc bằng một đề nghị cụ thể và dễ nhận lời: mời bảo tàng chọn một hiện vật để HIA phác thảo trải nghiệm đầu tiên. Bốn bước tiếp theo: gặp và khảo sát, chọn phương án, ký thoả thuận, thí điểm. Cố gắng chốt lịch khảo sát ngay trong buổi trình bày.</aside>
</section>
'''))

# ---------- 20. Nguồn ----------
NG = [('Chính sách trong nước', 'QĐ 1956/QĐ-TTg (9/10/2026), mục 13, 14, 16. NQ 299/NQ-CP (29/9/2026), Điều 1 khoản 4đ. Luật 45/2024/QH15, Điều 74, 75, 77. 7% GDP: NQ 80-NQ/TW (7/1/2026), QĐ 2486/QĐ-TTg (14/11/2025).'),
  ('Case immersive', 'IBJ, Blooloop, IndyStar: THE LUME, 2021–2022. Musée d’Orsay; Paris Region, 5/2025: VR “Paris 1874”. teamLab, Guinness World Records, 7/2024: teamLab Planets.'),
  ('MU:DS, Cố Cung', 'MU:DS: Herald Business, Segye, 1/2026; Korea.net, 12/2026; Dong-A Ilbo, 10/2025. Cố Cung: Xinhua, 5/2018 và 2/2019; báo cáo Zhiyan, 2/2019.'),
  ('Thị trường Việt Nam', 'Cục Thống kê, 12/2026: khách quốc tế. BCG, dẫn trên CafeF, 10/2026: chi mua sắm. Khảo sát của HIA: Gen Z, giá quà lưu niệm.'),
  ('Mô hình immersive', 'Trung tâm Khai thác Di sản Văn hoá Nhật Bản, 8/2023. MNHN Paris. Bảo tàng Quốc gia Singapore. Việt Nam: Báo Văn hóa, 8/2026 (177 bảo tàng), 12/2026 (tour đêm); SGGP (giá vé).'),
  ('Phí bản quyền', 'Mức 5% là đề xuất của HIA. Tham chiếu: The Licensing Letter 2018, IP bảo tàng bình quân 6,11%; Bảo tàng Cố cung Đài Bắc 4–10%.'),
  ('Hiện vật', 'Trống Ngọc Lũ, đèn người quỳ: Bảo tàng Lịch sử Quốc gia. Diễn giải hoa văn trong tài liệu ở dạng giới thiệu, cần chuyên môn duyệt khi dùng chính thức.'),
  ('Hình ảnh', 'Không gian immersive là phối cảnh. Màn hình dịch vụ và bảng tính nguồn thu là minh hoạ.')]
S('nguon', '', 0, 'Phụ lục', 'Nguồn số liệu <i>và ghi chú</i>', '<div class="ng">' + ''.join(f'<div class="ng-r"><p class="k">{k}</p><p class="v">{v}</p></div>' for k, v in NG) + '</div>', 'Trang phụ lục, chỉ mở khi được hỏi về nguồn. Phần lớn số liệu ở trang 8, 9 và 16 lấy qua trích đoạn báo chí, nên mở lại nguồn gốc trước khi in ấn.')

# thứ tự trang theo bản người dùng đã xếp trong Slides
ORDER = 'cover muc-luc gioi-thieu vong-gia-tri chuoi-gia-tri doi-tuong co-hoi so-sanh kinh-nghiem thach-thuc giai-phap quy-trinh ip-hub quyen nguon-thu kha-thi cham-hien-vat dich-vu hanh-trinh phong-immersive trien-khai phuong-an loi-moi nguon'.split()
assert sorted(ORDER) == sorted(i for i, _ in SLIDES)
SLIDES.sort(key=lambda x: ORDER.index(x[0]))
SECTIONS = {'s1': {'description': P1, 'start': 'cover'}, 's2': {'description': P2, 'start': 'doi-tuong'}, 's3': {'description': P3, 'start': 'giai-phap'}}
