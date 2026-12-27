"""Contoh kode per bagian. Salin fungsi yang cocok ke episode.py lalu ubah warna, ukuran, jumlah.
Render contoh:  CPU=1 blender -b -P templates/blocks.py -- <folder_tex> <folder_hasil>"""
import os,sys,random,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','scripts'))
import engine
from engine import *

def gedung():    # building(x, y, lebar, tinggi, tebal, gaya 0-5, malam, acak, ada_toko)
    r=random.Random(2)
    for x,h,st in ((-6,11,0),(0,13,1),(6,10,3)): building(x,0,5.8,h,4,st,False,r)
    cam((3,-32,8),(0,0,6.5),50,(0,-2,6))
def tekstur():   # brickmat(warna1, warna2, semen, skala, lebar_bata, tinggi_bata, di_lantai) | mat(warna, bump=, scale=, var=)
    box((-2.2,0,3),(4,1,5),brickmat('b5563f','a3452f','e6d7c3',1,.8,.32),.1)
    box((2.2,0,3),(4,1,5),mat('4a4c52',0,.85,0,.8,5,.25),.1)
    box((0,-4,0),(12,7,.1),brickmat('b9a896','a8978a','766c64',1,1.3,.9,True),0)
    cam((0,-18,7),(0,-1,2.3),50,(0,0,3))
def pohon():     # tree(x, y, skala, seed)
    tree(0,0,1,1);cam((0,-20,6),(0,0,4),48,(0,0,4))
def bangku():    # bench(x, y)
    bench(0,0);cam((6,-18,8),(0,0,1.8),50,(0,0,2))
def jalanan():   # car(x, y, warna, malam) dan lamp(x, y, malam)
    car(-.8,0,'d93a3a',False);lamp(3.4,1,False);cam((4,-19,7),(.5,0,2.6),50,(0,0,1))
def karakter():  # char(x, y, tx=baju di cast.json, mood=, arms=(kiri,kanan), kneel=, extra=, who=)
    for x,tx,m,who in ((-2.3,'me','joy','f'),(0,'mom','sad','f'),(2.3,'van','angry','v')):
        char(x,0,tx=tx,mood=m,who=who,hair='f0c84a' if who=='v' else '4a2b18')
    cam((0,-17,4.5),(0,0,2.8),55,(0,0,3))
def kotak_kata():  # word(teks, x, y, z, warna, ukuran) dan lockbar(x, y, z) untuk kotak terkunci yang retak
    word('ERASER',0,0,6.2,'c4cddc',1);lockbar(0,0,2.6);cam((0,-23,4.3),(0,0,4),52,(0,0,4))
def mahkota():   # crown(tinggi_kepala, parent)
    crown(0,empty((0,0,0)));cam((0,-6.5,3),(0,0,1.25),60,(0,-.6,1))

