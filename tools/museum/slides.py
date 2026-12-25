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
<div class="ml-on rise" style="--i:4"><div class="ml-row on" data-go="giai-phap"><p class="n">03</p><p class="t">{P3}</p><p class="r">Trang 11–22</p></div>
<div class="ml-sub" data-go="quy-trinh"><p class="t">Số hoá &amp; khai thác hiện vật</p><p class="r">Trang 12–15</p></div>
<div class="ml-sub" data-go="dich-vu"><p class="t">Trải nghiệm immersive</p><p class="r">Trang 16–19</p></div></div>
</div>
{MK}
<div class="foot"><img src="{{{{logo-red}}}}" alt="Logo HIA"><p class="pg"></p></div>
<aside>Tài liệu có ba phần. Một, giới thiệu HIA. Hai, cơ hội và thách thức của bảo tàng khi đổi mới trải nghiệm. Ba, phần chính: giải pháp của HIA, gồm hai mảng. Mảng thứ nhất là số hoá và khai thác hiện vật: quy trình, IP Hub, quyền của bảo tàng và nguồn thu. Mảng thứ hai là trải nghiệm immersive: dịch vụ, các mô hình khả thi, hành trình tham quan và không gian immersive. Phần này khép lại bằng phương án hợp tác và lời mời. Trang cuối là nguồn số liệu.</aside>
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
  + '<div class="im-g me rise" style="--i:6;min-width:0;width:821px;height:219px;box-sizing:border-box"><h3>Nguồn thu mới cho thiết chế văn hoá</h3><p>Tour đêm 3D mapping ở Bảo tàng Chứng tích Chiến tranh: vé <b>150.000 đ</b>, vé tham quan thường <b>40.000 đ</b>. <b>853 vé</b> được đặt trong 1,5 ngày đầu mở bán.</p></div></div>',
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
S('giai-phap', 'alt', 3, 'Giải pháp', '05 giải pháp của HIA&nbsp;',
  '<div class="g5" style="top:300px;width:1580px">' + ''.join(f'<div class="g5-row rise" style="--i:{i+2};padding:16px 0 17px"><p class="n">0{i+1}</p><div class="g5-h"><h3>{h}</h3></div><p class="g5-d">{d}</p></div>' for i, (h, d) in enumerate(GP[k] for k in (1, 2, 4, 0, 3))) + '</div>',
  'Năm giải pháp. Ba giải pháp đầu thuộc mảng số hoá và khai thác hiện vật, được trình bày ở các trang ngay sau đây. Giải pháp 4 là trọng tâm của lời mời này, trình bày kỹ ở mảng trải nghiệm immersive, từ trang 16. Giải pháp 5 bảo đảm trải nghiệm vận hành bền sau khi bàn giao.')

# ---------- 11. Dịch vụ ----------
PHONG = 'https://claude.ai/artifact/AEEQ1r3WyFFMorQZnGFByS'  # tools/museum/phong-canh.html, nhúng trong trang
DV = [('Phòng chiếu immersive', 'Tường, sàn, âm thanh dựng lại bối cảnh.'),
  ('AR tại hiện vật', 'Xem phần đã mất, cách dùng trước tủ kính.'),
  ('Triển lãm số trên web', 'Xoay hiện vật 3D, xem trưng bày từ xa.'),
  ('Bàn chạm khám phá sưu tập', 'Phóng to hoa văn, tra cứu theo chủ đề.'),
  ('Thẻ chạm kể chuyện NFC/QR', 'Đa ngữ, không cần cài ứng dụng.'),
  ('Trò chơi giáo dục', 'Nhiệm vụ theo tuổi, gắn với giờ học.')]
