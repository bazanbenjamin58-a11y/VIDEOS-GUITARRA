# qué videos tenían un subtítulo que se salía del cuadro
import sys,os,glob,re,importlib.util
R='/home/user/videos-guitarra/'; sys.path[:0]=[R+'proyectos',R+'skill/videos-animados/motores/estilos_2d']
import palitos as p, json
cola=[e['num'] for e in json.load(open(R+'cola_publicacion.json')) if e.get('instagram')=='pendiente']
tot={}
for f in glob.glob(R+'proyectos/*/video.py'):
    n=f.split('/')[-2]
    if not n.isdigit() or int(n)<49: continue
    try:
        sp=importlib.util.spec_from_file_location('v',f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); T=m.CFG['texto']
    except Exception as e: continue
    w=[dict(w=t,t0=i,t1=i+.5) for i,t in enumerate(T.split()) if p._norm(t)]
    s=p.Subs(w,m.CFG.get('sub',{})); q=[round(x['esc'],2) for x in s.pages if x['esc']<1]
    if q: tot[int(n)]=min(q)
print(len(tot),'con algún renglón largo; en la cola:',{k:v for k,v in sorted(tot.items()) if str(k) in cola}); print('nuevos',{k:v for k,v in sorted(tot.items()) if k>=179})
