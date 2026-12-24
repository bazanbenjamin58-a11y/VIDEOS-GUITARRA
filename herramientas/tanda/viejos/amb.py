# prueba de partículas: amb.py salida.jpg NN ... (t=5)
import sys,importlib.util
sys.path.insert(0,'/home/user/videos-guitarra/proyectos'); sys.path.insert(0,'/home/user/videos-guitarra/skill/videos-animados/motores/estilos_2d')
import comun,cv2,numpy as np
from importlib.machinery import SourceFileLoader
r=SourceFileLoader('rapido_n','/home/user/videos-guitarra/proyectos/'+('rapido.py.nuevo' if __import__('os').path.exists('/home/user/videos-guitarra/proyectos/rapido.py.nuevo') else 'rapido.py')).load_module()
from PIL import Image
ns=[int(x) for x in sys.argv[2:]]; w,h=464,825; o=Image.new('RGB',(w*len(ns),h))
for i,n in enumerate(ns):
    im=np.array(comun.fondo(n).resize((1080,1920)))
    if r.DE_ESCENA.get(n) and r.DE_ESCENA[n]!='hojas': r.de_escena(im,r.DE_ESCENA[n],5.0,(1.0,0,0))
    o.paste(Image.fromarray(im).resize((w,h),Image.LANCZOS),(i*w,0))
o.save(sys.argv[1],quality=88)
