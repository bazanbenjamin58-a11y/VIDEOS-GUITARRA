# hoja con el extremo del movimiento 3D de cada escenario: extremos.py salida.jpg NN NN ...   (T=4 derecha, T=12 izquierda)
import sys,os,time
sys.path.insert(0,'/home/user/videos-guitarra/proyectos'); sys.path.insert(0,'/home/user/videos-guitarra/skill/videos-animados/motores/estilos_2d')
import comun,rapido,cv2,numpy as np
from types import SimpleNamespace as N
from PIL import Image,ImageDraw
T=float(os.environ.get('T',4)); ns=[int(x) for x in sys.argv[2:]]; w,h=464,825
o=Image.new('RGB',(w*5,h*((len(ns)+4)//5)))
for i,n in enumerate(ns):
    im=comun.fondo_profundo(comun.fondo(n),n); im=im.resize((int(1080*2*1.07),int(1920*2*1.07)),Image.BICUBIC)
    c=N(SPEC=dict(fondos=[(0,n)],vivo=True,acabado=True),fondos=[(0,im)],dur=16.0); rapido.preparar(c)
    a=Image.fromarray(rapido.encuadre(c,c.fnp[0][1],T,(1.0,0,0))).resize((w,h),Image.LANCZOS)
    ImageDraw.Draw(a).text((8,8),str(n),fill=(255,255,0)); o.paste(a,(i%5*w,i//5*h))
o.save(sys.argv[1],quality=88)