def rumah_dalam():  # interior rumah: lantai, dinding, jendela, meja, kursi, sofa, TV, lampu, tanaman
    wood=mat('8a5a2c',0,.6,0,.5,3,.3); wall=mat('e8dcc8',0,.85,0,.3,6,.15)
    box((0,0,-.1),(14,10,.2),brickmat('b9a896','a8978a','766c64',1,1.3,.9,True),0)
    box((0,5,3),(14,.3,6),wall,.05); box((-7,0,3),(.3,10,6),wall,.05); box((7,0,3),(.3,10,6),wall,.05)
    box((2.5,4.85,3.4),(2.6,.15,2.2),mat('6b4a2a',0,.5),.06); box((2.5,4.8,3.4),(2.2,.1,1.8),mat('9fd0e8',1.2,.1,.4),0)
    box((2.5,4.75,3.4),(.08,.06,1.8),mat('6b4a2a',0,.5),0); box((2.5,4.75,3.4),(2.2,.06,.08),mat('6b4a2a',0,.5),0)
    box((0,.6,.03),(6,4,.06),brickmat('a3452f','8f3a26','e6d7c3',1,.6,.25,True),0)
    box((0,1.4,1.5),(3,1.6,.16),wood,.06)
    for dx in (-1.3,1.3):
        for dy in (0.8,2.0): prim('cyl',(dx,dy,.75),wood,(.09,.09,1.5),seg=10)
    for cx in (-1.1,1.1):
        box((cx,.2,.9),(.9,.9,.12),wood,.05)
        for dx in (-.35,.35):
            for dy in (-.35,.35): prim('cyl',(cx+dx,.2+dy,.45),wood,(.06,.06,.9),seg=8)
        box((cx,.62,1.5),(.9,.12,1.1),wood,.05)
    box((-5.2,1,0.8),(2.6,1.4,1.0),mat('3f5a8a',0,.8),.15); box((-5.2,1.7,1.5),(2.6,.5,1.4),mat('3f5a8a',0,.8),.15)
    box((-5.9,1,1.35),(.5,1.4,.9),mat('3f5a8a',0,.8),.15); box((-4.5,1,1.35),(.5,1.4,.9),mat('3f5a8a',0,.8),.15)
    box((-5.6,.6,1.45),(.8,.7,.25),mat('d9a868',0,.8),.1); box((-4.8,1.3,1.45),(.8,.7,.25),mat('c95a5a',0,.8),.1)
    box((5.6,2.2,.8),(1.6,1.2,1.6),mat('2b2f38',0,.5),.08); box((5.6,2.2,2.4),(.25,2.6,1.6),mat('101216',0,.3),.05)
    box((5.45,2.2,2.4),(.06,2.3,1.3),mat('3a6a8a',1.6,.1),0)
    prim('cyl',(0,0,5.6),mat('232830',0,.4,1),(.05,.05,1.2),seg=8); prim('ball',(0,0,4.9),mat('ffd27a',5,.2),(.35,.35,.35))
    light('AREA',260,(1,.85,.6),(0,-2,5),(1.25,0,.35),5); light('AREA',180,(.75,.85,1),(2.5,3,3.4),(1.35,0,-.2),3)
    prim('cyl',(-6.2,-2,.5),mat('b5563f',0,.7),(.4,.4,1),seg=12)
    for i in range(7): prim('ball',(-6.2+random.uniform(-.4,.4),-2+random.uniform(-.4,.4),1.5+random.uniform(0,.7)),mat('3f8f3f',0,.7),(.4,.4,.34))
    box((-3,4.85,4),(1.4,.1,1),mat('6b4a2a',0,.5),.05); box((-3,4.8,4),(1.1,.06,.7),mat('d9a868',0,.6),0)
    cam((0,-8.5,3.2),(0,1.2,2.0),38,(0,1.2,2))
def rumah_luar():  # fasad rumah bata, atap, pintu, jendela, halaman, pagar, pohon
    wall=brickmat('b5563f','a3452f','e6d7c3',1,.8,.32); trim=mat('e6d7c3',0,.7)
    box((0,0,-.55),(60,60,1),mat('4a4c52',0,.85,0,.8,5,.25),0)
    box((0,-6,-.02),(60,26,.1),mat('4f8f3f',0,.8,0,.6,4,.25),0)
    box((0,4,3),(12,6,6),wall,.06)
    prim('cone',(0,4,7.4),mat('8a3a2a',0,.6),(8.6,8.6,2.6),seg=4,rot=(0,0,math.pi/4))
    box((0,.95,1.6),(1.6,.2,3.2),mat('6b4a2a',0,.5),.06); prim('ball',(.55,.8,1.6),mat('ffd23f',0,.2,1),(.09,.09,.09))
    box((0,.9,3.4),(2.2,.3,.3),trim,.06)
    for dx in (-3.4,3.4):
        box((dx,.95,3.2),(1.8,.2,1.8),trim,.06); box((dx,.9,3.2),(1.5,.1,1.5),mat('33587d',0,.07,.75),0)
        box((dx,.85,3.2),(.06,.06,1.5),trim,0); box((dx,.85,3.2),(1.5,.06,.06),trim,0)
    box((0,-4,.02),(2.4,10,.08),brickmat('b9a896','a8978a','766c64',1,1.1,.8,True),0)
    for side in (-1,1):
        for i in range(9): prim('cyl',(side*(2.2+i*1.4),-4,.5),mat('e8e2d8',0,.7),(.08,.08,1),seg=8)
        box((side*8,-4,0.9),(11,.12,.12),mat('e8e2d8',0,.7),0)
    tree(-6,1,1.1,3); tree(6.5,.5,.9,5); lamp(-4.5,-2,False)
    day(); cam((0,-16,4.6),(0,1,3),42,(0,1,3))
