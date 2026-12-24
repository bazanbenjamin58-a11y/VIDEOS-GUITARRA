# hoja con los dibujos de cada tarjeta sin necesidad de voz:  dib.py salida.jpg num num...
import sys, os, importlib.util
R='/home/user/videos-guitarra'; os.chdir(R); os.environ['VIDEOS_ANIMADOS']=R
sys.path[:0]=[R+'/skill/videos-animados/motores/estilos_2d',R+'/proyectos']
from PIL import Image, ImageDraw
out,nums=sys.argv[1],sys.argv[2:]; sys.argv=['x']
import palitos, comun
from palitos import Pen
an=[]
o=Image.new('RGB',(1560,((len(nums)+1)//2)*310),(90,90,90)); d=ImageDraw.Draw(o)
for k,n in enumerate(nums):
    sp=importlib.util.spec_from_file_location('v'+n,f'{R}/proyectos/{n}/video.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    comun.TEMA.clear(); comun.TEMA.update(m.SPEC['tema']); comun.TEMA['acabado']=True
    for txt,_ in m.SPEC['gancho']:
        w=Pen(Image.new('RGB',(9,9)),1).textsize(txt,'arialblack',96 if len(txt)<=12 else 80)[0]+70
        if w>980: an.append((n,txt,round(w)))
    for j,t in enumerate([float(x) for x in os.environ.get('T','1.15,3.6').split(',')][:2]):
        im=Image.new('RGBA',((480+60)*2,(380+60)*2),(120,120,120,255)); tp=Pen(im,2,ox=30,oy=30)
        try:
            comun.fondo_tarjeta(tp,480,380); m.dibujo(tp,480,380,t,1.0)
        except Exception as e: print(n,'ERROR',repr(e))
        o.paste(im.convert('RGB').resize((378,308),Image.LANCZOS),((k%2)*780+j*380,(k//2)*310))
    d.text(((k%2)*780+4,(k//2)*310+4),n,fill='white')
o.save(out,quality=88); print('anchos',an)
