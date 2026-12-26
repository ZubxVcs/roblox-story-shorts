import os,sys,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *

VAN=dict(tx='van',who='v',hair='f0c84a')
MOM=dict(tx='mom',hair='5a2f1c',extra=('bun',))
GUARD=dict(tx='guard',pants='1c1c26',hair='14100e',mood='angry',extra=('spear','armor'),s=.9,shoe='22242c')
def KING(**k): d=dict(VAN,extra=('crown','cape'),s=1.12);d.update(k);return d
def intro(d):
    noon();city(False,4);bunting(12,4);base_cam()
    kids=[char(x,-.5,face=-x*.1,tx=c,mood='joy',s=.8) for x,c in ((-2.6,'c1'),(0,'me'),(2.6,'c3'))]
    ws=[W(n,x,-.5,z,c,.62) for n,x,z,c in (('FIRE',-2.6,6.3,'ff7a2a'),('?',0,7.4,'c4cddc'),('DOCTOR',2.6,6.3,'5fe39a'))]
    def a(t):
        for i,r in enumerate(kids): bob(r,t,.18,4,i)
        for i,g in enumerate(ws): pop(g,t,1+i*.5)
        look((0,-26,14),(0,-22,5.6),(0,3,8),(0,0,4.8),t/3.2)
    return a
def powers(d):
    noon();city(False,4);bunting(12,4);base_cam()
    f=char(-2,0,face=.3,tx='c1',mood='joy',s=.85,arms=(0,1.6));doc=char(2,0,face=-.3,tx='c3',mood='happy',s=.85,arms=(1.5,0))
    a1=W('FIRE',-2,0,6.6,'ff7a2a',.7);a2=W('DOCTOR',2,0,6.6,'5fe39a',.7);fire=sparks(60,['ff7a2a','ffd23f','ff3b1f'],.2);heal=sparks(40,['5fe39a','d8ffe8'],.16,8)
    def a(t):
        pop(a1,t,.1);pop(a2,t,d*.45);bob(f,t);bob(doc,t)
        burst(fire,(-.7,-1.2,3.8),t%1.0,0,.6,1.0)
        burst(heal,(1.2,-1.2,3.8),(t-d*.45)%1.2 if t>d*.45 else -1,0,.7,1.2)
        push(t,d,(0,-21,5.4),(0,0,4.6))
    return a
def birthday(d,crack=None):
    noon();city(False,4);bunting(12,4);base_cam()
    me=char(-1.5,-.5,tx='me',mood='joy',s=.85);mom=char(2.3,.3,face=-.3,mood='happy',arms=(1.35,1.35),**MOM)
    for i,(rad,zz,c) in enumerate(((.8,2.9,'f48fb1'),(.55,3.35,'fff1d6'))): prim('cyl',(1.7,-1.35,zz),mat(c,0,.4),(rad,rad,.5))
    for dx in (-.3,0,.3): prim('cyl',(1.7+dx,-1.35,3.8),mat('4fb0ff'),(.05,.05,.45));prim('ball',(1.7+dx,-1.35,4.1),mat('ffb020',8),(.08,.08,.14))
    bar=group(lockbar,-.6,-.2,7.8);sp=sparks(90,['fff2b0','ffffff','ffc43a'])
    def a(t):
        bob(me,t,.12);pop(bar,t,0)
        if t<d-.6: bar.location.x=-.6+math.sin(t*30)*.02*(t/d)**3*6
        burst(sp,(-.6,-.8,7.8),t,d-.6)
        push(t,d,(0,-23,5.6),(0,0,5.6))
    return a
def gotword(d):
    grey();city(False,11);base_cam()
    me=char(0,-.5,tx='me',mood='sad',s=.85);g=W('ERASER',0,0,7.2,'c4cddc',1.0);sp=sparks(60,['ffffff','c4cddc'])
    def a(t):
        pop(g,t,.05);burst(sp,(0,-.5,7.2),t,.05);me.rotation_euler.z=math.sin(t*5)*.18
        push(t,d,(0,-21,5.6),(0,0,5.6),.22)
    return a
