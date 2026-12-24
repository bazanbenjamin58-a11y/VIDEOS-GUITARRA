"""que aprobados se pueden renderizar ya (fondos finales), cuales terminaron sin hueco de subida y que escenarios faltan"""
import os,re,glob,collections
from PIL import Image
S=os.environ['SC']; D=S+'/t23/'; R='/home/user/videos-guitarra/'
ok=open(D+'ok.txt').read().split()
up={l.split('\t')[0].split()[0] for l in open(S+'/up16x.tsv') if l.strip()}
c={}
def fin(n):
    if n not in c:
        g=glob.glob(f'{R}fondos/fondo_{n:02d}_*.jpg')
        c[n]=bool(g) and (n<78 or os.path.exists(f'{R}fondos/prof/prof_{n:02d}.png')) and Image.open(g[0]).size==(1080,1920)
    return c[n]
def fondos(n):
    m=re.search(r'fondos\s*=\s*\[(.*?)\]\s*,[ ]*\n',open(f'{R}proyectos/{n}/video.py').read(),re.S)
    return [int(x) for x in re.findall(r',\s*(\d+)\)',m.group(1))] if m else []
hecho=lambda n: os.path.exists(D+'niv'+n)
hueco=lambda n: n in up or n+'b' in up
pend=[n for n in ok if not hecho(n)]
ya=[n for n in pend if all(map(fin,fondos(n)))]
esp=[n for n in pend if n not in ya]
print('aprobados',len(ok),'· hechos',len(ok)-len(pend),'· se pueden hacer ya',len(ya),'· esperan escenario',len(esp))
print('sin hueco, por salir:',' '.join([n for n in ok if not hueco(n) and (hecho(n) or n in ya)][:40]))
k=collections.Counter(f for n in esp for f in set(fondos(n)) if not fin(f))
print('escenarios que faltan:',dict(k.most_common()))
