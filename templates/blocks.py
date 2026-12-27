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

def kuda(x=0,y=0,s=1):  # kuda kotak-kotak: badan, leher, kepala, telinga, 4 kaki, surai, ekor, selimut
    r=empty((x,y,0)); r.scale=(s,s,s)
    coat=mat('e9e4dc',0,.6); dark=mat('3a2a1c',0,.7); hoof=mat('2b2f38',0,.6)
    box((0,0,1.9),(2.6,1.1,1.1),coat,.2,r)
    box((1.15,0,2.5),(.55,.8,1.2),coat,.18,r,(0,.35,0))
    box((1.55,0,3.05),(.95,.55,.6),coat,.16,r,(0,.15,0))
    for dy in (-.18,.18): prim('cone',(1.42,dy,3.42),coat,(.12,.12,.26),r,seg=6)
    for dx in (-.95,.95):
        for dy in (-.38,.38):
            prim('cyl',(dx,dy,.95),coat,(.18,.18,1.0),r,seg=10); prim('cyl',(dx,dy,.1),hoof,(.22,.22,.2),r,seg=10)
    for i in range(5): box((1.02+i*.1,0,3.2-i*.1),(.14,.5,.2),dark,.05,r)
    box((-1.35,0,2.2),(.2,.4,1.0),dark,.06,r,(0,-.4,0))
    box((0,0,2.5),(1.2,1.25,.14),mat('7a4a2a',0,.6),.06,r)
    return r
def kamar_tidur():  # kamar tidur: kasur, selimut, bantal, jendela bersalju, nakas+lampu, lemari, karpet, lukisan
    wood=mat('8a5a2c',0,.6,0,.5,3,.3); wall=mat('e6dcc8',0,.85,0,.3,6,.15)
    box((0,0,-.1),(12,10,.2),wood,.02)
    box((0,4.5,2.6),(12,.3,5.2),wall,.04); box((-6,0,2.6),(.3,9,5.2),wall,.04); box((6,0,2.6),(.3,9,5.2),wall,.04)
    box((-2.4,4.32,2.9),(2.4,.15,2.0),mat('6b4a2a',0,.5),.05)
    box((-2.4,4.24,2.9),(2.0,.1,1.6),mat('8fb6d8',0,.1),0)
    for i in range(8): prim('ball',(-3.3+i*.26,4.3,2.15),mat('ffffff',1.2,.4),(.22,.2,.14))
    box((1.6,1.5,.9),(3.8,2.8,.55),wood,.12)
    box((1.6,1.5,1.35),(3.5,2.4,.4),mat('dfe6f2',0,.85),.1)
    box((1.6,3.2,1.62),(2.4,1.0,.26),mat('ffffff',0,.9),.13)
    box((1.6,1.4,1.7),(3.5,2.0,.18),brickmat('e8b7c4','f3dfe6','ffffff',1,.45,.24,True),.06)
    box((-.4,.1,2.3),(.2,2.9,2.0),wood,.06)
    box((-1.5,2.6,.8),(.95,.95,1.4),wood,.06)
    prim('cyl',(-1.5,2.6,1.8),mat('2b2f38',0,.5,1),(.05,.05,.65),seg=8)
    prim('cone',(-1.5,2.6,2.4),mat('ffd27a',2.5,.3),(.34,.34,.45))
    box((5.0,1.4,.95),(1.1,2.0,1.7),wood,.06)
    box((5.0,4.28,2.8),(1.3,.1,.95),mat('6b4a2a',0,.5),.04); box((5.0,4.2,2.8),(1.0,.06,.65),mat('8fb7a4',0,.7),0)
    box((0,.2,.02),(5.0,3.4,.04),mat('b9a896',0,.9),0)
    light('AREA',220,(1,.88,.68),(-2.4,3.4,3.4),(1.1,0,-.3),4); light('AREA',140,(.82,.88,1),(-1.5,2.4,2.6),(1,0,0),3)
    cam((0,-7.6,2.9),(0,1.6,1.8),38,(0,1.6,1.8))
