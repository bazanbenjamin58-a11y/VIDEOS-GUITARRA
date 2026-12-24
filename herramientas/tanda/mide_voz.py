# mide las voces guardadas: duración, ritmo, pausas internas y altura media (para notar si una voz cambió)
import os,sys
sys.path.insert(0,'/home/user/videos-guitarra/herramientas')
import voz_lote as v, numpy as np
for n in sys.argv[1:]:
    f=v.archivo(v.guion(n))
    if not os.path.exists(f): print(n,'sin voz'); continue
    a=np.fromfile(f,'<i2').astype(float); H=240
    e=np.sqrt(np.convolve(a**2,np.ones(H)/H,'same'))[::H]; q=e<max(60,.02*np.percentile(e,99))
    P=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=30: P.append((round(i/100,1),round((j-i)/100,2)))
        i=j+1
    # altura: autocorrelación en ventanas con voz
    f0=[]
    for k in range(0,len(a)-1200,2400):
        x=a[k:k+1200]; 
        if np.sqrt((x**2).mean())<1500: continue
        x=x-x.mean(); c=np.correlate(x,x,'full')[1199:]; l=np.argmax(c[60:400])+60
        if c[l]>.5*c[0]: f0.append(24000/l)
    np_=len(v.guion(n).split()); d=len(a)/24000
    print(n,f'{d:.1f}s {d/np_:.2f}s/pal  altura {np.median(f0):.0f}Hz  volumen {20*np.log10(np.sqrt((a**2).mean())/32768):.1f}dB  pausas',P)
