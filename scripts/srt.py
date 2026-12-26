#!/usr/bin/env python3
"""seg.json -> subtitle 1-3 kata. Teks di seg.json harus dicocokkan dulu dengan naskah. Pakai: srt.py seg.json teks_layar.srt"""
import sys,json
def ts(x): h,m=divmod(int(x*1000),3600000);m,s=divmod(m,60000);s,ms=divmod(s,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
L=[]
for s,e,tx in json.load(open(sys.argv[1])):
    ws=tx.split();tot=sum(len(w)+1 for w in ws);t=s
    for i in range(0,len(ws),3):
        g=ws[i:i+3];d=(e-s)*sum(len(w)+1 for w in g)/tot
        L.append(f'{len(L)+1}\n{ts(t)} --> {ts(t+d)}\n{" ".join(g).upper()}\n');t+=d
open(sys.argv[2],'w').write('\n'.join(L))