def dapur():  # dapur: meja panjang, kompor+panci, hood, rak mangkuk, kulkas, lampu gantung
    wood=mat('8a5a2c',0,.6,0,.5,3,.3); wall=mat('e6dcc8',0,.85,0,.3,6,.15)
    box((0,0,-.1),(14,10,.2),brickmat('b9a896','a8978a','766c64',1,1.2,.8,True),0)
    box((0,4.6,2.6),(14,.3,5.2),wall,.04); box((-7,0,2.6),(.3,10,5.2),wall,.04); box((7,0,2.6),(.3,10,5.2),wall,.04)
    box((0,3.4,1.0),(11,1.8,2.0),mat('d9d2c4',0,.7),.06); box((0,3.4,2.06),(11,1.9,.12),mat('6b4a2a',0,.5),.04)
    for i in range(5): box((-4.4+i*2.2,2.48,1.0),(1.9,.08,1.6),mat('c9c2b6',0,.6),.03)
    box((3.6,3.4,1.6),(2.2,1.7,1.0),mat('c9ced6',0,.3,.8),.08)
    for dx in (-.6,.6): prim('cyl',(3.6+dx,3.4,2.2),mat('232830',0,.5),(.35,.35,.1),seg=16)
    prim('cyl',(3.6,3.4,2.65),mat('8f959e',0,.25,.9),(.5,.5,.85),seg=20)
    prim('cyl',(3.6,3.4,3.12),mat('ffb64a',1.5,.35),(.44,.44,.06),seg=20)
    box((3.6,3.6,3.9),(2.6,1.6,.9),mat('8f959e',0,.3,.8),.1)
    for z in (2.2,3.0): box((-3.4,4.3,z),(4.6,.4,.12),wood,.03)
    for i in range(9): prim('cyl',(-5.3+i*.48,4.3,2.36),mat('f2efe8',0,.4),(.16,.16,.14),seg=14)
    for i in range(7): prim('cyl',(-4.9+i*.55,4.3,3.16),mat('e8e2d8',0,.4),(.18,.18,.16),seg=14)
    box((-5.6,3.4,2.3),(1.6,1.6,3.0),mat('dfe3e8',0,.25,.6),.1); box((-5.6,2.58,2.6),(.12,.1,.9),mat('9aa0a8',0,.3,.8),.04)
    for i in range(5): prim('cyl',(-1.8+i*.6,3.1,2.3),mat('f2efe8',0,.4),(.2,.2,.16),seg=14)
    prim('cyl',(0,1.5,4.9),mat('232830',0,.4,1),(.04,.04,1.2),seg=8); prim('cone',(0,1.5,4.2),mat('2b2f38',0,.5),(.5,.5,.4)); prim('ball',(0,1.5,4.0),mat('ffd27a',3,.2),(.16,.16,.16))
    light('AREA',260,(1,.9,.72),(0,1,4.0),(1.2,0,.2),5); light('AREA',120,(.85,.9,1),(-3.4,4,2.6),(1.3,0,-.2),3)
    cam((0,-8,3.0),(0,2.4,2.0),40,(0,2.4,2.0))
def jalan_salju():  # jalan bersalju: rumah deret, pagar, lampu, bendera merah, tumpukan salju, pohon
    rnd=random.Random(3)
    box((0,0,-.55),(140,140,1),mat('eef3f8',0,.75,0,.5,5,.15),0)
    box((0,-9,.0),(90,30,.08),mat('e8eef6',0,.8,0,.5,6,.15),0)
    x=-30
    while x<30:
        w=rnd.uniform(5.5,8)
        building(x+w/2,14,w,rnd.uniform(8,13),5,rnd.randrange(6),False,rnd)
        x+=w+.3
    for i in range(28):
        prim('ball',(rnd.uniform(-16,16),rnd.uniform(-9,5),.15),mat('ffffff',.8,.55),(rnd.uniform(.5,1.6),rnd.uniform(.4,1.2),rnd.uniform(.2,.45)))
    for side in (-1,1):
        for i in range(10): prim('cyl',(side*(3.4+i*.8),-6.5,.5),mat('3a3f47',0,.4,.6),(.04,.04,1),seg=6)
        box((side*8,-6.5,.9),(10,.08,.08),mat('3a3f47',0,.4,.6),0)
    for lx in (-9,-4,4,9): lamp(lx,4.4,False)
    for bx in (-11,-2,6,11):
        prim('cyl',(bx,5.4,3.2),mat('6b4a2a',0,.5),(.06,.06,3.2),seg=8); box((bx+.55,5.4,6.0),(1.1,.05,.7),mat('c22a3a',.4),0)
    tree(-12,6,1.0,4); tree(12,7,.9,6); car(6,-3,'d93a3a',False)
    cam((0,-21,4.6),(0,3,4.2),40,(0,3,4.2))
