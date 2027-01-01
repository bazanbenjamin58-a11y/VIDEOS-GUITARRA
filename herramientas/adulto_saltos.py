# saltos.py VIDEO…: cuadros repetidos y saltos entre cuadros
import subprocess,numpy as np,sys
for f in sys.argv[1:]:
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=216:384,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(p,np.uint8).reshape(-1,384,216).astype(float); d=np.abs(np.diff(a,axis=0)).mean((1,2)); print(f.split('/')[-1],len(a),'cuadros')
    alt=[i for i in range(4,len(d)-4) if d[i]<.45*min(d[i-1],d[i+1]) and d[i-2]<.6*min(d[i-1],d[i-3])]; print('  posibles repetidos:',len(alt),[round((i+1)/30,2) for i in alt][:12])
    for i in range(2,len(d)-2):
        v=np.median(np.r_[d[max(0,i-4):i],d[i+1:i+5]])
        if d[i]>v*3+1.2: print(f'  salto {(i+1)/30:.2f}s {d[i]:.1f} (alrededor {v:.1f})')