def laugh(d):
    grey();city(False,11);base_cam()
    me=char(0,-.5,tx='me',mood='sad',s=.85);W('ERASER',0,0,7.2,'c4cddc',1.0)
    ks=[char(x,y,face=.45 if x<0 else -.45,tx=c,mood='joy',s=.85,arms=(0,1.5),hair=h) for x,y,c,h in ((-3.6,1,'c1','2a1a10'),(3.6,1.5,'c2','d9a441'),(-5,4,'c4','6b3f22'),(5,4.5,'c3','111111'))]
    chalk=[box((0,0,-9),(.7,.18,.18),mat('ffffff',.4),.08) for i in range(4)]
    def a(t):
        for i,r in enumerate(ks): bob(r,t,.3,8,i)
        for i,c in enumerate(chalk):
            u=((t-1.2-i*.7)/.6);vis(c,0<=u<=1)
            c.location=L((-3.4 if i%2==0 else 3.4,0,4.6),(0,-1.2,4),u);c.location.z+=math.sin(max(0,min(1,u))*math.pi)*1.5;c.rotation_euler.y=u*9
        push(t,d,(0,-22,6),(0,0,4.6))
    return a
def fakesmile(d):
    grey();city(False,11);base_cam()
    me=char(0,-.5,tx='me',mood='sad',s=.85);W('ERASER',0,0,7.2,'c4cddc',.8)
    def a(t): me.location.z=abs(math.sin(t*9))*.05*(t<1);push(t,d,(0,-15,5),(0,-.5,4.6),.3)
    return a
def vkid(d):
    dusk();city(False,7,crowd=10);base_cam((0,0,6),40)
    me=char(-3,-1,face=.5,tx='me',mood='happy',s=.85);v=char(.6,0,mood='happy',s=.85,**VAN)
    bar=group(lockbar,.3,-.2,8.0)
    w=W('KING',.3,0,8.4,'ffc52e',1.7);sp=sparks(120,['ffd860','fff2b0','ff9a2e'],.18)
    hit=d-.9
    def a(t):
        pop(bar,t,0,hit);pop(w,t,hit);burst(sp,(.3,-.8,8),t,hit,3)
        v.location.z=ease((t-hit)/.9)*.5
        look((0,-22,4),(0,-19,2.6),(0,0,5.6),(0,0,6.2),t/d)
        if 0<=t-hit<.5: bpy.context.scene.camera.location.x+=math.sin(t*60)*.25*(1-(t-hit)/.5)
    return a
def allkneel(d):
    dusk();city(False,7,crowd=6);base_cam((0,0,6),40)
    char(0,.5,mood='smug',s=.95,**VAN);W('KING',0,.6,8.6,'ffc52e',1.6);ks=kneelers(CROWD)
    def a(t): kneel_at(ks,t,.2);look((0,-18,2.6),(0,-25,6),(0,0,5.6),(0,0,4.8),t/d)
    return a
def leaves(d):
    grey();city(False,9,crowd=8);tree(-6.4,3.2,1.05,1);bench(0,.6);base_cam()
    me=char(-2,.6,tx='me',mood='sad',kneel=True,s=.85);me.location.z=1.25
    v=char(.6,-.6,mood='smug',s=.85,**VAN);w=W('KING',.6,-.6,6.6,'ffc52e',.8)
    def a(t):
        u=max(0,(t-1.2)/(d-1.2));v.location.x=.6+u*9;v.location.y=-.6+u*3;v.rotation_euler.z=ease((t-.9)/.5)*1.35
        bob(v,t if t>1.2 else 0,.2,7);swing(v,t,.6 if t>1.2 else 0);w.location.x=v.location.x;w.location.y=v.location.y
        push(t,d,(0,-21,6),(-1,0,4),.18)
    return a
