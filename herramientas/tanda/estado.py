# qué videos tienen voz y no están aprobados, y cuáles no tienen voz
import os,sys
sys.path.insert(0,'/home/user/videos-guitarra/herramientas')
import voz_lote as v
SC=os.environ['SC']; ok=set(open(SC+'/t23/ok.txt').read().split())
a,b=[],[]
for n in range(166,1000):
    if not os.path.exists(f'{v.REPO}/proyectos/{n}/video.py'): continue
    if os.path.exists(v.archivo(v.guion(n))): 
        if str(n) not in ok: a.append(n)
    else: b.append(n)
print('con voz sin aprobar:',a); print('sin voz:',len(b),b)
