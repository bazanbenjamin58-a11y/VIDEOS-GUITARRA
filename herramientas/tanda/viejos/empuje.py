# tira de cuadros de la entrada de un escenario: empuje.py salida.jpg NN NN ...
import sys,os
R='/home/user/videos-guitarra/'
for d in ('skill/videos-animados/motores/estilos_2d','proyectos'): sys.path.insert(0,R+d)
sys.path.insert(0,os.environ['SC']+'/t23/nuevo')
import comun,rapido,numpy as np
from types import SimpleNamespace as N
from PIL import Image
print(rapido.__file__, rapido.EMPUJE)
ns=[int(a) for a in sys.argv[2:]]; T=(5.0,5.2,5.4,5.6,5.8,6.0); w,h=386,686; o=Image.new('RGB',(w*6,h*len(ns)))
for i,n in enumerate(ns):
    im=comun.fondo_profundo(comun.fondo(n),n); im=im.resize((int(1080*2*1.07),int(1920*2*1.07)),Image.BICUBIC)
    c=N(SPEC=dict(fondos=[(0,n),(5.3,n)],vivo=True,acabado=True),fondos=[(0,im),(5.3,im)],dur=16.0); rapido.preparar(c)
    for j,t in enumerate(T):
        o.paste(Image.fromarray(rapido.encuadre(c,c.fnp[1][1],t,(1.0,0,0),5.3)).resize((w,h),Image.LANCZOS),(j*w,i*h))
o.save(sys.argv[1],quality=88)