di = lambda i: f'<div class="dv-i{" on" if i == 0 else ""}" data-dv="{i}"><p class="n">{i+1}</p><div><h3>{DV[i][0]}</h3><p class="d">{DV[i][1]}</p></div></div>'
S('dich-vu', 'alt', 3, 'Dịch vụ dành cho bảo tàng', '@@',
  f'''<div class="dv-l rise" style="--i:2"><p class="dv-g">Trải nghiệm immersive</p>{di(0)}{di(1)}{di(2)}<p class="dv-g b">Truyền thông tương tác</p>{di(3)}{di(4)}{di(5)}</div>
<div class="dv-r rise" style="--i:4;top:148px;left:792px" data-artifact="{PHONG}" data-live><img class="dv-room" src="{{{{room}}}}" alt="Phối cảnh phòng chiếu immersive với hoa văn trống đồng trên tường cong"><p class="dv-k"><a href="{PHONG}">Phối cảnh minh hoạ phòng chiếu immersive</a></p><p class="dv-v">Bước vào không gian hoa văn chuyển động theo mạch chuyện, có âm thanh và ánh sáng.</p></div>''',
  'Đây là danh mục dịch vụ HIA cung cấp, chia hai nhóm. Nhóm immersive đưa khách vào bên trong câu chuyện: phòng chiếu, AR, triển lãm số. Nhóm truyền thông tương tác để khách chủ động khám phá: bàn chạm, thẻ chạm NFC/QR, trò chơi học đường. Khung bên phải bấm thử được ngay trên trang: di chuột để rọi sáng hoa văn, bấm vào tường để hoa văn lan ra, chọn một trong ba tông màu trình chiếu. Các số ở góc trên chuyển sang mô phỏng của dịch vụ tương ứng, riêng triển lãm số không có mô phỏng; số 6 có trò ghép hoa văn trống đồng. Hình ảnh là phối cảnh và mô phỏng, chưa phải công trình đã lắp đặt.', w=True)

SLIDES[-1] = (SLIDES[-1][0], SLIDES[-1][1].replace('<h2 class="title w rise" style="--i:1">@@</h2>\n', ''))
assert '@@' not in SLIDES[-1][1]

# ---------- 12. Hành trình ----------
HT = [('Trước chuyến đi', 'Xem trước ba hiện vật tiêu biểu trên triển lãm số, chọn ngôn ngữ và lộ trình.'), ('Đón khách', 'Nhận thẻ chạm bằng ngôn ngữ đã chọn. Bản đồ gợi ý lộ trình theo thời gian của khách.'), ('Tại hiện vật', 'Chạm thẻ để nghe chuyện. AR cho thấy hiện vật khi còn nguyên vẹn.'),
  ('Phòng immersive', 'Hiểu bối cảnh lịch sử qua hình ảnh và âm thanh, không phụ thuộc rào cản ngôn ngữ.'), ('Cửa hàng', 'Chọn sản phẩm làm từ hiện vật vừa xem, quét tem để biết nguồn gốc.'), ('Sau chuyến đi', 'Xem lại hiện vật đã lưu, chia sẻ, mua thêm trên HIA Store.')]
S('hanh-trinh', '', 3, 'Demo Một hành trình tham quan', 'Trải nghiệm nối liền <i>từ trước đến sau chuyến thăm</i>',
  '''<div class="ht-who rise" style="--i:2"><p class="ht-lab">Xem theo nhóm khách:</p><p class="ht-w on" data-ht="0">Khách quốc tế</p><p class="ht-w" data-ht="1">Đoàn học sinh</p><p class="ht-w" data-ht="2">Gia đình có trẻ nhỏ</p></div>
<div class="ht-ln"></div>
<div class="ht6">''' + ''.join(f'<div class="ht-c{" on" if i in (2, 3) else ""} rise" style="--i:{i+3}"><p class="ht-dot">{i+1}</p><h3>{h}</h3><p class="d">{d}</p></div>' for i, (h, d) in enumerate(HT)) + '''</div>
<div class="ht-get rise" style="--i:9"><p class="k">Bảo tàng nhận được</p><p class="v" data-ht-get="1">Số liệu tổng hợp, không định danh: hiện vật được chạm nhiều, thời lượng tại từng điểm, ngôn ngữ sử dụng. Đây là căn cứ để điều chỉnh trưng bày và báo cáo hiệu quả.</p></div>''',
  'Các dịch vụ có giá trị nhất khi nối thành một hành trình. Trang này đi theo khách quốc tế từ trước chuyến đi đến sau khi về nhà. Trong bản tương tác, đổi nhóm khách để xem cùng sáu điểm chạm nhưng nội dung khác cho đoàn học sinh và gia đình. Dữ liệu chỉ thu ở dạng tổng hợp, không định danh; cách thu cụ thể do hai bên thống nhất theo quy định về bảo vệ dữ liệu cá nhân.', w=True)

