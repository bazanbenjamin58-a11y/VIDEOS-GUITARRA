# transcribe un lote con tiempos: oye.py archivo.pcm
import os,sys,numpy as np
from faster_whisper import WhisperModel
a=np.fromfile(sys.argv[1],'<i2').astype(np.float32)/32768
x=np.interp(np.arange(0,len(a),1.5),np.arange(len(a)),a).astype(np.float32)
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2,download_root=os.environ['WHISPER_DIR'])
W=[w for s in M.transcribe(x,language='es',word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]
H=240; e=np.sqrt(np.convolve((a*32768)**2,np.ones(H)/H,'same'))[::H]; u=max(60,.02*np.percentile(e,99)); print('umbral',round(u),'dur',len(a)/24000)
l=''; p=0
for w in W:
    if w.start-p>.45: l+=f'\n[{w.start:.1f}] '
    l+=w.word; p=w.end
print(l)
q=e<u; i=0; R=[]
while i<len(q):
    j=i
    while j<len(q) and q[j]: j+=1
    if j-i>=60: R.append((round(i/100,1),round((j-i)/100,2)))
    i=j+1
print('pausas largas',R)
