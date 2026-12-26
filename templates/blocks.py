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

BLOCKS=(gedung,tekstur,pohon,bangku,jalanan,karakter,kotak_kata,mahkota)
tex,out=sys.argv[sys.argv.index('--')+1:]
engine.D=os.path.join(os.path.abspath(tex),'')
for i,fn in enumerate(BLOCKS):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();ME.clear();ARMS.clear()
    engine.setup_render('cek');day();box((0,0,-.6),(80,80,1),mat('8f8a84',0,.9,0,.6,4,.2),0);fn()
    r=bpy.context.scene.render;r.resolution_x=r.resolution_y=400
    r.filepath=os.path.join(os.path.abspath(out),f'{i}_{fn.__name__}.png');bpy.ops.render.render(write_still=True)
