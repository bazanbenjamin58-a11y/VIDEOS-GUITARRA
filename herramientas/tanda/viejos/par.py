# tiempos y cortes: par.py NN ...
import sys,time
sys.path.insert(0,'/home/user/videos-guitarra/proyectos'); sys.path.insert(0,'/home/user/videos-guitarra/skill/videos-animados/motores/estilos_2d')
import comun,rapido
from types import SimpleNamespace as N
from PIL import Image
for n in map(int,sys.argv[1:]):
    im=comun.fondo_profundo(comun.fondo(n),n); im=im.resize((int(1080*2*1.07),int(1920*2*1.07)),Image.BICUBIC)
    c=N(SPEC=dict(fondos=[(0,n)],vivo=True,acabado=True),fondos=[(0,im)],dur=16.0); t0=time.time(); rapido.preparar(c); t1=time.time()
    for t in (4,12,0,8): rapido.encuadre(c,c.fnp[0][1],t,(1.0,0,0))
    p=c.prof[id(c.fnp[0][1])]; print(n,'preparar %.1f s'%(t1-t0),'cuadro %.0f ms'%((time.time()-t1)/4*1000),'cortes',[round(x,3) for x in p.umbrales(p.limpia(__import__('cv2').imread(f'/home/user/videos-guitarra/fondos/prof/prof_{n:02d}.png',0)))])
