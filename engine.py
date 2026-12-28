import bpy,bmesh,math,random,sys
from mathutils import Vector,noise
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex','')
M={};ME={};ARMS={};LEGS={}
import json
_h=os.path.dirname(os.path.abspath(__file__))
CAST=json.load(open(next(p for p in (os.path.join(_h,'cast.json'),os.path.join(_h,'..','examples','eraser','cast.json')) if os.path.exists(p))))
def lin(c): return tuple((int(c[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def mat(c,e=0,rough=.55,metal=0,bump=0,scale=8,var=0):
    k=(c,e,rough,metal,bump,scale,var)
    if k in M: return M[k]
    m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(c);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if e: b.inputs['Emission Color'].default_value=lin(c);b.inputs['Emission Strength'].default_value=e
    if bump or var:
        tc=nt.nodes.new('ShaderNodeNewGeometry');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=6
        nt.links.new(tc.outputs['Position'],n.inputs['Vector'])
        if var:
            r=nt.nodes.new('ShaderNodeValToRGB');col=lin(c);e_=r.color_ramp.elements
            e_[0].position=.35;e_[0].color=tuple(v*(1-var) for v in col[:3])+(1,);e_[1].position=.7;e_[1].color=tuple(min(1,v*(1+var)) for v in col[:3])+(1,)
            nt.links.new(n.outputs['Fac'],r.inputs['Fac']);nt.links.new(r.outputs['Color'],b.inputs['Base Color'])
        if bump:
            bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.1
            nt.links.new(n.outputs['Fac'],bp.inputs['Height']);nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    M[k]=m;return m
def brickmat(c1,c2,mortar,scale=1.0,bw=.7,rh=.3,flat=False):
    k=('br',c1,c2,mortar,scale,bw,rh,flat)
    if k in M: return M[k]
    m=bpy.data.materials.new('b');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.8
    g=nt.nodes.new('ShaderNodeNewGeometry');sep=nt.nodes.new('ShaderNodeSeparateXYZ');co=nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(g.outputs['Position'],sep.inputs[0])
    if flat: nt.links.new(sep.outputs['X'],co.inputs['X']);nt.links.new(sep.outputs['Y'],co.inputs['Y'])
    else:
        a=nt.nodes.new('ShaderNodeMath');a.operation='ADD';nt.links.new(sep.outputs['X'],a.inputs[0]);nt.links.new(sep.outputs['Y'],a.inputs[1])
        nt.links.new(a.outputs[0],co.inputs['X']);nt.links.new(sep.outputs['Z'],co.inputs['Y'])
    t=nt.nodes.new('ShaderNodeTexBrick');nt.links.new(co.outputs[0],t.inputs['Vector'])
    t.inputs['Color1'].default_value=lin(c1);t.inputs['Color2'].default_value=lin(c2);t.inputs['Mortar'].default_value=lin(mortar)
    t.inputs['Scale'].default_value=scale;t.inputs['Brick Width'].default_value=bw;t.inputs['Row Height'].default_value=rh;t.inputs['Mortar Size'].default_value=.02
    nt.links.new(t.outputs['Color'],b.inputs['Base Color'])
    bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.08;bp.invert=True
    nt.links.new(t.outputs['Fac'],bp.inputs['Height']);nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    M[k]=m;return m
def imgmat(f,alpha=False,e=0):
    if f in M: return M[f]
    m=bpy.data.materials.new('i');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.7
    t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(D+f)
    nt.links.new(t.outputs['Color'],b.inputs['Base Color'])
    if alpha:
        nt.links.new(t.outputs['Alpha'],b.inputs['Alpha']);nt.links.new(t.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.12
    M[f]=m;return m
def link(o,parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent:o.parent=parent
    return o
def cube(size,bev):
    k=(tuple(round(v,3) for v in size),bev)
    if k not in ME:
        bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=size,verts=bm.verts)
        if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(size)*.45),segments=2,affect='EDGES',profile=.5)
        me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free();me.materials.append(None);ME[k]=me
    return ME[k]
def obj(me,loc,m,parent=None,rot=(0,0,0),scale=None):
    o=bpy.data.objects.new('o',me);o.location=loc;o.rotation_euler=rot
    if scale:o.scale=scale
    link(o,parent);o.material_slots[0].link='OBJECT';o.material_slots[0].material=m;return o
def box(loc,size,m,bev=.05,parent=None,rot=(0,0,0)):
    if isinstance(m,str): m=mat(m)
    return obj(cube(size,bev),loc,m,parent,rot)
def empty(loc,parent=None,rot=(0,0,0)):
    o=bpy.data.objects.new('e',None);o.location=loc;o.rotation_euler=rot;return link(o,parent)
def prim(kind,loc,m,scale=(1,1,1),parent=None,rot=(0,0,0),seg=24):
    k=(kind,seg)
    if k not in ME:
        bm=bmesh.new()
        if kind=='ball': bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
        if kind=='cyl': bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=1,radius2=1,depth=1)
        if kind=='cone': bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=1,radius2=0,depth=1)
        if kind=='taper': bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=1,radius2=.55,depth=1)
        me=bpy.data.meshes.new(kind);bm.to_mesh(me);bm.free()
        for p in me.polygons: p.use_smooth= kind=='ball'
        me.materials.append(None);ME[k]=me
    return obj(ME[k],loc,m,parent,rot,scale)
