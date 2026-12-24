"""tras.py NUM>OTRO ...: mete NUM en la cola justo despues de OTRO (OTRO = fin -> al final). Calcula las posiciones y llama a cola.py"""
import json,subprocess,sys,os
R='/home/user/videos-guitarra/'
c=json.load(open(R+'cola_publicacion.json'))
l=c if isinstance(c,list) else c.get('videos') or c.get('cola')
p=[str(v['num']) for v in l if v.get('instagram')=='pendiente']
arg=[]
for a in sys.argv[1:]:
    n,o=a.split('>'); i=len(p) if o=='fin' else p.index(o)+1
    assert n not in p,n+' ya esta'
    p.insert(i,n); arg.append(n)
# posiciones finales, de menor a mayor
f=sorted((p.index(n)+1,n) for n in arg)
r=subprocess.run(['python3',os.environ['SC']+'/cola.py']+[f'{n}:{i}' for i,n in f],capture_output=True,text=True)
print(r.stdout.strip()[-400:],r.stderr[-600:])
c=json.load(open(R+'cola_publicacion.json')); l=c if isinstance(c,list) else c.get('videos') or c.get('cola')
q=[str(v['num']) for v in l if v.get('instagram')=='pendiente']
print('OK' if q==p else 'DISTINTO', len(q),'pendientes')
