import bpy,sys,math
from mathutils import Vector
W,Q=sys.argv[1],float(sys.argv[2])
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles;c.samples=int(160*Q);c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
S.render.resolution_x,S.render.resolution_y=1136,1048;S.render.resolution_percentage=int(100*min(1,.5+Q/2))
S.render.threads_mode='FIXED';S.render.threads=2
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.95
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.95,.88,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
def hx(h):
    v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<.04045 else((x+.055)/1.055)**2.4 for x in v)+(1,)
class M:
    def __init__(s,n,col,rough=.5,metal=0,**k):
        s.m=bpy.data.materials.new(n);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes['Principled BSDF'];s.b.inputs['Base Color'].default_value=hx(col);s.b.inputs['Roughness'].default_value=rough;s.b.inputs['Metallic'].default_value=metal
        for a,v in k.items():s.b.inputs[a.replace('_',' ')].default_value=v
    def n(s,t,**k):
        x=s.t.nodes.new(t)
        for a,v in k.items():setattr(x,a,v)
        return x
    def l(s,a,b):s.t.links.new(a,b)
    def noise(s,scale,strength,dist=.002,detail=8,kind='ShaderNodeTexNoise',stretch=None):
        co=s.n('ShaderNodeTexCoord');mp=s.n('ShaderNodeMapping');s.l(co.outputs['Object'],mp.inputs[0])
        if stretch:mp.inputs['Scale'].default_value=stretch
        t=s.n(kind);t.inputs['Scale'].default_value=scale;s.l(mp.outputs[0],t.inputs['Vector'])
        if kind=='ShaderNodeTexNoise':t.inputs['Detail'].default_value=detail
        b=s.n('ShaderNodeBump');b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=dist
        s.l(t.outputs[0],b.inputs['Height']);p=s.b.inputs['Normal']
        if p.links:s.l(p.links[0].from_socket,b.inputs['Normal'])
        s.l(b.outputs[0],p);return t
    def mask(s,img,vec):
        im=s.n('ShaderNodeTexImage',image=bpy.data.images.load(img,check_existing=True),extension='CLIP',interpolation='Cubic');im.image.colorspace_settings.name='Non-Color';s.l(vec,im.inputs[0]);return im.outputs[0]
    def foil(s,mk,col,rough,metal,h=0,dist=.004):
        base=s.b.inputs['Base Color'].default_value[:];mx=s.n('ShaderNodeMix',data_type='RGBA')
        inp=[i for i in mx.inputs if i.type=='RGBA'];s.l(mk,mx.inputs[0]);inp[0].default_value=base;inp[1].default_value=hx(col);L=s.b.inputs['Base Color'].links
        if L:s.l(L[0].from_socket,inp[0])
        s.l([i for i in mx.outputs if i.type=='RGBA'][0],s.b.inputs['Base Color'])
        for k,v in(('Roughness',rough),('Metallic',metal)):
            r=s.n('ShaderNodeMapRange');s.l(mk,r.inputs[0]);r.inputs[3].default_value=s.b.inputs[k].default_value;r.inputs[4].default_value=v;s.l(r.outputs[0],s.b.inputs[k])
        if h:
            b=s.n('ShaderNodeBump');b.inputs['Strength'].default_value=abs(h);b.inputs['Distance'].default_value=dist;b.invert=h<0;s.l(mk,b.inputs['Height']);p=s.b.inputs['Normal']
            if p.links:s.l(p.links[0].from_socket,b.inputs['Normal'])
            s.l(b.outputs[0],p)
def objvec(m,scale,rot=(0,0,0),loc=(.5,.5,.5)):
    co=m.n('ShaderNodeTexCoord');mp=m.n('ShaderNodeMapping');m.l(co.outputs['Object'],mp.inputs[0]);mp.inputs['Scale'].default_value=(scale,)*3;mp.inputs['Rotation'].default_value=rot;mp.inputs['Location'].default_value=loc;return mp.outputs[0]
def mesh(n,v,f,m,smooth=True):
    d=bpy.data.meshes.new(n);d.from_pydata(v,[],f);d.update();x=bpy.data.objects.new(n,d);S.collection.objects.link(x);d.materials.append(m.m)
    for p in d.polygons:p.use_smooth=smooth
    return x