def rules(d):
    dusk();city(False,7,crowd=4);base_cam((0,0,6),40)
    for i,(z,wd) in enumerate(((.3,7),(.8,5.6),(1.3,4.4))): box((0,.8,z),(wd,3.4-i*.5,.55),mat('8a1526',0,.5),.1)
    box((0,2.0,3.8),(3.4,.5,4.8),mat('f2be37',0,.25,1),.2)
    for dx in (-1.7,1.7): prim('cyl',(dx,2,3.8),mat('f2be37',0,.25,1),(.28,.28,5.2));prim('ball',(dx,2,6.6),mat('e0103a',1),(.4,.4,.4))
    r=char(0,.5,z=1.5,mood='smug',**KING());W('KING',0,.6,9.4,'ffc52e',1.4);ks=kneelers([c for c in CROWD if c[1]<3])
    def a(t):
        kneel_at(ks,t,d*.55);arm(r,1,1.6*ease((t-d*.5)/.4))
        look((5,-23,6),(-3,-20,5),(0,0,5),(0,0,5),t/d)
    return a
def guards(d):
    night();city(True,21,crowd=0);base_cam((0,0,4.6))
    door=[box((x,5.2,2.6),(1.8,.3,5.2),mat('6b4226',0,.6,0,.5,4,.3),.08) for x in (-.95,.95)]
    gs=[char(x,y,**GUARD) for x,y in ((-6,3.5),(-3.9,5),(4.4,5),(6.6,3.5),(-2,6),(2.4,6.2))]
    v=char(0,2,mood='angry',**KING());W('KING',0,2,9.2,'ffc52e',1.1);me=char(2.9,-2.4,face=-.55,tx='me',mood='scared')
    sp=sparks(70,['ffd860','ff9a2e','ffffff'])
    hit=d*.66
    def a(t):
        u=ease(t/hit)
        for i,g in enumerate(gs): g.location.y=(3.5 if i in(0,3) else 5.6)+6*(1-u);bob(g,t if u<1 else 0,.25,8,i)
        v.location.y=2+6*(1-u)
        k=ease((t-hit)/.25)
        for i,o in enumerate(door):
            s=-1 if i==0 else 1;o.location=(s*(.95+4*k),5.2-7*k,2.6-1.9*k);o.rotation_euler=(1.4*k,0,s*k)
        burst(sp,(0,3,3),t,hit,3)
        push(t,d,(3,-22,7),(0,1,4))
        if 0<=t-hit<.5: bpy.context.scene.camera.location.z+=math.sin(t*70)*.3*(1-(t-hit)/.5)
    return a
def invade(d,fall=None,tgt='mom'):
    night();city(True,21,crowd=0);base_cam((0,0,4.6))
    for x,y in ((-6,3.5),(-3.9,5),(4.4,5),(6.6,3.5),(-2,6),(2.4,6.2)): char(x,y,**GUARD)
    v=char(.8,1.4,mood='angry',arms=(0,0),**KING());W('KING',.8,1.4,9.2,'ffc52e',1.15)
    up=char(-2.7,-1.6,face=.6,mood='sad',**MOM);dn=char(-2.7,-1.6,face=.6,mood='sad',kneel=True,**MOM)
    me=char(2.9,-2.4,face=-.55,tx='me',mood='scared')
    def a(t):
        down=fall is not None and t>=d*fall;vis(up,not down);vis(dn,down)
        arm(v,1,1.55*ease((t-.4)/.4))
        if fall is None: up.location.x=-2.7+math.sin(t*14)*.04;swing(up,t,.25,4);push(t,d,(-2,-21,6),(-1,0,4))
        else: push(t,d,(3,-22,7),(0,0,4),.2)
    return a
