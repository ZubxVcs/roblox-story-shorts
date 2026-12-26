#!/usr/bin/env python3
"""Musik orisinal + efek dari cue sheet, lalu campur dengan voice.
Pakai: music.py cues.json voice.mp3 audio.mp3
cues.json: {"duration":132.5,"sections":[[mulai,selesai,["C","G"],bpm,arp,drum,pad,oktaf]],"boom":[],"whoosh":[],"swipe":[],"ding":[]}"""
import sys,json,subprocess
import numpy as np,wave,json,re
cue=json.load(open(sys.argv[1]));R=44100;T=cue['duration'];N=int(R*T);mix=np.zeros(N);rng=np.random.default_rng(1)
def f(m): return 440*2**((m-69)/12)
def add(x,t,g=1):
    i=int(t*R);j=min(N,i+len(x))
    if i<N: mix[i:j]+=g*x[:j-i]
def env(n,a,r):
    e=np.ones(n);a=min(int(a*R),n//2);r=min(int(r*R),n//2)
    e[:a]=np.linspace(0,1,a);e[n-r:]=np.linspace(1,0,r);return e
def pad(m,d):
    t=np.arange(int(d*R))/R
    x=sum(np.sin(2*np.pi*f(m)*k*t)+np.sin(2*np.pi*f(m)*1.004*k*t)/1 for k in (1,))+.25*np.sin(4*np.pi*f(m)*t)
    return x*env(len(t),.8,1.0)*.4
def pluck(m,d=1.2):
    t=np.arange(int(d*R))/R
    return sum(np.sin(2*np.pi*f(m)*k*t)/k**2*np.exp(-t*(3+k)) for k in (1,2,3,4))*env(len(t),.005,.05)
def kick():
    t=np.arange(int(.35*R))/R;return np.sin(2*np.pi*(45*t+4*(1-np.exp(-t*30))))*np.exp(-t*10)
def hat():
    n=int(.06*R);return np.diff(rng.standard_normal(n+1))*np.exp(-np.arange(n)/R*70)*.3
def boom():
    t=np.arange(int(2.5*R))/R;return (np.sin(2*np.pi*(38*t+3*(1-np.exp(-t*12))))+.25*rng.standard_normal(len(t))*np.exp(-t*12))*np.exp(-t*1.8)
def whoosh(d=.6):
    n=int(d*R);x=np.convolve(rng.standard_normal(n),np.ones(8)/8,'same');return x*np.sin(np.linspace(0,np.pi,n))**3
CH={'C':[48,52,55],'G':[43,47,50],'Am':[45,48,52],'F':[41,45,48],'Dm':[50,53,57],'E':[40,44,47],'Em':[40,43,47]}
S=[(s,e,[CH[c] for c in ch],*rest) for s,e,ch,*rest in cue['sections']]
for s,e,ch,bpm,arp,dr,pg,o in S:
    b=60/bpm;t=s;i=0
    while t<e-.05:
        c=ch[i%len(ch)];d=min(4*b,e-t)
        for m in c: add(pad(m+12,d+.6),t,pg)
        add(pad(c[0]-12,d+.3),t,pg*1.2)
        if arp:
            st=b/(2*arp) if arp>=1 else b
            for k in range(int(d/st)): add(pluck(c[[0,1,2,1][k%4]]+o),t+k*st,.13)
        if dr:
            for k in range(int(d/b)):
                add(kick(),t+k*b,.45*dr)
                if dr==1: add(hat(),t+k*b+b/2,.25)
        t+=4*b;i+=1
for t in cue.get('boom',[]): add(boom(),t,.7)
for t in cue.get('whoosh',[]): add(whoosh(1.0),t-.2,.35)
for t in cue.get('swipe',[]): add(whoosh(.5),t,.6); add(pluck(91,1.5),t+.25,.3)
for t in cue.get('ding',[]): add(pluck(84,2),t,.35)
mix*=env(N,.3,2.0);mix/=np.abs(mix).max()/.8
w=wave.open('music.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((mix*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[2],'-i','music.wav','-filter_complex',
 f'[0:a]aresample=44100,apad=whole_dur={T},asplit=2[v][k];[1:a]volume=0.4[m];[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[d];[v][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100',
 '-ac','2','-b:a','192k',sys.argv[3]],check=True)