def lathe(n,pr,m,N=160,smooth=True):
    v=[(r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),z) for r,z in pr for i in range(N)]
    f=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(pr)-1) for i in range(N)]
    return mesh(n,v,f,m,smooth)
def box(n,sz,loc,m,bev=.02,rot=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=(0,0,rot));x=bpy.context.object;x.scale=sz;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);x.data.materials.append(m.m)
    b=x.modifiers.new('b','BEVEL');b.width=bev;b.segments=6;bpy.ops.object.shade_smooth();return x
def area(loc,to,size,p,col=(1,1,1)):
    d=bpy.data.lights.new('a','AREA');d.size=size;d.energy=p;d.color=col;x=bpy.data.objects.new('a',d);S.collection.objects.link(x);x.location=loc;x.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def cam(loc,to,lens=85,f=8,focus=None):
    d=bpy.data.cameras.new('c');d.lens=lens;x=bpy.data.objects.new('c',d);S.collection.objects.link(x);x.location=loc;x.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.camera=x
    d.dof.use_dof=True;d.dof.aperture_fstop=f;d.dof.focus_distance=(Vector(focus or to)-Vector(loc)).length
def floor(col,rough=.75):
    m=M('fl',col,rough);m.noise(2.2,.25,.03);m.noise(40,.12,.004)
    R=[(-14,0)]+[(2.5+2*math.sin(a*math.pi/20),2-2*math.cos(a*math.pi/20)) for a in range(11)]+[(4.5,16)]
    mesh('fl',[(x,y,z) for x in(-20,20) for y,z in R],[(i+1,i,len(R)+i,len(R)+i+1) for i in range(len(R)-1)],m)
def wood(col,col2):
    m=M('wd',col,.42);t=m.noise(5,.15,.004,12,stretch=(1,14,14));r=m.n('ShaderNodeValToRGB');r.color_ramp.elements[0].color=hx(col2);r.color_ramp.elements[1].color=hx(col);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7;m.l(t.outputs[0],r.inputs[0]);m.l(r.outputs[0],m.b.inputs['Base Color']);return m
def smooth(x,l=2):
    s=x.modifiers.new('s','SUBSURF');s.levels=s.render_levels=l;return x
area((-3.2,-1.5,3.6),(0,0,.3),1.6,170,(1,.95,.87));area((3.5,-2.5,2.2),(0,0,.4),2.5,34,(.93,.96,1));area((1,2,4),(0,0,.4),1.2,40)
if W=='coc':
    floor('D9CBB6')
    m=M('gom','EFE6D6',.22,Coat_Weight=.6,Coat_Roughness=.05);t=m.noise(3,.06,.01)
    # chỉ in mặt trước (y<0)
    v=objvec(m,1/.70,(math.radians(-90),0,0),(.5,.5-.50/.70,0));k=m.mask('pat.png',v)
    g=m.n('ShaderNodeNewGeometry');co=m.n('ShaderNodeTexCoord');sx=m.n('ShaderNodeSeparateXYZ');m.l(co.outputs['Object'],sx.inputs[0]);lt=m.n('ShaderNodeMath',operation='LESS_THAN');m.l(sx.outputs[1],lt.inputs[0]);lt.inputs[1].default_value=-.1
    ln=m.n('ShaderNodeVectorMath',operation='LENGTH');cb=m.n('ShaderNodeCombineXYZ');m.l(sx.outputs[0],cb.inputs[0]);m.l(sx.outputs[1],cb.inputs[1]);m.l(cb.outputs[0],ln.inputs[0]);gt=m.n('ShaderNodeMath',operation='GREATER_THAN');m.l(ln.outputs['Value'],gt.inputs[0]);gt.inputs[1].default_value=.405
    a=m.n('ShaderNodeMath',operation='MULTIPLY');m.l(k,a.inputs[0]);m.l(lt.outputs[0],a.inputs[1]);b=m.n('ShaderNodeMath',operation='MULTIPLY');m.l(a.outputs[0],b.inputs[0]);m.l(gt.outputs[0],b.inputs[1])
    m.foil(b.outputs[0],'7A2413',.3,0)
    pr=[(0,.03),(.33,.03),(.345,0),(.375,0),(.41,.03),(.425,.08),(.425,.5),(.425,.96),(.42,.985),(.408,.992),(.395,.985),(.388,.96),(.388,.1),(.36,.06),(0,.055)]
    x=lathe('c',pr,m);smooth(x);x.rotation_euler=(0,0,math.radians(15))
    cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';cu.bevel_depth=.045;cu.bevel_resolution=8;sp=cu.splines.new('BEZIER');pt=[(.40,.80),(.66,.74),(.68,.42),(.40,.24)];sp.bezier_points.add(3)
    for p,(X,Z) in zip(sp.bezier_points,pt):p.co=(X,0,Z);p.handle_left_type=p.handle_right_type='AUTO'
    cu.materials.append(M('tay','EFE6D6',.22,Coat_Weight=.6,Coat_Roughness=.05).m);h=bpy.data.objects.new('h',cu);S.collection.objects.link(h);h.scale=(1,.8,1)
    e=bpy.data.objects.new('e',None);S.collection.objects.link(e);x.parent=h.parent=e;e.rotation_euler=(0,0,math.radians(-14))
    cf=M('cf','2A130A',.08);lathe('cf',[(0,.86),(.387,.86)],cf)
    cam((.25,-4.6,1.75),(.09,0,.47),90,7,(0,-.42,.5))
