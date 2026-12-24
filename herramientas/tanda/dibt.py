# como dib.py, pero en los tiempos pedidos: dibt.py salida.jpg 1.6,2.4,4 num num...
import sys, os, importlib.util
R='/home/user/videos-guitarra'; os.chdir(R); os.environ['VIDEOS_ANIMADOS']=R
sys.path[:0]=[R+'/skill/videos-animados/motores/estilos_2d',R+'/proyectos']
from PIL import Image, ImageDraw
out,ts,nums=sys.argv[1],[float(x) for x in sys.argv[2].split(',')],sys.argv[3:]; sys.argv=['x']
import palitos, comun
from palitos import Pen
c=len(ts); cols=max(1,4//c) if c<4 else 1
o=Image.new('RGB',(cols*c*380+20,((len(nums)+cols-1)//cols)*310),(90,90,90)); d=ImageDraw.Draw(o)
for k,n in enumerate(nums):
    sp=importlib.util.spec_from_file_location('v'+n,f'{R}/proyectos/{n}/video.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    comun.TEMA.clear(); comun.TEMA.update(m.SPEC['tema']); comun.TEMA['acabado']=True
    for j,t in enumerate(ts):
        im=Image.new('RGBA',((480+60)*2,(380+60)*2),(120,120,120,255)); tp=Pen(im,2,ox=30,oy=30)
        try:
            comun.fondo_tarjeta(tp,480,380); m.dibujo(tp,480,380,t,1.0)
        except Exception as e: print(n,'ERROR',repr(e))
        o.paste(im.convert('RGB').resize((378,308),Image.LANCZOS),((k%cols)*c*380+j*380,(k//cols)*310))
    d.text(((k%cols)*c*380+4,(k//cols)*310+4),n,fill='white')
o.save(out,quality=88)
