# renderiza cada video aprobado cuando ya tiene la voz y sus fondos en alta; 2 a la vez mientras corre Blender y 3 después
import os,re,glob,subprocess,time,sys,hashlib
from PIL import Image
S=os.environ['SC']; R='/home/user/videos-guitarra'; os.chdir(R)
sys.argv=['x',f'{R}/proyectos/166/video.py']; sys.path.insert(0,R+'/herramientas'); import gemini_voz as G
def voz(n):
    t=eval(re.search(r"texto=('.*?'|\".*?\")\)\n",open(f'proyectos/{n}/video.py').read()).group(1))
    k=hashlib.sha1(f"Charon|{G.ESTILO+t}".encode()).hexdigest()[:16]; p=f'trabajo/estilos_2d/gemini_Charon_{k}.pcm'
    return os.path.exists(p) and .22<=os.path.getsize(p)/48000/len(t.split())<=.5
def fondos(n):
    f=[int(x) for x in re.findall(r', (\d+)\)',re.search(r'fondos=\[(.*?)\],\n',open(f'proyectos/{n}/video.py').read()).group(1))]
    return all(Image.open(glob.glob(f'fondos/fondo_{x}_*.jpg')[0]).size==(1080,1920) for x in f)
def okis(): return {int(x) for x in open(S+'/t16/ok.txt').read().split()}
pend=[n for n in range(166,392) if not os.path.exists(f"{S}/t16/niv{n}")]; act={}
while pend or act:
    for n,p in list(act.items()):
        if p.poll() is not None: del act[n]
    mx=2 if subprocess.run(['pgrep','-f','fondos3d.py'],capture_output=True).stdout else 3
    for n in list(pend):
        if len(act)>=mx: break
        if n in okis() and voz(n) and fondos(n):
            pend.remove(n); act[n]=subprocess.Popen(['bash',S+'/t16/fin.sh',str(n)])
    if not act and os.path.exists(S+'/t16/parar'): break
    time.sleep(4)
print('FIN; faltan',pend,flush=True)