if W=='so':
    floor('CDBDA6')
    R=math.radians(-20)
    m=M('da','5B1C12',.5);m.noise(26,.35,.006,kind='ShaderNodeTexVoronoi');m.noise(3,.15,.01)
    v=objvec(m,1/1.02,(0,0,0),(.5-.03,.5,0));m.foil(m.mask('pat.png',v),'E0B252',.27,1,-.6,.006)
    box('bia',(1.45,2.05,.035),(0,0,.225),m,.016,R);box('bia2',(1.45,2.05,.035),(0,0,.018),M('d2','5B1C12',.5),.016,R)
    g=M('giay','F1E7D2',.8);g.noise(60,.5,.006,stretch=(.02,.02,3));box('giay',(1.39,1.97,.175),(.015*math.cos(R),.015*math.sin(R),.121),g,.004,R)
    def L(x,y):return(x*math.cos(R)-y*math.sin(R),x*math.sin(R)+y*math.cos(R))
    X=L(-.715,0);box('gay',(.05,2.05,.235),(X[0],X[1],.121),M('d3','5B1C12',.5),.022,R)
    X=L(.62,0);box('chun',(.05,2.07,.25),(X[0],X[1],.123),M('ch','2B0F0A',.85),.008,R)
    br=M('dong','D2A24C',.2,1);bl=M('but','1D1714',.25,Coat_Weight=.8)
    pr=[(0,-.72),(.012,-.72),(.02,-.68),(.05,-.52),(.058,-.5)];p1=lathe('b1',pr,br,64);p2=lathe('b2',[(.058,-.5),(.066,-.48),(.07,-.1),(.07,0)],bl,64);p3=lathe('b3',[(.07,0),(.076,.005),(.076,.05),(.07,.055)],br,64);p4=lathe('b4',[(.07,.055),(.07,.62),(.06,.66)],bl,64);p5=lathe('b5',[(.06,.66),(.062,.665),(.058,.72),(0,.725)],br,64)
    e=bpy.data.objects.new('e',None);S.collection.objects.link(e)
    for q in(p1,p2,p3,p4,p5):q.parent=e
    cl=box('kep',(.022,.018,.48),(0,.09,.42),br,.006);cl.parent=e
    e.location=(1.12,-.35,.077);e.rotation_euler=(math.radians(-90),0,math.radians(6))
    cam((.5,-4.4,4.9),(.13,-.03,.05),79,11)