def bend(d):
    night();city(True,21,crowd=0);base_cam((0,0,4.6))
    for x,y in ((-5,4),(5,4)): char(x,y,**GUARD)
    v=char(1.8,2.4,face=-.2,mood='angry',arms=(0,1.55),**KING());W('KING',1.8,2.4,9.2,'ffc52e',1.15)
    me=char(-1.6,-2,face=.3,tx='me',mood='scared');dn=char(-2.7,.5,face=.6,mood='sad',kneel=True,**MOM)
    def a(t):
        k=ease(t/min(2,d));me.location.z=-.8*k;me.rotation_euler.x=.12*k;me.location.x=-1.6+math.sin(t*25)*.05
        look((-3,-20,9),(-1,-13,6),(0,0,3.5),(1,1,7.5),(t-d*.35)/(d*.6))
    return a
def idea(d):
    magic();city(True,33,crowd=6);base_cam((0,0,6))
    char(2.2,1.2,mood='smug',**KING());W('KING',1.6,.6,9.2,'ffc52e',1.45)
    me=char(-1.8,-1.6,face=.35,tx='me',mood='happy');sp=sparks(30,['fff2b0','ffd54a'])
    def a(t):
        burst(sp,(1.6,-.4,9.2),t%1.4,0,1.6,1.4)
        look((-4,-17,6),(-1,-15,7),(0,0,5),(1.4,0,8.2),t/d)
    return a
def erase(d,marks):
    magic();city(True,33,crowd=8);base_cam((0,0,6))
    v=char(2.2,1.2,mood='scared',**KING());ws=[W(s,2.2,.6,9.2,'ffc52e',1.45) for s in ('KING','ING','NG','G')]
    me=char(-1.8,-1.6,face=.35,tx='me',mood='angry');sp=[sparks(70,['ffd54a','fff2b0','ff9a2e'],.14,i) for i in range(4)]
    def a(t):
        j=sum(t>=m for m in marks)
        for i,g in enumerate(ws): vis(g,i==j)
        for i,m in enumerate(marks): burst(sp[i],(.4+i*.7,-.8,9.2),t,m,1.6)
        me.location.z=1.5*ease(t/.8)+math.sin(t*3)*.15
        near=max([max(0,1-abs(t-m)/.3) for m in marks]);arm(me,1,2.2+.6*near)
        arm(v,0,2.6*ease((t-marks[0])/.4));arm(v,1,2.6*ease((t-marks[0])/.4))
        push(t,d,(0,-23,5.8),(0,0,6.2),.16)
    return a
def free(d):
    night();city(True,21,crowd=6);base_cam((0,0,5))
    v=char(1.8,.8,mood='scared',**KING());me=char(-.6,-1.4,face=.3,tx='me',mood='happy')
    pairs=[(char(x,y,kneel=True,**k),char(x,y,**k)) for x,y,k in ((-3.4,-.4,dict(MOM,mood='happy')),(-5.4,3.5,GUARD),(5.2,3.5,GUARD))]
    def a(t):
        for i,(dn,up) in enumerate(pairs): on=t>1+i*.6;vis(dn,not on);vis(up,on)
        push(t,d,(0,-25,7),(0,0,4),.16)
    return a
def cry(d):
    night();city(True,21,crowd=4);base_cam((0,0,4))
    v=char(1.4,0,face=-.35,mood='sad',kneel=True,extra=('cape',),**VAN);me=char(-2.2,0,face=.4,tx='me',mood='sad')
    tear=sparks(14,['6fc4ff'],.14,5);cr=empty((2.6,-1.6,.6),rot=(0,.5,0));
    col=bpy.context.scene.collection;before=set(col.objects);crown(-.86,cr)
    def a(t):
        v.location.z=abs(math.sin(t*7))*.06
        for i,(o,vv,r) in enumerate(tear):
            u=(t+i*.21)%1.4;o.location=(1.4+(-.35 if i%2 else .2),-.85,3.6-u*u*1.6);o.hide_render=u>1.1
        push(t,d,(0,-20,7),(0,0,3.4),.25)
    return a
