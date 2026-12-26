#!/usr/bin/env python3
"""Bungkus paket render Windows. Pakai: pack.py <folder_proyek> <hasil.zip>
Proyek berisi episode.py, cast.json, audio.mp3, teks_layar.srt, tex/"""
import sys,os,zipfile,math,re
here=os.path.dirname(os.path.abspath(__file__));P=sys.argv[1]
ep=open(os.path.join(P,'episode.py')).read()
n=len(re.findall(r'\(\s*[\d.]+\s*,\s*[\d.]+\s*,\s*\w+\s*,\s*\{',ep[ep.index('SHOTS=['):]))
bat=open(os.path.join(here,'..','assets','RENDER.bat'),'rb').read().decode()
bat=bat.replace('render.py','episode.py').replace('eraser_','video_').replace('Render Eraser','Render Video').replace('tile=6x4',f'tile=6x{max(1,math.ceil(n/6))}')
with zipfile.ZipFile(sys.argv[2],'w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('RENDER.bat',bat)
    z.write(os.path.join(here,'engine.py'),'engine.py')
    z.write(os.path.join(here,'..','assets','BACA_DULU.txt'),'BACA_DULU.txt')
    for f in ('episode.py','cast.json','audio.mp3','teks_layar.srt'): z.write(os.path.join(P,f),f)
    for f in os.listdir(os.path.join(P,'tex')): z.write(os.path.join(P,'tex',f),'tex/'+f)
print('adegan:',n)