if W=='khan':
    floor('CDBDA6')
    from mathutils import noise as nz
    R=math.radians(14);e=bpy.data.objects.new('e',None);S.collection.objects.link(e)
    hp=M('hop','3A1410',.6);hp.noise(180,.12,.002);lg=M('lot','E9DCC3',.8)
    def tray(o,H,t=.045,z0=0,mt=hp):
        q=[box('d',(o,o,t),(0,0,z0+t/2),mt,.008)]
        for sx,sy,wx,wy in((1,0,t,o),(-1,0,t,o),(0,1,o-2*t+.01,t),(0,-1,o-2*t+.01,t)):q.append(box('w',(wx,wy,H),(sx*(o-t)/2,sy*(o-t)/2,z0+H/2),mt,.008))
        return q
    for q in tray(1.86,.34):q.parent=e
    q=box('lp',(1.76,1.76,.02),(0,0,.056),lg,.004);q.parent=e
    # khăn gấp: các lớp vải chồng nhau, mép tròn mềm
    N=220;h=.80
    def layer(z,th,m,dx,dy,rz,sd):
        V=[];F=[]
        for j in range(N):
            for i in range(N):
                u,v=i/(N-1)*2-1,j/(N-1)*2-1
                d=min(1-abs(u),1-abs(v))*h;c=max(0,1-d/.045);
                zz=z+th*(math.sqrt(max(0,1-c*c)))
                p=Vector((u*1.1+sd,v*1.1,sd*3));edge=min(1,d/.05)
                zz+=edge*(.040*nz.noise(p*1.25)+.026*nz.noise(Vector((p.x*1.2+p.y*3.2,p.y*.8-p.x*.4,sd))))
                wob=.008*nz.noise(Vector((u*2,v*2,sd)))
                V.append((u*(h+wob),v*(h+wob),zz))
        F=[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for j in range(N-1) for i in range(N-1)]
        x=mesh('k',V,F,m);U=x.data.uv_layers.new(name='UVMap')
        for lp in x.data.loops:
            i,j=lp.vertex_index%N,lp.vertex_index//N;U.data[lp.index].uv=(.0+.5*i/(N-1),.5+.5*j/(N-1)) if False else (.012+.52*i/(N-1),.468+.52*j/(N-1))
        x.location=(dx,dy,0);x.rotation_euler=(0,0,rz);x.parent=e
    def lua():
        m=M('lua','14284A',.42,Sheen_Weight=.4,Sheen_Roughness=.4,Anisotropic=.35,Specular_IOR_Level=.45);uv=m.n('ShaderNodeUVMap');m.foil(m.mask('sq.png',uv.outputs[0]),'DDB468',.45,0);m.noise(260,.08,.0015);return m
    m=lua()
    for k in range(4):layer(.10+.052*k,.05,m,.006*(-1)**k,.005*(k%3-1),.004*(k-1.5),k*1.7)
    # nắp hộp đặt phía sau
    e2=bpy.data.objects.new('e2',None);S.collection.objects.link(e2)
    mn=M('nap','3A1410',.6);mn.noise(180,.12,.002);co=objvec(mn,1/.95,(0,0,0),(.5,.5,0));mn.foil(mn.mask('pat.png',co),'E0B252',.28,1,-.4,.004)
    q=box('nap',(1.92,1.92,.2),(0,0,.1),mn,.012);q.parent=e2;e2.location=(1.62,1.62,0);e2.rotation_euler=(0,0,math.radians(-9))
    e.rotation_euler=(0,0,R)
    cam((.25,-4.5,5.3),(.20,.16,.12),72,11,(0,-.1,.28))
if W=='lot':
    floor('C9B79E')
    wd=wood('7A4A29','3E2212')
    def lot(x,y,z,rx=0,ry=0,rz=0):
        a=lathe('go',[(0,0),(.60,0),(.625,.012),(.63,.03),(.63,.075),(.622,.092),(.60,.098),(.575,.098),(.572,.082),(0,.082)],wd,200)
        d=M('dong','B98A3E',.27,1);d.noise(9,.05,.01);nz=d.n('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=5;k=d.mask('pat.png',objvec(d,1/1.13,(0,0,0),(.5,.5,0)));d.b.inputs['Base Color'].default_value=hx('5E3F1C');d.b.inputs['Roughness'].default_value=.5;d.foil(k,'E3B765',.2,1,.8,.008)
        b=lathe('tam',[(0,.092),(.562,.092),(.568,.089),(.568,.08)],d,200)
        for q in(a,b):q.location=(x,y,z);q.rotation_euler=(rx,ry,rz)
    for i,(x,y) in enumerate([(.42,.34),(.45,.31),(.40,.35)]):lot(x,y,.0985*i,rz=i*.7)
    # chiếc dựng nghiêng tựa vào chồng
    lot(-.36,-.42,.0,rz=.2)
    cam((-.1,-4.2,3.3),(.03,-.03,.1),80,8,(-.25,-.5,.1))
S.render.filepath=__import__('os').path.abspath(f'{W}.png');bpy.ops.render.render(write_still=True)