# ---------- 14. Mô hình khả thi ----------
KT = [('Bước một', 'Showcase BST/hiện vật đặc sắc', 'Bản 3D, bàn chạm, không đụng đến hiện vật gốc.', 'Bảo tàng Nghệ thuật Cleveland, Mỹ', '76%', 'khách nói phòng ArtLens giúp chuyến thăm hay hơn', 'Khách khám phá hiện vật trên màn hình tương tác ở phòng ArtLens'),
  ('Bước hai', 'Tour đêm 3D mapping', 'Dùng không gian, kiến trúc sẵn có. Hạng vé riêng.', 'Bảo tàng Chứng tích Chiến tranh, TP.HCM', '853 vé', 'được đặt trong 1,5 ngày đầu mở bán, giá 150.000 đ', 'Mặt trước Bảo tàng Chứng tích Chiến tranh'),
  ('Bước ba', 'Trò chơi tương tác', 'Nhiệm vụ, giải đố theo hiện vật, chơi trên điện thoại.', 'Bảo tàng Khảo cổ học Quốc gia Napoli, Ý', 'Gần 5 triệu', 'lượt tải Father and Son, game do bảo tàng phát hành', 'Sảnh Meridiana của Bảo tàng Khảo cổ Napoli'),
  ('Dài hạn', 'Phòng immersive cố định', 'Đầu tư khi thí điểm đã có số liệu về khách.', 'Bảo tàng Quốc gia Hàn Quốc, Seoul', 'Hơn 800.000', 'lượt khách sau hai năm mở phòng chiếu số', 'Tháp đá Gyeongcheonsa trong Bảo tàng Quốc gia Hàn Quốc')]
S('kha-thi', 'dark', 3, 'Khả thi tại Việt Nam', 'Mô hình trải nghiệm tương tác theo từng giai đoạn',
  '<div class="kt4">' + ''.join(f'<div class="kt rise" style="--i:{i+2}"><img src="{{{{kt{i+1}}}}}" alt="{al}"><div class="kt-t"><p class="b">{b}</p><h3>{h}</h3><p class="d">{d}</p><div class="rf"><p class="pl">{pl}</p><p class="num">{n}</p><p class="s">{x}</p></div></div></div>' for i, (b, h, d, pl, n, x, al) in enumerate(KT)) + '</div>',
  'Bốn mô hình xếp theo thứ tự nên làm, quy mô và mức đầu tư tăng dần từ trái sang phải. Mỗi bước có một bảo tàng đang làm tương tự; không phải dự án của HIA. Cleveland: khảo sát của bảo tàng, 11/2017 đến 1/2018, công bố 5/2019; 76% tính trên khách có vào phòng ArtLens. Chứng tích Chiến tranh: 853 vé đặt trong gần 1,5 ngày đầu, từ 1/12/2026, theo Báo Văn hóa; 150.000 đồng là giá vé người lớn. Napoli: lượt tải, không phải lượt khách; người chơi mở thêm nội dung khi có mặt tại bảo tàng. Hàn Quốc: phòng chiếu số mở 5/2020, vượt 800.000 lượt khách vào 7/2022 theo Newsis, chưa tìm thấy số mới hơn. Ảnh chụp không gian bảo tàng; ảnh bước hai và bước bốn không phải ảnh tour đêm hay phòng chiếu. Thứ tự ưu tiên là đánh giá sơ bộ, cần khảo sát từng bảo tàng.',
  )
SLIDES[-1] = (SLIDES[-1][0], SLIDES[-1][1].replace('<div class="eyebrow rise"><div class="rule"></div><p class="kicker">Khả thi tại Việt Nam</p></div>\n', '').replace('style="--i:1">Mô hình', 'style="--i:1;translate:0 -1px">Mô hình'))