def decal(pts_fn,nu,nv,m,parent):
    V=[pts_fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]
    F=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    me=bpy.data.meshes.new('d');me.from_pydata(V,[],F);uv=me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth=True
        for li in p.loop_indices:
            vi=me.loops[li].vertex_index;uv.data[li].uv=((vi%(nu+1))/nu,(vi//(nu+1))/nv)
    me.materials.append(m);o=bpy.data.objects.new('d',me);link(o,parent);return o
SKIN='f0bd8a'
def crown(h,parent):
    g=mat('ffc43a',0,.22,1,.15,25);g2=mat('fff0a0',.6,.2,1)
    prim('cyl',(0,0,h+.86),g,(.66,.66,.34),parent,seg=48)
    for z in (h+.7,h+1.03):
        for i in range(32):
            a=i*math.tau/32;prim('ball',(.68*math.cos(a),.68*math.sin(a),z),g2,(.06,.06,.06),parent)
    for i in range(8):
        a=i*math.tau/8-math.pi/2;x,y=.6*math.cos(a),.6*math.sin(a);tall=.62 if i%2==0 else .4
        prim('cone',(x,y,h+1.03+tall/2),g,(.19,.19,tall),parent,seg=4,rot=(0,0,a+math.pi/4))
        prim('ball',(x,y,h+1.08+tall),g2,(.09,.09,.09),parent)
        gx,gy=.68*math.cos(a),.68*math.sin(a)
        prim('ball',(gx,gy,h+.86),mat(['e0103a','1f7bff','12c46a'][i%3],.8,.08),(.11,.11,.14),parent)
def char(x,y,z=0,face=0,tx='c1',pants='2a3148',hair='4a2b18',mood='happy',arms=(0,0),kneel=False,s=1,extra=(),who='f',shoe='e8e8ee'):
    r=empty((x,y,z),rot=(0,0,face));r.scale=(s,s,s);hip=1.0 if kneel else 2.0
    col=CAST['cloth'][tx][1]
    sh=mat(col,0,.85,0,.25,30);pm=mat(pants,0,.85,0,.35,22,.18);sm=mat(shoe,0,.5)
    for dx in (-.5,.5):
        lp=empty((dx,0,hip),r);LEGS.setdefault(r.name,[]).append(lp)
        if kneel:
            box((0,.45,.3-hip),(.96,1.6,.6),pm,.1,lp);box((0,0,.8-hip),(.96,.95,.6),pm,.1,lp);box((0,1.35,.3-hip),(.98,.4,.62),sm,.14,lp)
        else:
            box((0,0,1.2-hip),(.96,.98,1.6),pm,.09,lp);box((0,-.08,.24-hip),(1.0,1.18,.48),sm,.16,lp);box((0,-.08,.06-hip),(1.03,1.22,.13),mat('30323a'),.04,lp)
    box((0,0,hip+1),(2,1,2),sh,.12,r)
    decal(lambda u,v:(-.94+1.88*u,-.506,hip+.06+1.88*v),2,2,imgmat(tx+'.png'),r)
    box((0,0,hip+.06),(2.04,1.04,.16),mat('2a2222'),.03,r)
    for dx,a in zip((-1.5,1.5),arms):
        p=empty((dx,0,hip+1.6),r,(a,0,0));ARMS.setdefault(r.name,[]).append((p,a))
        box((0,0,-.3),(.96,.96,1.3),sh,.14,p);box((0,0,-.95),(1.02,1.02,.18),mat(col,0,.6) if CAST['cloth'][tx][0]!='royal' else mat('f2be37',0,.3,1),.05,p)
        box((0,0,-1.32),(.9,.9,.6),mat(SKIN,0,.45),.2,p)
        if 'armor' in extra: prim('ball',(0,0,.35),mat('8b95a8',0,.3,1),(.65,.65,.4),p)
    h=hip+2.68
    prim('cyl',(0,0,hip+2.05),mat(SKIN),(.3,.3,.2),r)
    bpy.ops.mesh.primitive_cylinder_add(radius=.68,depth=1.3,vertices=64);o=bpy.context.object;o.parent=r;o.location=(0,0,h)
    md=o.modifiers.new('b','BEVEL');md.width=.34;md.segments=8;md.limit_method='ANGLE';o.data.materials.append(mat(SKIN,0,.42))
    for p in o.data.polygons:p.use_smooth=True
    decal(lambda u,v:(.695*math.sin((u-.5)*1.9),-.695*math.cos((u-.5)*1.9),h-.62+1.2*v),32,6,imgmat(f'{who}_{mood}.png',True),r)
    if hair:
        hm=mat(hair,0,.38,0,.5,9,.35);rnd=random.Random(int(abs(x*31+y*7))+len(tx))
        prim('ball',(0,.12,h+.5),hm,(.78,.74,.42),r)
        prim('ball',(0,.38,h+.05),hm,(.74,.46,.68),r)
        for i in range(34):
            a=rnd.uniform(-math.pi,math.pi);rr=rnd.uniform(.25,.66);px,py=rr*math.sin(a),rr*math.cos(a)*.95+.05
            prim('cone',(px,py,h+.72+rnd.uniform(-.08,.1)-rr*.2),hm,(.19,.19,.55),r,(-py*1.5,px*1.5,rnd.random()),8)
        for i,dx in enumerate((-.45,-.22,.02,.26,.47)):
            prim('cone',(dx,-.64,h+.5),hm,(.17,.12,.46),r,(math.pi-.12,-.35,0),8)
        for dx in (-.68,.68): prim('ball',(dx,.1,h+.18),hm,(.14,.42,.42),r)
    if 'bun' in extra: prim('ball',(0,.55,h+.85),mat(hair,0,.4,0,.5,9,.3),(.4,.4,.4),r);prim('ball',(0,.45,h+.62),mat('e0475f'),(.3,.3,.1),r)
    if 'crown' in extra: crown(h,r)
    if 'cape' in extra:
        def cape(u,v):
            w=1.25+.55*(1-v)
            return ((u-.5)*2*w,.6+.55*(1-v)+.14*math.sin(u*22),.35+(hip+1.6)*v)
        decal(cape,40,8,mat('8e0f22',0,.8,0,.2,30),r)
        for dx in (-1.1,-.55,0,.55,1.1): prim('ball',(dx,.45,hip+2.02),mat('f4efe6',0,.9,0,.8,30),(.36,.3,.22),r)
    if 'spear' in extra:
        prim('cyl',(1.85,-.45,3.1),mat('5c3b22'),(.08,.08,6.2),r);prim('cone',(1.85,-.45,6.6),mat('d7dee8',0,.2,1),(.24,.1,.9),r,seg=4)
    return r
def text(t,loc,m,size,ex=.12):
    cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.align_x='CENTER';cu.align_y='CENTER';cu.size=size;cu.extrude=ex;cu.offset=0;cu.bevel_depth=size*.006
    for f in ('C:/Windows/Fonts/arialbd.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
        if os.path.exists(f): cu.font=bpy.data.fonts.load(f,check_existing=True);break
    o=bpy.data.objects.new('t',cu);link(o);o.location=loc;o.rotation_euler=(math.pi/2,0,0);cu.materials.append(m);return o
def frame(x,y,z,w,h,c,glow=2):
    box((x,y+.2,z),(w,.2,h),mat('16182a',0,.3,.3),.08)
    fm=mat(c,glow,.25,1)
    for dz in (-h/2,h/2): box((x,y+.1,z+dz),(w+.2,.35,.18),fm,.07)
    for dx in (-w/2,w/2): box((x+dx,y+.1,z),(.18,.35,h+.2),fm,.07)
    for dx in (-w/2,w/2):
        for dz in (-h/2,h/2): prim('ball',(x+dx,y-.1,z+dz),mat('ffffff',1.5,.1),(.2,.2,.2))
    for dz in (-h/2+.17,h/2-.17): box((x,y+.05,z+dz),(w-.6,.05,.04),mat(c,3),0)
def word(t,x,y,z,c,size=1.2):
    w=len(t)*size*.76+.8;frame(x,y,z,w,size*1.55,c,1.2);text(t,(x,y-.2,z),mat(c,.75,.4),size)
def lockbar(x,y,z):
    fm=mat('9aa3b5',0,.3,1);gl=mat('fff2b0',8)
    for side in (-1,1):
        g=empty((x+side*1.95,y,z),rot=(0,side*.17,0))
        jag=[(-side*1.45,1.0),(-side*1.75,.5),(-side*1.3,0),(-side*1.7,-.5),(-side*1.4,-1.0)]
        pts=[(side*1.55,-1.0),(side*1.55,1.0)]+jag
        V=[(px,-.2,pz) for px,pz in pts]+[(px,.2,pz) for px,pz in pts];n=len(pts)
        F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        me=bpy.data.meshes.new('h');me.from_pydata(V,[],F);me.materials.append(mat('59606f',0,.35,.7,.4,6));o=bpy.data.objects.new('h',me);link(o,g)
        for dz in (-1.0,1.0): box((side*.3,-.22,dz),(2.5,.12,.17),fm,.05,g)
        box((side*1.55,-.22,0),(.17,.12,2.15),fm,.05,g)
        for a,b in zip(jag,jag[1:]):
            dx,dz=b[0]-a[0],b[1]-a[1];box(((a[0]+b[0])/2,-.22,(a[1]+b[1])/2),(math.hypot(dx,dz),.08,.09),gl,0,g,(0,-math.atan2(dz,dx),0))
    for i in range(18):
        a=i*math.tau/18;box((x+1.3*math.cos(a),y+.3,z+1.3*math.sin(a)),(1.9,.05,.09),gl,0,None,(0,-a,0))
    rnd=random.Random(9)
    for i in range(45):
        box((x+rnd.uniform(-2.6,2.6),y-rnd.uniform(.1,1.2),z+rnd.uniform(-1.8,1.8)),(.18,.08,.14),rnd.choice([gl,fm]),0,None,(rnd.random()*3,rnd.random()*3,0))
    pg=empty((x,y-.8,z-1.7),rot=(0,.45,0))
    box((0,0,0),(1.0,.4,.85),mat('ffc43a',0,.25,1),.12,pg);prim('ball',(0,-.22,.03),mat('222222'),(.13,.05,.13),pg)
    for i in range(9):
        a=i*math.pi/8;prim('ball',(-.18+.34*math.cos(a),0,.58+.42*math.sin(a)),mat('cfd5df',0,.2,1),(.11,.11,.11),pg)
def tree(x,y,s=1,seed=0):
    rnd=random.Random(seed+int(x*13+y));r=empty((x,y,0));r.scale=(s,s,s)
    bark=mat('5d3c22',0,.9,0,1,7,.4)
    prim('taper',(0,0,1.8),bark,(.55,.55,3.6),r,seg=14)
    for i in range(5):
        a=i*1.3+rnd.random();prim('taper',(math.cos(a)*.7,math.sin(a)*.5,3.9),bark,(.2,.2,2),r,(-math.sin(a)*.7,math.cos(a)*.7,0),8)
    leaves=[mat(c,0,.7,0,1,6,.35) for c in ('2f7d3a','46a147','6cbf4a')]
    for i in range(55):
        v=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized()*rnd.uniform(.5,1.0)
        p=(v.x*2.1,v.y*1.7,5.2+v.z*1.6);prim('ball',p,leaves[0 if v.z<-.2 else (2 if v.z>.45 else 1)],(.68,.68,.56),r)
    for i in range(500):
        v=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized()*rnd.uniform(1.0,1.2)
        box((v.x*2.3,v.y*1.9,5.2+v.z*1.75),(.3,.2,.05),leaves[rnd.randrange(3)],0,r,(rnd.random()*3,rnd.random()*3,rnd.random()*3))
    prim('cyl',(0,0,.2),mat('8d8a85',0,.8,0,.5,10),(1.1,1.1,.4),r)
def bench(x,y):
    w=mat('9a5a2c',0,.55,0,.5,3,.4);ir=mat('1e2228',0,.35,1)
    for i,dy in enumerate((-.6,-.15,.3,.75)): box((x,y+dy,1.45),(9,.38,.18),w,.07)
    for i,dz in enumerate((2.3,2.85,3.4)): box((x,y+1.15+i*.08,dz),(9,.16,.4),w,.07,None,(-.12,0,0))
    for dx in (-4.4,4.4):
        box((x+dx,y+.1,.7),(.2,.2,1.45),ir);box((x+dx,y-.55,.7),(.2,.2,1.45),ir);box((x+dx,y+1.25,2),(.2,.2,3.4),ir,.05,None,(-.12,0,0))
        box((x+dx,y+.1,2.25),(.3,1.9,.18),ir,.08);box((x+dx,y-.65,1.85),(.2,.2,.8),ir);prim('ball',(x+dx,y-.75,2.3),ir,(.22,.22,.22))
def lamp(x,y,night):
    ir=mat('232830',0,.35,1)
    prim('cyl',(x,y,3.3),ir,(.13,.13,6.6));prim('cyl',(x,y,.3),ir,(.32,.32,.6));box((x,y,6.6),(1.3,.16,.16),ir)
    for dx in (-.65,.65): box((x+dx,y,6.25),(.5,.5,.6),mat('ffd27a',6 if night else .4,.2),.1);prim('cone',(x+dx,y,6.68),ir,(.45,.45,.3))
def car(x,y,c,night):
    pm=mat(c,0,.18,.4);gl=mat('22384f',0,.08,.8)
    box((x,y,1),(4.6,2,.95),pm,.35);box((x+.2,y,1.8),(2.6,1.85,.85),gl,.4);box((x+.2,y,2.25),(2.2,1.9,.18),pm,.08)
    for dx in (-1.5,1.5):
        for dy in (-1,1): prim('cyl',(x+dx,y+dy,.55),mat('15161a',0,.8),(.55,.55,.4),rot=(math.pi/2,0,0));prim('cyl',(x+dx,y+dy*1.22,.55),mat('c9d0da',0,.2,1),(.26,.26,.06),rot=(math.pi/2,0,0))
    for dy in (-.6,.6): box((x+2.3,y+dy,1.05),(.08,.4,.25),mat('fff3c0',5 if night else .5));box((x-2.3,y+dy,1.05),(.08,.4,.25),mat('ff3344',3 if night else .3))
def building(x,y,w,h,d,style,night,rnd,shop=True):
    pal=[('b5563f','a3452f','e6d7c3'),('d9a868','c9985a','f0e2c8'),('7f93a8','70839a','c8d0da'),('c9c2b6','bcb4a6','e8e2d8'),('5f7f78','54726b','b9ccc5'),('8a5a78','7c4e6b','d9c2d0')]
    c=pal[style%6];wall=brickmat(c[0],c[1],c[2],1.0,.8,.32);trim=mat(c[2],0,.7,0,.3,8)
    box((x,y,h/2),(w,d,h),wall,.06);box((x,y,h+.2),(w+.5,d+.5,.4),trim,.1)
    front=y-d/2;nx=max(2,int(w//1.9));sp=w/nx;fl=4.9
    while fl<h-1.2:
        box((x,front-.05,fl-1.25),(w+.1,.2,.18),trim,.04)
        for i in range(nx):
            wx=x-w/2+sp*(i+.5);lit=rnd.random()<(.55 if night else .12)
            gm=mat('ffd37a',3.5,.2) if (lit and night) else mat(rnd.choice(['33587d','4a7aa3','27425e']) if not lit else 'f3d9a0',0,.07,.75)
            box((wx,front-.06,fl),(1.15,.14,1.6),trim,.05);box((wx,front-.14,fl),(.92,.08,1.36),gm,0)
            box((wx,front-.19,fl),(.07,.04,1.36),trim,0);box((wx,front-.19,fl+.15),(.92,.04,.07),trim,0);box((wx,front-.2,fl-.85),(1.35,.35,.14),trim,.04)
            if rnd.random()<.12: box((wx,front-.45,fl-.55),(.9,.55,.55),mat('d8dce0',0,.4,.6),.1)
            if rnd.random()<.12: 
                for k in range(7): prim('ball',(wx+rnd.uniform(-.5,.5),front-.35,fl-.65+rnd.uniform(-.05,.2)),mat(rnd.choice(['3f8f3f','e8506a','ffd23f']),0,.6),(.14,.14,.14))
        fl+=2.5
    if shop:
        box((x,front-.1,1.6),(w-.8,.18,3.0),mat('ffcf80' if night else '6f9fbe',2.2 if night else 0,.08,0 if night else .6),.03)
        for k in range(int(w//1.6)+1): box((x-w/2+.45+k*(w-.9)/max(1,int(w//1.6)),front-.22,1.6),(.12,.12,3.1),mat('2b2f38',0,.4,.6))
        aw=rnd.choice([('d9364a','fff4e6'),('2f9a7a','fff4e6'),('2f63b8','ffe08a'),('e08a1e','5a2a1a')]);n=int(w/.6)
        for k in range(n): box((x-w/2+(k+.5)*w/n,front-.75,3.35),(w/n,1.5,.14),aw[k%2],.02,None,(.38,0,0))
        nm=rnd.choice(['CAFE','BOOKS','BAKERY','TOYS','PIZZA','MARKET','CANDY','MUSIC'])
        box((x,front-.2,4.1),(min(w-.6,len(nm)*.62+.5),.2,.75),mat('1f2233',0,.4),.08);text(nm,(x,front-.34,4.1),mat(aw[1] if aw[1]!='5a2a1a' else 'ffb04a',4 if night else .7),.55,.04)
    for k in range(rnd.randrange(1,4)):
        rx=x+rnd.uniform(-w/2+.8,w/2-.8)
        if rnd.random()<.5: prim('cyl',(rx,y,h+1.5),mat('8b5a36',0,.8,0,.5,6,.3),(.8,.8,1.6));prim('cone',(rx,y,h+2.65),mat('4a4f5a'),(.95,.95,.7));prim('cyl',(rx,y,h+.55),mat('2b2f38'),(.6,.6,.35))
        else: box((rx,y,h+.9),(1.4,1.4,1),mat('aab0b8',0,.4,.7),.15);prim('cyl',(rx,y,h+2.2),mat('30343c'),(.05,.05,2))
def city(night,seed=4,front=13,crowd=16,crowd_y=(6,10)):
    rnd=random.Random(seed)
    box((0,0,-.55),(160,160,1),mat('4a4c52',0,.85,0,.8,5,.25),0)
    box((0,-8,-.02),(90,28,.1),brickmat('b9a896','a8978a','766c64',1.0,1.3,.9,True),0)
    box((0,8.5,.03),(90,5,.1),mat('3b3d44',0,.75,0,.6,9,.25),0)
    for i in range(-14,15): box((i*3,8.5,.1),(1.6,.18,.03),mat('f0c93a',.1),0)
    for yy in (6,11): box((0,yy,.15),(90,.35,.35),mat('b8b5ae',0,.8,0,.5,8),.06)
    box((0,12.4,.05),(90,2.6,.15),brickmat('9d9a96','8e8b88','66635f',1.0,1,.8,True),0)
    x=-28
    while x<28:
        w=rnd.uniform(5,7.5);building(x+w/2,front+3,w,rnd.uniform(7.5,12.5),4,rnd.randrange(6),night,rnd);x+=w+.25
    x=-42
    while x<42:
        w=rnd.uniform(5,8);building(x+w/2,front+17,w,rnd.uniform(13,27),4,rnd.randrange(6),night,rnd,False);x+=w+rnd.uniform(.4,2)
    for lx in (-11,-5.5,6,12): lamp(lx,5.6,night)
    car(-7.5,9.4,'d93a3a',night);car(8.5,7.6,'f2b81f',night);car(1.5,10,'2e7bd6',night)
    for i in range(crowd):
        cx=-15+30*(i+rnd.uniform(.1,.9))/crowd
        char(cx,rnd.uniform(11.6,12.8) if i%2 else rnd.uniform(*crowd_y),face=rnd.uniform(-1,1),tx=rnd.choice(['c1','c2','c3','c4','c5']),pants=rnd.choice(['2a3148','4a3a30','30343c','35557a']),
             hair=rnd.choice(['2a1a10','6b3f22','d9a441','111111','8a3a1f']),mood=rnd.choice(['happy','joy','happy','smug']),s=rnd.uniform(.72,.9),arms=(rnd.uniform(-.5,.5),rnd.choice([0,0,2.4,.6])))
    for i in range(70):
        box((rnd.uniform(-12,12),rnd.uniform(-10,5),.05),(.22,.14,.02),rnd.choice(['d9a03a','b8612e','8aa83c','d8d4cc']),0,None,(0,0,rnd.random()*3))
def bunting(z,y):
    cols=['e8364f','ffd23f','2fa8e0','5ac45a','b05ae0']
    for i in range(41):
        u=i/40;x=-13+26*u;zz=z-1.6*4*u*(1-u)
        prim('cone',(x,y,zz-.3),mat(cols[i%5],.35),(.3,.05,.6),rot=(math.pi,0,0),seg=3)
        box((x+.32,y,zz-.01),(.68,.04,.04),'222222',0)
def sky(top,hor,cloud,stars=False,amb=1.0):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background']
    tc=nt.nodes.new('ShaderNodeTexCoord');sep=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sep.inputs[0])
    mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs['From Max'].default_value=.55;nt.links.new(sep.outputs['Z'],mr.inputs['Value'])
    def mix(f,a,b):
        m=nt.nodes.new('ShaderNodeMix');m.data_type='RGBA';nt.links.new(f,m.inputs['Factor'])
        for sock,v in ((m.inputs[6],a),(m.inputs[7],b)):
            if isinstance(v,str): sock.default_value=lin(v)
            else: nt.links.new(v,sock)
        return m.outputs[2]
    base=mix(mr.outputs[0],hor,top)
    mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,2.6);nt.links.new(tc.outputs['Generated'],mp.inputs[0])
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.6;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.65;nt.links.new(mp.outputs[0],n.inputs['Vector'])
    cr=nt.nodes.new('ShaderNodeMapRange');cr.inputs['From Min'].default_value=.48;cr.inputs['From Max'].default_value=.68;nt.links.new(n.outputs['Fac'],cr.inputs['Value'])
    out=mix(cr.outputs[0],base,cloud)
    if stars:
        v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=90;nt.links.new(tc.outputs['Generated'],v.inputs['Vector'])
        sr=nt.nodes.new('ShaderNodeMapRange');sr.inputs['From Min'].default_value=.09;sr.inputs['From Max'].default_value=.03;nt.links.new(v.outputs['Distance'],sr.inputs['Value'])
        out=mix(sr.outputs[0],out,'ffffff')
    nt.links.new(out,bg.inputs['Color']);bg.inputs['Strength'].default_value=amb
def light(kind,energy,color,loc=(0,0,10),rot=(0,0,0),size=4):
    l=bpy.data.lights.new('l',kind);l.energy=energy;l.color=color
    if kind=='AREA': l.size=size
    if kind=='SUN': l.angle=.08
    o=bpy.data.objects.new('l',l);link(o);o.location=loc;o.rotation_euler=rot
def cam(pos,target,lens,focus,fstop=.35):
    ca=bpy.data.cameras.new('c');ca.lens=lens;ca.sensor_fit='VERTICAL';ca.sensor_height=36
    ca.dof.use_dof=True;ca.dof.focus_distance=(Vector(focus)-Vector(pos)).length;ca.dof.aperture_fstop=fstop
    c=bpy.data.objects.new('c',ca);link(c);c.location=pos;c.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=c
def day(): sky('2f78d8','bfe4ff','ffffff',amb=.85);light('SUN',3.6,(1,.93,.8),rot=(math.radians(48),math.radians(-32),0));light('AREA',300,(.8,.9,1),(5,-9,6),(1.35,0,.45),6)
# ---------- animasi ----------
from mathutils import Matrix
def ease(x): x=max(0,min(1,x));return x*x*(3-2*x)
def L(a,b,x): return tuple(p+(q-p)*ease(x) for p,q in zip(a,b))
def vis(o,on):
    o.hide_render=not on
    for c in o.children_recursive: c.hide_render=not on
def group(fn,*a):
    col=bpy.context.scene.collection;before=set(col.objects);fn(*a)
    new=[o for o in col.objects if o not in before and o.parent is None]
    c=Vector((a[-5] if fn is word else a[0], a[-4] if fn is word else a[1], a[-3] if fn is word else a[2]))
    g=empty(c)
    for o in new: o.parent=g;o.matrix_parent_inverse=Matrix.Translation(-c)
    return g
def W(t,x,y,z,c,size=1.2): return group(word,t,x,y,z,c,size)
def pop(g,t,at,off=1e9):
    on=at<=t<off;vis(g,on)
    if on: k=min(1,(t-at)/.35);k=1+.25*math.sin(k*math.pi) if k>=1 else ease(k)*1.15;g.scale=(k,k,k)
def bob(r,t,amp=.06,speed=3.2,phase=0,z=None):
    base=r.get('z',None)
    if base is None: r['z']=r.location.z;base=r.location.z
    r.location.z=(base if z is None else z)+abs(math.sin(t*speed+phase))*amp
def swing(r,t,amp=.5,speed=7):
    for i,(p,a) in enumerate(ARMS.get(r.name,[])): p.rotation_euler.x=a+math.sin(t*speed+i*math.pi)*amp
def arm(r,i,v): ARMS[r.name][i][0].rotation_euler.x=v
def legs(r,t,amp=.55,speed=6,phase=0):
    for i,p in enumerate(LEGS.get(r.name,[])): p.rotation_euler.x=math.sin(t*speed+phase+i*math.pi)*amp
def walk(r,t,amp=.55,speed=6,phase=0,bobamp=.06):
    """In-place walk cycle: legs alternate, arms counter-swing, body bobs on every step. Use it on any character that is standing or moving; never leave a walking character rigid."""
    legs(r,t,amp,speed,phase)
    for i,(p,a) in enumerate(ARMS.get(r.name,[])): p.rotation_euler.x=a-math.sin(t*speed+phase+i*math.pi)*amp*.8
    base=r.get('z',None)
    if base is None: r['z']=r.location.z;base=r.location.z
    r.location.z=base+abs(math.sin(t*speed+phase))*bobamp
def stride(r,t,frm,to,dur,amp=.55,steps=None,face=None,arc=0):
    """Walk a character from frm to to in dur seconds, legs and arms in the same rhythm as the ground speed, so the feet do not skate."""
    k=max(0,min(1,t/dur));x=ease(k)
    r.location.x=frm[0]+(to[0]-frm[0])*x;r.location.y=frm[1]+(to[1]-frm[1])*x
    if face is not None: r.rotation_euler.z=face
    d=math.hypot(to[0]-frm[0],to[1]-frm[1]);n=steps or max(2,round(d/1.1));sp=math.pi*n/dur
    legs(r,t,amp,sp)
    for i,(p,a) in enumerate(ARMS.get(r.name,[])): p.rotation_euler.x=a-math.sin(t*sp+i*math.pi)*amp*.8
    base=r.get('z',None)
    if base is None: r['z']=r.location.z;base=r.location.z
    r.location.z=base+abs(math.sin(t*sp))*.06
def point(r,i,t,at,dur=1.4,v=-1.4):
    """Raise one arm forward and hold it: 0 right, 1 left."""
    k=max(0,min(1,(t-at)/.25))*max(0,min(1,(at+dur-t)/.25));arm(r,i,v*k)
def nod(r,t,amp=.1,speed=9,phase=0):
    """Small head nod through the whole body; cheap agreement or listening beat."""
    base=r.get('rz',None)
    if base is None: r['rz']=r.rotation_euler.x;base=r.rotation_euler.x
    r.rotation_euler.x=base+abs(math.sin(t*speed+phase))*amp
def shiver(r,t,amp=.05,speed=26):
    """Tiny fast shake for cold, fear or crying."""
    base=r.get('sx',None)
    if base is None: r['sx']=r.location.x;base=r.location.x
    r.location.x=base+math.sin(t*speed)*amp
def look(a,b,ta,tb,x):
    c=bpy.context.scene.camera;p=Vector(L(a,b,x));q=Vector(L(ta,tb,x));c.location=p
    c.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler();c.data.dof.focus_distance=(q-p).length
def push(t,d,pos,tgt,amt=.14):
    p=Vector(pos);q=p+(Vector(tgt)-p)*amt;look(pos,tuple(q),tgt,tgt,t/d)
def base_cam(tgt=(0,0,5),lens=44): cam((0,-22,5.6),tgt,lens,(0,0,4),.5)
def noon(): day()
def grey():
    sky('6d86ad','cfd8e6','f4f6fa',amb=.8);light('SUN',2.2,(.9,.93,1),rot=(.8,-.5,0));light('AREA',350,(1,.95,.9),(-5,-9,7),(1.3,0,-.45),6)
def dusk():
    sky('35206e','ff9d6e','ffc9a0',amb=.8);light('SUN',2.6,(1,.7,.45),rot=(1,-.6,0));light('AREA',500,(1,.82,.5),(0,-7,9),(1,0,0),5)
def night():
    sky('070b24','283a72','3d4a7c',True,.9);light('SUN',1.2,(.5,.65,1),rot=(.8,-.5,0));light('AREA',700,(1,.66,.36),(-5,-7,8),(1.05,0,-.55),4);light('AREA',350,(.4,.55,1),(7,-4,6),(1.2,0,1.1),3)
def magic():
    sky('140a2e','6b2f7a','8b4a9c',True,.9);light('AREA',800,(1,.8,.4),(1,-4,11),(.6,0,0),4);light('AREA',400,(.45,.6,1),(-8,-6,5),(1.4,0,-.9),3);light('SUN',.8,(.8,.6,1),rot=(.8,.4,0))
def gold():
    sky('5a7fd0','ffb98a','fff0d8',amb=.85);light('SUN',3.4,(1,.72,.45),rot=(1.05,-.65,0));light('AREA',300,(1,.85,.75),(3,-9,6),(1.3,0,.3),6)
def sparks(n,cols,size=.13,seed=3):
    rnd=random.Random(seed);out=[]
    for i in range(n):
        o=box((0,0,-9),(size,size,size),mat(rnd.choice(cols),6),0)
        out.append((o,Vector((rnd.gauss(0,1),rnd.gauss(0,.5),rnd.gauss(0,1))),rnd.random()))
    return out
def burst(sp,c,t,at,spread=2.2,life=1.4):
    for o,v,r in sp:
        u=t-at;on=0<=u<life;o.hide_render=not on
        if on: o.location=Vector(c)+v*spread*ease(u/.7)+Vector((0,0,-2.5*u*u));o.rotation_euler=(u*5*r,u*3,r*6)
def snow(n=90,seed=1):
    rnd=random.Random(seed);out=[]
    for i in range(n):
        o=box((0,0,-9),(.07,.07,.07),mat('ffffff',2.5),0)
        out.append((o,rnd.uniform(-9,9),rnd.uniform(-7,8),rnd.uniform(8,14),rnd.uniform(.6,1.5)))
    return out
def snow_at(sp,t):
    for o,x,y,z0,spd in sp:
        z=z0-(t*spd)%(z0+2.5);o.location=(x,y,z);o.hide_render=False
def kneelers(spec):
    out=[]
    for x,y,f,tx in spec:
        out.append((char(x,y,face=f,tx=tx,mood='happy',s=.85,hair='3a2415'),char(x,y,face=f,tx=tx,mood='scared',s=.85,hair='3a2415',kneel=True)))
    return out
def kneel_at(ks,t,at):
    for i,(a,b) in enumerate(ks): k=t>=at+i*.12;vis(a,not k);vis(b,k)
CROWD=[(-3.6,-1.4,1,'c1'),(3.6,-1.2,-1,'c3'),(-4.8,2.5,.8,'c4'),(4.8,2.8,-.8,'c5'),(-2.4,4,.5,'c2'),(2.6,4.2,-.5,'c4')]

def setup_render(mode):
    sc=bpy.context.scene;r=sc.render
    W_,H_,fps={'cek':(360,640,24),'tes':(360,640,12),'final':(1080,1920,24),'cycles':(1080,1920,24)}[mode]
    if os.environ.get('PW'): W_=int(os.environ['PW']);H_=W_*16//9
    r.resolution_x,r.resolution_y,r.resolution_percentage=W_,H_,100
    sc.view_settings.view_transform='Standard'
    if mode=='cycles' or os.environ.get('CPU'):
        r.engine='CYCLES';c=sc.cycles;c.samples=int(os.environ.get('SP','48'));c.max_bounces=5;c.sample_clamp_indirect=4
        c.use_denoising=not os.environ.get('CPU')
        if not os.environ.get('CPU'):
            p=bpy.context.preferences.addons['cycles'].preferences
            for kind in ('OPTIX','CUDA'):
                try:
                    p.compute_device_type=kind;p.get_devices()
                    for dv in p.devices: dv.use=dv.type==kind
                    c.device='GPU';break
                except Exception as e: print(e)
    else:
        for eng in ('BLENDER_EEVEE','BLENDER_EEVEE_NEXT'):
            try: r.engine=eng;break
            except TypeError: pass
        try: sc.eevee.taa_render_samples=32 if mode=='final' else 8
        except AttributeError: pass
    r.use_persistent_data=True;r.image_settings.file_format='PNG'
    return fps
def run(SHOTS):
    args=sys.argv[sys.argv.index('--')+1:];mode=args[0]
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'frames_'+mode);os.makedirs(out,exist_ok=True)
    import time;start=time.time();done=0
    fps={'cek':24,'tes':12,'final':24,'cycles':24}[mode];total=int(SHOTS[-1][1]*fps)
    for si,(s,e,fn,kw) in enumerate(SHOTS):
        f0,f1=math.ceil(s*fps),math.ceil(e*fps)
        pick=os.environ.get('SHOTS')
        if pick and str(si+1) not in pick.split(','): continue
        frames=[(f0+f1)//2] if mode=='cek' else list(range(f0,min(f1,total)))
        name=lambda f:os.path.join(out,f'c{si:03d}.png' if mode=='cek' else f'{f:05d}.png')
        todo=[f for f in frames if not os.path.exists(name(f))]
        if not todo: continue
        print(f'=== Adegan {si+1}/{len(SHOTS)}: {fn.__name__} ({len(todo)} frame)',flush=True)
        bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();ME.clear();ARMS.clear();LEGS.clear()
        setup_render(mode);anim=fn(e-s,**kw)
        for f in todo:
            anim(f/fps-s)
            tmp=name(f)+'.part.png';bpy.context.scene.render.filepath=tmp;bpy.ops.render.render(write_still=True);os.replace(tmp,name(f))
            done+=1
            if mode!='cek' and done%24==0:
                left=(total-f-1)*(time.time()-start)/done;print(f'>>> frame {f+1}/{total}, sisa kira-kira {int(left//60)} menit',flush=True)
