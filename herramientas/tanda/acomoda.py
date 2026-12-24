"""acomoda.py [--desde POS] NUM ...: mete videos ya subidos en la cola (instagram).
Los que no son biblicos van al final; los biblicos, en el ultimo hueco con dos no biblicos a cada lado (desde POS, 60 por defecto)."""
import json,subprocess,sys,os,re,unicodedata
R='/home/user/videos-guitarra/'
def lista():
    c=json.load(open(R+'cola_publicacion.json'))
    return c if isinstance(c,list) else c.get('videos') or c.get('cola')
def pl(s): return ''.join(ch for ch in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(ch))
CAP=json.load(open(R+'captions.json')) if os.path.exists(R+'captions.json') else {}
def texto(n):
    for v in L:
        if str(v['num'])==n: return pl(v.get('caption','')+v.get('titulo',''))
    r=subprocess.run(['python3',os.environ['SC']+'/ver.py',n],capture_output=True,text=True).stdout
    return pl(r)
BIB=re.compile(r'biblia|biblic|salmo|genesis|exodo|apocalipsis|cronicas|samuel|jesus|evangelio|isaias|testamento|salomon|[12] reyes|jehova|levita|profeta|mateo|moises')
def esb(n): return len(BIB.findall(texto(n)))>=2
a=sys.argv[1:]; desde=60
if a[0]=='--desde': desde=int(a[1]); a=a[2:]
L=lista(); p=[str(v['num']) for v in L if v.get('instagram')=='pendiente']
B={n:esb(n) for n in set(p+a)}
for n in a:
    assert n not in p,n+' ya esta'
    if not B[n]: p.append(n)
for n in a:
    if B[n]:
        ok=[i for i in range(desde,len(p)+1) if not any(B[q] for q in p[max(0,i-2):i+2])]
        if not ok: ok=[i for i in range(desde,len(p)+1) if not any(B[q] for q in p[max(0,i-1):i+1])]
        p.insert(ok[-1] if ok else len(p),n)
f=sorted((p.index(n)+1,n) for n in a)
print('biblicos:',[n for n in a if B[n]])
r=subprocess.run(['python3',os.environ['SC']+'/cola.py']+[f'{n}:{i}' for i,n in f],capture_output=True,text=True)
if r.returncode: print(r.stderr[-700:]); sys.exit(1)
L=lista(); q=[str(v['num']) for v in L if v.get('instagram')=='pendiente']
print('OK' if q==p else 'DISTINTO',len(q),'pendientes'); print(' '.join(x+('*' if B[x] else '') for x in q[-70:]))
