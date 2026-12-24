# recortes a tamaño real en los dos extremos: lupa.py salida.jpg NN:x:y ...  (recorte de 580x700 desde x,y)
import sys,os
sys.path.insert(0,'/home/user/videos-guitarra/proyectos'); sys.path.insert(0,'/home/user/videos-guitarra/skill/videos-animados/motores/estilos_2d')
import comun,rapido,numpy as np
from types import SimpleNamespace as N
from PIL import Image
q=[tuple(map(int,a.split(':'))) for a in sys.argv[2:]]; o=Image.new('RGB',(1160*2,700*((len(q)+1)//2)))
for i,(n,x,y) in enumerate(q):
    im=comun.fondo_profundo(comun.fondo(n),n); im=im.resize((int(1080*2*1.07),int(1920*2*1.07)),Image.BICUBIC)
    c=N(SPEC=dict(fondos=[(0,n)],vivo=True,acabado=True),fondos=[(0,im)],dur=16.0); rapido.preparar(c)
    for j,t in enumerate((4,12)):
        o.paste(Image.fromarray(rapido.encuadre(c,c.fnp[0][1],t,(1.0,0,0))[y:y+700,x:x+580]),(i%2*1160+j*580,i//2*700))
o.save(sys.argv[1],quality=88)
