import math
o=[]
P=lambda r,a:(r*math.cos(a),r*math.sin(a))
def circ(r,w=5):o.append(f'<circle r="{r}" fill="none" stroke="#fff" stroke-width="{w}"/>')
def comb(a,b,n,w=5):
    for i in range(n):
        t=2*math.pi*i/n;x,y=P(a,t);u,v=P(b,t);o.append(f'<path d="M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}" stroke="#fff" stroke-width="{w}"/>')
def rings(r,s,n,w=5):
    for i in range(n):
        x,y=P(r,2*math.pi*i/n);o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s}" fill="none" stroke="#fff" stroke-width="{w}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{s*.3:.1f}" fill="#fff"/>')
    # tiếp tuyến
    for i in range(n):
        x,y=P(r-s,2*math.pi*(i+.25)/n);u,v=P(r+s,2*math.pi*(i+.75)/n);o.append(f'<path d="M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}" stroke="#fff" stroke-width="{w*.8}"/>')
def tri(a,b,n):
    for i in range(n):
        t=2*math.pi/n;p=[P(a,t*i),P(b,t*(i+.5)),P(a,t*(i+1))];o.append('<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+'Z" fill="#fff"/>')
def put(sym,r,n,s,off=0):
    for i in range(n):
        d=360*(i+off)/n;o.append(f'<g transform="rotate({d:.2f}) translate(0 {-r}) scale({s})">{sym}</g>')
# sao 14 cánh
pts=[]
for i in range(28):
    x,y=P(215 if i%2==0 else 78,math.pi*i/14-math.pi/2);pts.append(f'{x:.1f} {y:.1f}')
o.append('<path d="M'+'L'.join(pts)+'Z" fill="#fff"/>')
for i in range(14):
    for r in (0,1):
        a=360*(i+.5)/14;o.append(f'<g transform="rotate({a}) translate(0 {-(150+r*28)})"><path d="M{-9-r*7} -10L0 10L{9+r*7} -10" fill="none" stroke="#fff" stroke-width="5"/></g>')
circ(228,6);
for i in range(72):
    x,y=P(243,2*math.pi*i/72);o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#fff"/>')
circ(258);rings(279,15,48,4);circ(300);comb(304,322,150,4);circ(328,6)
man='<path d="M-6 50L-3 18L-14 10L-10 -12L4 -14L10 8L8 18L20 50H11L2 24L4 50Z M2 -32a9 9 0 1 0 .1 0Z M-6 -30L-26 -58L-10 -50L-6 -66L2 -50L16 -64L12 -46L30 -50L10 -28Z M-10 -8L-30 2L-28 8L-8 2Z M-32 -26h5v60h-5Z" fill="#fff"/>'
put(man,392,26,.86)
circ(458,6);comb(462,480,220,4);circ(485);rings(503,14,84,4);circ(521);comb(525,543,250,4);circ(549,6)
deer='<path d="M-52 -14L-34 -26L-28 -14L18 -14L34 -8L44 -20L42 2L36 6L40 40H33L26 12L-14 12L-20 40H-27L-26 6L-36 -10L-52 -8Z M-34 -26L-30 -48L-12 -56L-24 -46L-10 -42L-26 -38L-28 -26Z" fill="#fff"/>'
bird='<path d="M-78 4L-34 -7Q-26 -18 -12 -15L8 -30L-6 -14Q2 -8 6 -7L22 -52L40 -46L36 -8L62 -14L88 -22L84 -4L90 12L60 6L38 8L46 42L28 46L8 10Q-14 14 -26 4L-76 8Z" fill="#fff"/><circle cx="-22" cy="-7" r="4" fill="#000"/><path d="M12 -2H52M26 -42L22 -12M34 -42L30 -12M26 14L34 38" stroke="#000" stroke-width="3.5"/>'
put(deer,598,20,.72);put(bird,598,20,.5,.5)
circ(645,6);comb(649,668,290,4);circ(673,5)
put(bird,735,18,1.12)
circ(800,6);comb(804,824,330,4);circ(829);rings(849,16,110,4);circ(869);comb(873,893,360,4);circ(898,6);tri(906,936,120);circ(944,6);circ(985,18)
open('pat.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1000 -1000 2000 2000" width="3000" height="3000"><rect x="-1000" y="-1000" width="2000" height="2000" fill="#000"/>{"".join(o)}</svg>')
disk=''.join(o);o.clear()
q=[]
for k in range(4):
    g=''.join(f'<g transform="translate({-1050+i*150} -1395) scale(1.05)">{bird}</g>' for i in range(15))
    c='<g transform="translate(-1010 -1010)"><g transform="scale(.27)">'+disk+'</g></g>'
    t=''.join(f'<path d="M{-1230+i*30} -1290l15 34l15 -34Z" fill="#fff"/>' for i in range(82))
    q.append(f'<g transform="rotate({90*k})">{g}{t}{c}<path d="M-1300 -1300H1300M-1240 -1245H1240" stroke="#fff" stroke-width="7"/><path d="M-1490 -1490H1490" stroke="#fff" stroke-width="20"/></g>')
open('sq.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1500 -1500 3000 3000" width="3000" height="3000"><rect x="-1500" y="-1500" width="3000" height="3000" fill="#000"/>{"".join(q)}{disk}</svg>')