def kandang():  # kandang: papan kayu, jerami, bal jerami, lentera, kandang kuda, kuda
    rnd=random.Random(5)
    box((0,0,-.1),(18,14,.2),mat('b08a4a',0,.85,0,.5,4,.3),0)
    plank=brickmat('7a5533','6b4a2a','3a2a1c',1,.5,1.5)
    box((0,6,3),(18,.4,6),plank,.04); box((-9,0,3),(.4,13,6),plank,.04); box((9,0,3),(.4,13,6),plank,.04)
    box((0,-.2,6.1),(18,13,.3),mat('6b4a2a',0,.7),.04)
    box((0,5.75,2.2),(3.4,.2,4.4),mat('3a2a1c',0,.7),.05)
    for bx in (-6.5,-4.6,6.2): box((bx,3.5,1.0),(1.6,1.2,1.4),mat('d9b25a',0,.85,0,.6,6,.3),.1)
    for i in range(80): box((rnd.uniform(-6,6),rnd.uniform(-3,4),.03),(.3,.1,.03),mat(rnd.choice(['d9b25a','e8d48a']),0,.8),0,None,(0,0,rnd.random()*3))
    prim('cyl',(0,1.2,4.6),mat('232830',0,.4,1),(.04,.04,1.2),seg=8); prim('ball',(0,1.2,4.0),mat('ffd27a',4,.2),(.2,.2,.24))
    kuda(0,2.2,1.0)
    for i in range(6): prim('cyl',(-4.5+i*1.8,-2.5,.9),mat('6b4a2a',0,.6),(.07,.07,1.8),seg=8)
    box((0,-2.5,1.5),(9.4,.1,.14),mat('6b4a2a',0,.6),0)
    light('AREA',220,(1,.85,.6),(0,0,4.5),(.6,0,0),4)
    cam((0,-9.5,3.2),(0,1.5,2.4),40,(0,1.5,2.4))
def sup():  # insert: mangkuk sup dengan potongan bintang
    box((0,0,-.1),(6,6,.2),mat('8a5a2c',0,.6,0,.5,3,.3),0)
    prim('cyl',(0,0,.35),mat('f2efe8',0,.35),(1.1,1.1,.7),seg=28)
    prim('cyl',(0,0,.71),mat('ffb64a',.8,.3),(.95,.95,.04),seg=28)
    for i in range(3): box((-.3+i*.3,.1,.78),(.18,.18,.05),mat('ff9a2e',.3),.02,None,(0,0,i*.4))
    light('AREA',200,(1,.9,.75),(0,-1,3),(.8,0,0),3)
    cam((0,-3.4,1.9),(0,0,.6),55,(0,0,.7))
def papan():  # insert: papan tulis/klip dengan kertas
    box((0,0,-.1),(6,6,.2),mat('c9c2b6',0,.8),0)
    box((0,0,.05),(2.2,3.0,.12),mat('8a5a2c',0,.6),.06)
    box((0,0,.12),(1.9,2.6,.04),mat('ffffff',0,.9),0)
    for i in range(4): box((0,.6-i*.45,.15),(1.3,.1,.02),mat('6a6a6a',0,.6),0)
    box((0,1.42,.16),(.9,.22,.06),mat('b8bcc4',0,.3,.8),.03)
    light('AREA',240,(1,.95,.85),(0,-1,3),(.7,0,0),3)
    cam((0,-4.4,2.4),(0,0,.1),50,(0,0,.1))
def buku():  # insert: buku cerita bersampul biru
    box((0,0,-.1),(6,6,.2),mat('8a5a2c',0,.6),0)
    box((0,0,.35),(2.2,3.0,.6),mat('2f6fb0',0,.6),.06)
    box((0,-1.52,.35),(2.0,.06,.5),mat('e8eef6',0,.9),0)
    text('BEDTIME',(0,-.2,.68),mat('ffffff',1.5),.42,.03)
    text('STORIES',(0,.4,.68),mat('ffd23f',1.5),.42,.03)
    cam((0,-4.2,2.2),(0,0,.4),52,(0,0,.4))
def tv():  # insert: TV tabung CRT
    box((0,0,-.1),(6,6,.2),mat('8a5a2c',0,.6),0)
    box((0,0,1.0),(2.4,1.6,1.8),mat('6b4a2a',0,.5),.2)
    box((0,-.82,1.05),(1.9,.08,1.4),mat('3a6a8a',1.6,.1),0)
    prim('cyl',(.95,0,1.0),mat('c9c2b6',0,.4),(.12,.12,.06),rot=(math.pi/2,0,0),seg=14)
    prim('cyl',(1.15,0,1.15),mat('c9c2b6',0,.4),(.08,.08,.05),rot=(math.pi/2,0,0),seg=14)
    cam((0,-4.6,2.0),(0,0,1.0),48,(0,0,1.0))