# ---------- 14. Phòng immersive ----------
PI = [('Tường chiếu cong', 'Hoa văn chuyển động theo kịch bản bảo tàng đã duyệt.', 330, 520), ('Điểm tương tác', 'Khách đứng đúng vị trí, lớp hoa văn trước mặt được kể.', 560, 790), ('Góc nghệ nhân', 'Trình diễn nghề, workshop theo lịch.', 1130, 560), ('Kệ sản phẩm từ hiện vật', 'Chạm NFC để nghe chuyện, quét tem để xem nguồn gốc.', 1010, 790)]
SLIDES.append(('phong-immersive', f'''<section id="phong-immersive" class="night" lang="vi" data-transition="fade">
<img class="pi-pic fade" src="{{{{room}}}}" alt="Phối cảnh không gian immersive tại bảo tàng: tường chiếu hoa văn trống đồng, bàn nghệ nhân và kệ sản phẩm">
<div class="pi-sh"></div><div class="pi-top"></div>
<div style="position:relative"><div class="eyebrow rise"><div class="rule"></div><p class="kicker">demo không gian immersive</p></div>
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
  'Quy trình ba giai đoạn, đọc từ trái sang phải, hết hàng thì theo đường nối xuống hàng dưới. Chọn lọc: từ thoả thuận hợp tác đến danh sách cần số hoá. Chuẩn bị: từ yêu cầu kỹ thuật đến khi đơn vị quản lý di sản duyệt và hiện vật sẵn sàng. Số hoá: từ tiếp nhận hiện vật đến kho dữ liệu gốc. Bảo tàng rà soát, duyệt kế hoạch, nghiệm thu và ký số hồ sơ. Trong bản tương tác, bấm tên từng bên để làm nổi phần việc của bên đó. Đây là quy trình chi tiết cho phần chọn hiện vật và số hoá.')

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
QH = [('Tài liệu gốc', 'Hiện vật và hồ sơ gắn với hiện vật', 'Sở hữu toàn dân'),
  ('Dữ liệu số hoá', 'Ảnh chụp, file quét 3D nguyên bản', 'Đồng sở hữu'),
  ('Dữ liệu chuẩn hoá', 'Đã làm sạch, phân loại, bổ sung', 'Đồng sở hữu'),
  ('Dữ liệu sáng tạo', 'Thiết kế lấy cảm hứng từ dữ liệu gốc', 'Đơn vị thiết kế')]
S('quyen', 'alt', 3, 'Quyền và dữ liệu', 'Quyền của mỗi bên đối với từng lớp dữ liệu',
  '''<div class="qh-win rise" style="--i:2"><div class="qh-bar"><p>Bốn lớp dữ liệu</p><p class="r">Quyền sở hữu</p></div>
<div class="qh-r">''' + ''.join(f'<div class="qh-t{" on" if i == 0 else ""}" data-qh="{i}"><h3>{h}</h3><p class="d">{d}</p><p class="o">{o}</p></div>' for i, (h, d, o) in enumerate(QH)) + '''</div>
<p class="qh-out" data-qh-out="1">Quyền sở hữu và quản lý hiện vật không thay đổi trong suốt quá trình hợp tác.</p></div>
<div class="qh-l">''' + ''.join(f'<div class="qh-p rise" style="--i:{i+3}"><p class="n">{i+1}</p><div><h3>{h}</h3><p class="d">{d}</p></div></div>' for i, (h, d) in enumerate([
  ('Thống nhất danh mục trước khi khai thác', 'Biên bản đồng thuận ghi rõ từng hiện vật, loại dữ liệu, mục đích, phạm vi và thời hạn.'),
  ('HIA chi trả kinh phí xây dựng dữ liệu', 'Bảo tàng không phải hoàn trả kinh phí này. Doanh thu sản phẩm được đối soát hằng quý.')])) + '</div>',
  'Trang này trả lời câu hỏi bảo tàng thường đặt ra đầu tiên: dữ liệu số hoá thuộc về ai. Bảng chia dữ liệu thành bốn lớp. Tài liệu gốc thuộc sở hữu toàn dân, do bảo tàng quản lý, và không thay đổi khi hợp tác. Dữ liệu số hoá là ảnh và file 3D nguyên bản: hai bên đồng sở hữu, bảo tàng là chủ quản, HIA bàn giao đầy đủ và được giữ bản sao để phát triển sản phẩm trong danh mục đã thống nhất. Dữ liệu chuẩn hoá do hai bên đồng sở hữu; bảo tàng nhận bản sao để lưu trữ, nghiên cứu, quản lý. Dữ liệu sáng tạo thuộc đơn vị thiết kế, chỉ với phần do đơn vị đó sáng tạo. Bên dưới là hai nguyên tắc vận hành. Hai bên cùng thống nhất danh mục hiện vật trước khi khai thác. HIA không tự chuyển dữ liệu cho bên thứ ba. Đối tác thiết kế, sản xuất được nhận dữ liệu khi biên bản đồng thuận đã ghi rõ việc cho phép. Với các bên khác, HIA gửi hồ sơ đề nghị; bảo tàng trả lời bằng văn bản trong 10 ngày làm việc kể từ ngày nhận đủ hồ sơ, hết hạn mà chưa có văn bản thì coi là không đồng ý. Sản phẩm làm giống hiện vật phải có ít nhất một đặc điểm khác so với hiện vật, không dùng bản sao di vật, cổ vật, bảo vật quốc gia vì mục đích lợi nhuận. Đây là khung nguyên tắc đề xuất; điều khoản áp dụng theo thoả thuận ký với từng bảo tàng.', 'Khung nguyên tắc đề xuất, điều khoản cụ thể theo thoả thuận với từng bảo tàng', w=True)

# ---------- 15. HIA Store ----------
HS = [('cot', 'Tiết kiệm chi phí', 'Không phải tự xây và vận hành một website bán hàng riêng.'),
  ('bang', 'Sẵn công cụ', 'Có gian hàng, giỏ hàng, trang sản phẩm kèm câu chuyện hiện vật.'),
  ('duyet', 'Đối soát minh bạch', 'Mỗi sản phẩm một mã QR/NFC, báo cáo doanh thu hằng quý.')]
S('hia-store', '', 3, 'HIA Store', 'Nền tảng shop online tích hợp cho Bảo tàng&nbsp;',
  '''<div class="hs-w rise" style="--i:2"><div class="hs-bar"><div></div><div></div><div></div><p>HIA Store: nền tảng merch di sản</p></div><div class="hs-im"><img src="{{store2}}" alt="Trang chủ HIA Store, bản demo"></div></div>
<div class="hs-l">''' + ''.join(f'<div class="hs-p rise" style="--i:{i+3}"><div class="ic">{ihi(IC[k], "#F7F3EA")}</div><div><h3>{h}</h3><p class="d">{d}</p></div></div>' for i, (k, h, d) in enumerate(HS)) + '</div>',
  'Trang này dành cho bảo tàng chưa có kênh bán hàng trực tuyến. Thay vì tự xây website, bảo tàng đưa sản phẩm lên HIA Store, nền tảng bán sản phẩm di sản của HIA. Ba lợi ích: tiết kiệm chi phí, dùng ngay công cụ có sẵn, đối soát minh bạch qua mã trên từng sản phẩm và báo cáo hằng quý. Ảnh là giao diện bản demo. Nếu được hỏi về phí mở gian hàng hoặc tỷ lệ chia, trả lời rằng hai bên thống nhất trong hợp đồng.')

# ---------- 17. Nguồn thu ----------
TINHVE = 'https://claude.ai/artifact/GZCQgjy5qS4QQWf4siegMp'  # tools/museum/tinh-ve.html, nhúng trong trang
S('nguon-thu', '', 3, 'Bài toán kinh tế', '@@',
  '''<h3 class="nt-h rise" style="--i:1;left:128px">Sản phẩm từ hiện vật</h3><h3 class="nt-h rise" style="--i:2;left:928px">Trải nghiệm tương tác</h3>
<div class="nt-calc rise" style="--i:2"><p class="k">Phí bản quyền bảo tàng nhận (ước tính)</p><p class="nt-big"><b data-nt="out" style="font-weight:600">62,5</b> <span>triệu đồng</span></p>
<div class="nt-row"><div class="nt-rh"><p>Giá bán một sản phẩm</p><p class="v" data-nt="pv">250.000 đ</p></div><div class="nt-tr" data-nt="p"><div class="t"></div><div class="f" style="width:142px"></div><div class="b" style="left:142px"></div></div></div>
<div class="nt-row"><div class="nt-rh"><p>Số lượng bán trong năm</p><p class="v" data-nt="qv">5.000 sản phẩm</p></div><div class="nt-tr" data-nt="q"><div class="t"></div><div class="f" style="width:155px"></div><div class="b" style="left:155px"></div></div></div>
<p class="nt-nt">Tính theo mức đề xuất 5% doanh thu thuần, giả định doanh thu thuần bằng giá bán nhân số lượng. Ví dụ minh hoạ, không phải cam kết doanh thu. Tỷ lệ chính thức chốt trong hợp đồng.</p></div>
<div class="nt-ve rise" style="--i:3" data-artifact="@@VE" data-live><p class="k"><a href="@@VE">Quý đơn vị nhận 50% lợi nhuận (giả định)</a></p><p class="nt-big">600 <span>triệu đồng</span></p>
<div class="nt-rh"><p>Giá vé một lượt</p><p class="v">150.000 đ</p></div>
<div class="nt-rh"><p>Lượt khách trong năm</p><p class="v">20.000 lượt</p></div>
<div class="nt-rh"><p>Doanh thu vé</p><p class="v">3 tỷ đồng</p></div>
<div class="nt-rh"><p>Chi phí nội dung, thiết bị, vận hành</p><p class="v">60% doanh thu</p></div>
<div class="nt-rh"><p>Lợi nhuận chia đôi</p><p class="v">1,2 tỷ đồng</p></div>
<p class="nt-nt">Lợi nhuận là doanh thu trừ hết các chi phí. Tỷ lệ chia sẻ 50/50, lượt khách và mức chi phí là giả định. Giá vé tham chiếu tour đêm ở Bảo tàng Chứng tích Chiến tranh.</p></div>
<p class="nt-b rise" style="--i:4;left:128px"><b>Cửa hàng tại bảo tàng:</b> lợi nhuận bán lẻ, thoả thuận riêng</p>
<p class="nt-b rise" style="--i:5;left:928px"><b>Đối soát:</b> mỗi sản phẩm một mã QR/NFC, báo cáo định kỳ</p>'''.replace('@@VE', TINHVE),
  'Trải nghiệm tại chỗ tạo quan tâm, sản phẩm từ hiện vật biến quan tâm đó thành nguồn thu. Mức 5 phần trăm doanh thu thuần là mức đề xuất đã dùng thống nhất trong tài liệu gửi doanh nghiệp; để tham chiếu, IP bảo tàng tại Mỹ bình quân 6,11 phần trăm theo The Licensing Letter 2018, Bảo tàng Cố cung Đài Bắc 4 đến 10 phần trăm. Bảng tính bên trái là minh hoạ: 250 nghìn đồng nhân 5.000 sản phẩm nhân 5 phần trăm bằng 62,5 triệu đồng. Bảng bên phải là kịch bản giả định khi hai bên cùng khai thác và chia đều lợi nhuận 50/50: vé 150 nghìn đồng nhân 20.000 lượt bằng 3 tỷ đồng; trừ chi phí nội dung, thiết bị, vận hành 60 phần trăm là 1,8 tỷ đồng, còn lợi nhuận 1,2 tỷ đồng; mỗi bên nhận 600 triệu đồng. Căn cứ giá vé: tour đêm của Bảo tàng Chứng tích Chiến tranh, 150 nghìn đồng một vé, 853 vé đặt trong 1,5 ngày đầu mở bán. Đợt mở bán đầu không đại diện cho cả năm, nên 20.000 lượt chỉ là con số để thử, tương đương khoảng 55 khách mỗi ngày. Mức chi phí 60 phần trăm cũng để thử, chưa có báo giá; cần thay bằng dự toán của từng dự án. Hai bên cần thống nhất trong hợp đồng khoản nào được tính là chi phí và cách kiểm tra sổ sách. Nếu bảo tàng tự đầu tư và đặt hàng dịch vụ, bảo tàng hưởng toàn bộ doanh thu vé. Với bảo tàng công lập, chia lợi nhuận trên tài sản công cần đề án được phê duyệt. Kéo các thanh để thử con số khác.', w=True)
SLIDES[-1] = (SLIDES[-1][0], SLIDES[-1][1].replace('<h2 class="title w rise" style="--i:1">@@</h2>\n', '').replace('<div class="foot">', '<div class="foot" style="bottom:auto;top:952px;left:50%;transform:translateX(-50%)">'))

# ---------- 18. Phương án ----------
import math
def pa_fig():
    """Ba hình cho ba phương án: hiện vật thành dữ liệu, không gian immersive, hai thứ ghép lại."""
    arc = lambda r: f'M266 {140-r} A{r} {r} 0 0 1 266 {140+r}'
    pt = lambda r, d: f'{266+r*math.sin(math.radians(d)):.1f} {140-r*math.cos(math.radians(d)):.1f}'
    ring = ' '.join(map(arc, (118, 98, 76, 52))); ray = ' '.join(f'M{pt(52, d)} L{pt(118, d)}' for d in range(15, 180, 15))
    star = 'M266 92 ' + ' '.join(f'L{pt(20 if i % 2 else 48, i*180/14)}' for i in range(1, 15))
    dots = ''.join(f'<circle cx="{pt(r, d).split()[0]}" cy="{pt(r, d).split()[1]}" r="4"/>' for r, d in ((118, 30), (118, 75), (98, 120), (76, 45), (76, 150), (118, 135), (98, 60)))
    A = f'<div class="pa-f"><div class="pa-h"><img src="{{{{drum}}}}" alt="Mặt trống đồng, nửa trái là ảnh hiện vật"></div><svg width="533" height="280" viewBox="0 0 533 280" data-alt="Nửa phải mặt trống chuyển thành lưới dữ liệu 3D khi quét"><g fill="none" stroke="#E8BC42" stroke-width="2"><path d="{ring}"/><path d="{ray}" stroke-opacity="0.6"/><path d="{star}"/></g><g fill="#F3D27A">{dots}</g><path d="M266 6 V274" stroke="#F3D27A" stroke-width="4"/><path d="M112 44 V14 H142 M390 14 H420 V44 M420 236 V266 H390 M142 266 H112 V236" fill="none" stroke="#F7F3EA" stroke-width="4"/></svg></div>'
    B = '<div class="pa-f"><img class="pa-r" src="{{room}}" alt="Phối cảnh phòng chiếu immersive với hoa văn trống đồng trên tường cong"></div>'
    C = '<div class="pa-f"><div class="pa-c" style="left:86px"><img src="{{drum}}" alt="Hiện vật đã số hoá"></div><div class="pa-c" style="left:237px"><img class="pa-m" src="{{room}}" alt="Không gian trải nghiệm"></div></div>'
    return A, B, C
def ic(k): return f'<svg width="52" height="52" viewBox="0 0 96 96" data-alt="decorative"><g fill="none" stroke="#591B0E" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</g></svg>'
PA = [('A', 'Số hoá di sản', 'Bảo tàng đặt hàng một hoặc nhiều dịch vụ. HIA thiết kế, sản xuất, lắp đặt và bàn giao.', 'Tư liệu, thẩm định', 'Nền tảng, kết nối, đối soát'),
  ('B', 'Trải nghiệm tương tác', 'Hai bên cùng xây dựng một không gian trải nghiệm và chia doanh thu theo thoả thuận.', 'Mặt bằng, hiện vật, chuyên môn', 'Đầu tư nội dung, thiết bị, vận hành'),
  ('C', 'Kết hợp cả hai', 'Bảo tàng mở một nhóm hiện vật trên HIA IP Hub để phát triển sản phẩm và nội dung.', '', '')]
PAC = f'<div class="pa-s"><div class="pa-k">{ic("quet")}<p>Số hoá di sản</p></div><p class="pa-p">+</p><div class="pa-k">{ic("nt")}<p>Trải nghiệm tương tác</p></div></div>'
PAF = pa_fig()
S('phuong-an', 'alt', 3, 'Phương án hợp tác', '@@',
  '<div class="pa3">' + ''.join(f'<div class="pa rise" style="--i:{i+3}" data-pac="{i}">{PAF[i]}<p class="l">{l}</p><h3>{h}</h3><p class="d">{d}</p>' + (f'<div class="rs"><div class="r"><p>Quý đơn vị</p><p>{b}</p></div><div class="r"><p>HIA</p><p>{c}</p></div></div>' if b else PAC) + '</div>' for i, (l, h, d, b, c) in enumerate(PA)) + '</div>',
  'Ba phương án. A dành cho đơn vị đã có kinh phí: đặt hàng dịch vụ, thủ tục theo quy định mua sắm. B dành cho đơn vị có không gian nhưng cần đối tác đầu tư; với bảo tàng công lập, việc dùng tài sản công để liên doanh, liên kết cần đề án được cấp có thẩm quyền phê duyệt (Luật Quản lý, sử dụng tài sản công), nên phải xác nhận với pháp chế và cơ quan chủ quản trước. C là cách bắt đầu nhẹ nhất: mở một nhóm tư liệu và nhận phí bản quyền. Ba phương án là khung để trao đổi, có thể kết hợp, ví dụ A và C.')
SLIDES[-1] = (SLIDES[-1][0], SLIDES[-1][1].replace('<h2 class="title rise" style="--i:1">@@</h2>\n', ''))

# ---------- 19. Lời mời ----------
LM_FR = '<path d="M24 54 V24 H54 M336 24 H366 V54 M366 182 V212 H336 M54 212 H24 V182" fill="none" stroke="#F7F3EA" stroke-width="4"/>'
LM_SV = lambda alt, x: f'<svg width="390" height="236" viewBox="0 0 390 236" data-alt="{alt}">{x}</svg>'
LM_F = ['<img src="{{lamp}}" style="position:absolute;left:0;top:-36px;height:676px" alt="Hiện vật được khảo sát trong sưu tập">' + LM_SV('decorative', LM_FR),
  '<div class="lm-abc"><p>A</p><p class="o">B</p><p>C</p></div>',
  LM_SV('Bản thoả thuận có hai chữ ký', '<path d="M112 22 H248 L278 52 V236 H112 Z" fill="#F7F3EA"/><path d="M248 22 V52 H278 Z" fill="#D9C9A3"/><path d="M136 62 H222 M136 86 H254 M136 108 H254 M136 130 H226" stroke="#C9B78E" stroke-width="6" stroke-linecap="round"/><path d="M134 190 C142 164 152 166 148 186 C145 202 158 176 166 180 C172 184 168 194 180 184" fill="none" stroke="#9B2D12" stroke-width="4" stroke-linecap="round"/><path d="M208 188 C214 166 228 166 220 188 C216 200 232 172 238 182 C242 192 248 184 256 180" fill="none" stroke="#C98A1F" stroke-width="4" stroke-linecap="round"/><path d="M132 206 H184 M206 206 H258" stroke="#591B0E" stroke-width="2"/>'),
  '<img src="{{room}}" style="width:640px;max-width:none;object-fit:cover;object-position:0 40%" alt="Khách tham quan trong phòng chiếu immersive">']
LM = [('Khảo sát', 'Tìm hiểu nhu cầu, xem không gian và sưu tập.'), ('Chọn phương án', 'Thống nhất phương án A, B, C và phạm vi thí điểm.'), ('Ký thoả thuận', 'Quyền tư liệu, kinh phí, trách nhiệm vận hành.'), ('Thí điểm', 'Ra mắt trải nghiệm đầu tiên, đánh giá rồi mở rộng.')]
SLIDES.append(('loi-moi', '''<section id="loi-moi" class="dark" lang="vi" data-transition="fade">
<div class="lm-spin"><img src="{{drum}}" alt="" data-alt="decorative"></div>
<div class="eyebrow rise"><div class="rule"></div><p class="kicker">Lời mời</p></div>
<p class="lm-k rise" style="--i:2;position:absolute;left:128px;top:196px">Bước tiếp theo</p>
<div class="lm-g">''' + ''.join(f'<div class="lm-b rise" style="--i:{i+3}"><div class="lm-i">{LM_F[i]}</div><p class="n">0{i+1}</p><h3>{h}</h3><p class="d">{d}</p></div>' for i, (h, d) in enumerate(LM)) + f'''</div>
<div class="lm-c rise" style="--i:8">
<img src="{{{{logo-red}}}}" alt="Logo HIA">
<div class="lm-f"><p class="k">Người phụ trách</p><p class="v">Mrs. Phương Hoàng</p></div>
<div class="lm-f"><p class="k">Email</p><p class="v">congnghiepvanhoa@vtc.vn</p></div>
<div class="lm-f"><p class="k">Điện thoại</p><p class="v">0365720250</p></div>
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
  ('Mô hình immersive', 'Bảo tàng Nghệ thuật Cleveland, 5/2019. Euronews, 10/2022: game Father and Son. Newsis, 7/2022: phòng chiếu số Hàn Quốc. Việt Nam: Báo Văn hóa, 8/2026 (177 bảo tàng), 12/2026 (tour đêm); SGGP (giá vé).'),
  ('Phí bản quyền', 'Mức 5% là đề xuất của HIA. Tham chiếu: The Licensing Letter 2018, IP bảo tàng bình quân 6,11%; Bảo tàng Cố cung Đài Bắc 4–10%.'),
  ('Hiện vật', 'Trống Ngọc Lũ, đèn người quỳ: Bảo tàng Lịch sử Quốc gia. Diễn giải hoa văn trong tài liệu ở dạng giới thiệu, cần chuyên môn duyệt khi dùng chính thức.'),
  ('Hình ảnh', 'Phối cảnh, màn hình, bảng tính là minh hoạ. Trang 17 (Wikimedia Commons, đã cắt): Cleveland Museum of Art, CC BY 4.0; Prenn, CC BY-SA 3.0; Lalupa, CC BY-SA 4.0; Richard Mortel, CC BY 2.0.')]
S('nguon', '', 0, 'Phụ lục', 'Nguồn số liệu <i>và ghi chú</i>', '<div class="ng">' + ''.join(f'<div class="ng-r"><p class="k">{k}</p><p class="v">{v}</p></div>' for k, v in NG) + '</div>', 'Trang phụ lục, chỉ mở khi được hỏi về nguồn. Phần lớn số liệu ở trang 8, 9 và 17 lấy qua trích đoạn báo chí, nên mở lại nguồn gốc trước khi in ấn.')

# thứ tự trang theo bản người dùng đã xếp trong Slides
ORDER = 'cover muc-luc gioi-thieu vong-gia-tri chuoi-gia-tri doi-tuong co-hoi so-sanh kinh-nghiem thach-thuc giai-phap quy-trinh ip-hub quyen hia-store dich-vu kha-thi hanh-trinh phong-immersive nguon-thu phuong-an loi-moi nguon'.split()
assert sorted(ORDER) == sorted(i for i, _ in SLIDES)
SLIDES.sort(key=lambda x: ORDER.index(x[0]))
SECTIONS = {'s1': {'description': P1, 'start': 'cover'}, 's2': {'description': P2, 'start': 'doi-tuong'}, 's3': {'description': P3, 'start': 'giai-phap'}}

# trang người dùng đã sửa tay trong Slides: live/<id>.html thay cho bản dựng ở trên, sửa tiếp thì sửa trong tệp đó
SLIDES = [(i, open(f'{H}/live/{i}.html').read() if os.path.exists(f'{H}/live/{i}.html') else h) for i, h in SLIDES]