def drumband():  # barisan drum band: pendrum, pembaru bendera, spanduk, confetti
    box((0,0,-.55),(80,80,1),mat('4a4c52',0,.85,0,.8,5,.25),0)
    box((0,-8,-.02),(60,26,.1),brickmat('b9a896','a8978a','766c64',1,1.3,.9,True),0)
    rnd=random.Random(7)
    for r in range(3):
        for i in range(6):
            x=-5+i*2+r*.6; y=2+r*1.7
            char(x,y,tx=rnd.choice(['c1','c2','c3','c4','c5']),mood='joy',s=.85,arms=(0,1.6),hair=rnd.choice(['2a1a10','6b3f22','d9a441','111111']))
            prim('cyl',(x,y-.55,1.5),mat('d93a3a',0,.35),(.45,.45,.35),rot=(math.pi/2,0,0),seg=16)
            prim('cyl',(x,y-.55,1.5),mat('f0e2c8',0,.6),(.46,.46,.06),rot=(math.pi/2,0,0),seg=16)
    for x in (-7.5,7.5):
        char(x,1.5,face=.3 if x<0 else -.3,tx='c2',mood='happy',s=.9,arms=(0,2.4))
        prim('cyl',(x+(.4 if x<0 else -.4),1.2,3),mat('6b4a2a',0,.5),(.05,.05,3),seg=8)
        box((x+(1.1 if x<0 else -1.1),1.2,4),(1.4,.08,.9),mat('e8364f' if x<0 else '2fa8e0',.3),0)
    box((0,6.5,4.6),(7,.2,1.4),mat('1f2233',0,.4),.08); text('BAND',(0,6.35,4.6),mat('ffd23f',.7),.9,.05)
    for dx in (-3.6,3.6): char(dx,6.8,tx='c3',mood='smug',s=.9,arms=(0,2.2))
    bunting(9,3); day(); cam((0,-14,4.2),(0,2,3),42,(0,2,3))
def pasar():  # pasar: 3 lapak berkanopi garis, buah, peti, juru jaja dan pembeli
    box((0,0,-.55),(80,80,1),mat('4a4c52',0,.85,0,.8,5,.25),0)
    box((0,-8,-.02),(60,26,.1),brickmat('b9a896','a8978a','766c64',1,1.3,.9,True),0)
    rnd=random.Random(11)
    for x,aw in ((-5,('d9364a','fff4e6')),(0,('2f9a7a','fff4e6')),(5,('2f63b8','ffe08a'))):
        box((x,2,1.1),(3.4,1.6,2.2),mat('8a5a2c',0,.6,0,.5,3,.3),.06)
        for dx in (-1.6,1.6):
            for dy in (1.3,2.7): prim('cyl',(x+dx,dy,2.2),mat('6b4a2a',0,.5),(.07,.07,4.4),seg=8)
        for i in range(6): box((x-1.7+(i+.5)*3.4/6,1.1,4.3),(3.4/6,1.6,.12),aw[i%2],.02,None,(.35,0,0))
        for i in range(10): prim('ball',(x-1.3+rnd.uniform(0,2.6),1.6+rnd.uniform(-.3,.3),2.4),mat(rnd.choice(['e8506a','ffd23f','6cbf4a','ff9a2e']),0,.5),(.16,.16,.16))
        char(x,3.2,face=math.pi,tx='c1',mood='happy',s=.85,arms=(0,1.2))
    char(-2.5,-.5,face=.4,tx='c3',mood='happy',s=.85); char(2.5,-.8,face=-.4,tx='c4',mood='joy',s=.85,arms=(0,.6))
    char(.5,-2.5,face=.2,tx='c5',mood='happy',s=.85)
    day(); cam((0,-13,4.4),(0,1.5,2.6),42,(0,1.5,2.6))

BLOCKS=(gedung,tekstur,pohon,bangku,jalanan,karakter,kotak_kata,mahkota,rumah_dalam,rumah_luar,drumband,pasar)
tex,out=sys.argv[sys.argv.index('--')+1:]
engine.D=os.path.join(os.path.abspath(tex),'')
for i,fn in enumerate(BLOCKS):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();ME.clear();ARMS.clear()
    engine.setup_render('cek');day();box((0,0,-.6),(80,80,1),mat('8f8a84',0,.9,0,.6,4,.2),0);fn()
    r=bpy.context.scene.render;r.resolution_x=r.resolution_y=400
    r.filepath=os.path.join(os.path.abspath(out),f'{i}_{fn.__name__}.png');bpy.ops.render.render(write_still=True)