def halaman_sekolah():  # halaman sekolah: gedung bata + papan nama, tiang bendera, pagar, pohon, bangku
    wall=brickmat('c9b79a','b8a68a','efe6d6',1,.8,.32); trim=mat('efe6d6',0,.7)
    box((0,0,-.55),(70,70,1),mat('8f8a84',0,.85,0,.8,5,.25),0)
    box((0,-7,-.02),(70,30,.1),mat('9aa08a',0,.8,0,.6,4,.25),0)
    box((0,5,3.2),(16,7,6.4),wall,.06); box((0,5,6.6),(16.6,7.6,.5),trim,.08)
    box((0,1.4,4.2),(5.4,.2,1.1),mat('1f2233',0,.4),.06); text('SCHOOL',(0,1.24,4.2),mat('ffd23f',.8),.62,.04)
    for dx in (-5.6,5.6):
        box((dx,1.4,1.6),(2.0,.2,3.2),mat('6b4a2a',0,.5),.06)
        for i in range(3):
            for j in range(2): box((dx-.6+i*.6,1.28,1.1+j*1.2),(.85,.1,1.0),mat('4a7aa3',0,.1,.6),0)
    prim('cyl',(-8.6,-2.4,4.2),mat('c9ced6',0,.4,.8),(.09,.09,8.4),seg=10); prim('ball',(-8.6,-2.4,8.5),mat('ffd23f',.6,.2),(.2,.2,.2))
    box((-6.4,-2.4,6.2),(2.2,.05,1.4),mat('c22a3a',.4),0)
    for side in (-1,1):
        for i in range(12): prim('cyl',(side*(6.4+i*1.5),-5.6,.5),mat('3a3f47',0,.4,.6),(.05,.05,1),seg=6)
        box((side*14,-5.6,.9),(15,.1,.1),mat('3a3f47',0,.4,.6),0)
    tree(-13,3,1.0,7); tree(13.4,2.6,.9,9); bench(0,-3.2)
    for bx in (-4.5,4.5): box((bx,-3.6,1.0),(1.5,.5,.5),mat('9a5a2c',0,.6),.08)
    day(); cam((0,-19,5.0),(0,2,3.6),40,(0,2,3.6))
def papan_tulis():  # insert: papan tulis hijau dengan kapur dan tulisan
    box((0,0,-.1),(7,7,.2),mat('8a5a2c',0,.6,0,.5,3,.3),0)
    box((0,0,1.7),(4.6,.3,2.6),mat('8a5a2c',0,.6),.06)
    box((0,-.18,1.7),(4.2,.08,2.2),mat('2f4f3a',0,.85,0,.4,5,.2),0)
    text('KING',(0,-.24,2.1),mat('ffffff',1.2),.5,.03)
    box((.9,.05,.55),(.3,.1,.1),mat('ffffff',0,.7),.02,None,(0,0,.4))
    box((-1.1,-.05,.55),(.26,.09,.09),mat('ffffff',0,.7),.02,None,(0,0,-.3))
    box((.2,-.3,.56),(.5,.06,.04),mat('e8e2d8',0,.8),0)
    light('AREA',240,(1,.95,.85),(0,-1.6,3.2),(.85,0,0),3)
    cam((0,-4.8,2.2),(0,0,1.7),46,(0,0,1.7))

BLOCKS=(gedung,tekstur,pohon,bangku,jalanan,karakter,kotak_kata,mahkota,rumah_dalam,rumah_luar,drumband,pasar,kamar_tidur,dapur,jalan_salju,kandang,kuda,sup,papan,buku,tv,halaman_sekolah,papan_tulis)
tex,out=sys.argv[sys.argv.index('--')+1:]
engine.D=os.path.join(os.path.abspath(tex),'')
for i,fn in enumerate(BLOCKS):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();ME.clear();ARMS.clear()
    engine.setup_render('cek');day();box((0,0,-.6),(80,80,1),mat('8f8a84',0,.9,0,.6,4,.2),0);fn()
    r=bpy.context.scene.render;r.resolution_x=r.resolution_y=400
    r.filepath=os.path.join(os.path.abspath(out),f'{i}_{fn.__name__}.png');bpy.ops.render.render(write_still=True)