def chalk(d,write=None):
    magic();city(True,33,crowd=4);base_cam((0,0,4.5))
    v=char(1.7,0,face=-.45,mood='sad',kneel=True,extra=('cape',),**VAN);me=char(-1.9,0,face=.45,tx='me',mood='happy',arms=(0,0))
    c=box((0,0,-9),(1,.22,.22),mat('ffffff',.6),.1)
    board=box((0,-1.4,6.6),(5,.2,2),mat('1d2b25',0,.8),.1)
    letters=[text(ch,(-1.75+i*.7,-1.6,6.6),mat('ffffff',1.2),1.0,.05) for i,ch in enumerate('FRIEND')]
    def a(t):
        if write is None:
            vis(board,False)
            for l in letters: l.hide_render=True
            arm(me,1,1.3*ease(t/.6));c.location=L((-.4,-1.2,3.4),(.8,-1.2,3.3),(t-.8)/1.2);push(t,d,(0,-21,6),(0,0,3.8),.18)
        else:
            vis(board,True);n=int(max(0,t-.5)/((d*write-.5)/6))
            for i,l in enumerate(letters): l.hide_render=i>=n
            k=min(n,5);c.location=(-1.75+k*.7,-1.9,6.2+math.sin(t*22)*.18*(n<6));c.rotation_euler.y=.8
            push(t,d,(0,-20,6),(0,0,5),.14)
    return a
def friend(d):
    gold();city(False,9,crowd=8);base_cam()
    v=char(1.7,0,face=-.35,mood='happy',**VAN);me=char(-1.7,0,face=.35,tx='me',mood='joy')
    g=W('FRIEND',1.9,0,7.4,'5fe39a',.75);W('ERASER',-2,0,8.6,'c4cddc',.66);sp=sparks(80,['5fe39a','ffd54a','ffffff'])
    def a(t):
        pop(g,t,.1);burst(sp,(1.9,-.6,7.4),t,.1);bob(v,t,.15);bob(me,t,.15,3.2,1);push(t,d,(0,-21,5.6),(0,0,5.4))
    return a
def ending(d):
    gold();city(False,9,crowd=14);tree(-6.4,3.2,1.05,1);tree(6.6,3.6,.95,2);bench(0,0);base_cam()
    rs=[]
    for x,f,k in ((-1.9,.22,dict(tx='me',mood='joy')),(1.9,-.22,dict(mood='happy',**VAN))):
        r=char(x,.1,face=f,kneel=True,**k);r.location.z=1.25;rs.append(r)
        for dx in (-.5,.5): box((dx,-.55,0),(.96,.8,1.3),mat('2a3148',0,.85),.1,r);box((dx,-.65,-.75),(1,1.1,.4),mat('e8e8ee'),.14,r)
    W('ERASER',-2.15,0,8.6,'c4cddc',.66);W('FRIEND',2.15,0,7.3,'5fe39a',.66)
    def a(t):
        for i,r in enumerate(rs): r.rotation_euler.y=math.sin(t*4+i*2)*.03
        look((0,-18,5),(0,-26,9),(0,0,4.6),(0,0,6),t/d)
    return a
# (mulai, selesai, fungsi, argumen)
SHOTS=[(0,5.9,intro,{}),(5.9,12.9,powers,{}),(12.9,20.2,birthday,{}),(20.2,21.0,gotword,{}),(21.0,25.9,laugh,{}),(25.9,29.2,fakesmile,{}),
(29.2,36.3,vkid,{}),(36.3,39.8,allkneel,{}),(39.8,44.7,leaves,{}),(44.7,52.8,rules,{}),(52.8,57.8,guards,{}),(57.8,66.4,invade,{}),
(66.4,73.4,invade,{'fall':.28}),(73.4,80.9,bend,{}),(80.9,83.1,idea,{}),(83.1,94.2,erase,{'marks':[2.9,7.6,9.0,10.1]}),(94.2,102.2,free,{}),
(102.2,113.3,cry,{}),(113.3,118.4,chalk,{}),(118.4,122.4,chalk,{'write':.95}),(122.4,125.2,friend,{}),(125.2,132.5,ending,{})]

run(SHOTS)
