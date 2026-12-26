#!/usr/bin/env python3
"""Voice -> seg.json [mulai, selesai, teks], offline. Pakai: transcribe.py voice.mp3 seg.json"""
import sys,os,re,json,wave,subprocess,urllib.request,tarfile
import numpy as np
try: import sherpa_onnx
except ImportError:
    subprocess.run([sys.executable,'-m','pip','install','-q','sherpa-onnx','--break-system-packages'],check=True);import sherpa_onnx
N='sherpa-onnx-whisper-small.en'
if not os.path.isdir(N):
    urllib.request.urlretrieve(f'https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{N}.tar.bz2','m.tar.bz2')
    tarfile.open('m.tar.bz2').extractall()
    os.remove('m.tar.bz2')
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-ar','16000','-ac','1','v16.wav'],check=True)
p=f'{N}/small.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=p+'encoder.int8.onnx',decoder=p+'decoder.int8.onnx',tokens=p+'tokens.txt',num_threads=2)
w=wave.open('v16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;T=len(a)/16000
o=subprocess.run(['ffmpeg','-i','v16.wav','-af','silencedetect=n=-35dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)];se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
last=0;out=[]
for s,e in list(zip(ss,se))+[(T,T)]:
    if s-last>.15:
        st=r.create_stream();st.accept_waveform(16000,a[max(0,int((last-.1)*16000)):int((s+.15)*16000)]);r.decode_stream(st)
        out.append([round(last,2),round(s,2),st.result.text.strip()]);print(out[-1])
    last=e
json.dump(out,open(sys.argv[2],'w'),indent=1)
