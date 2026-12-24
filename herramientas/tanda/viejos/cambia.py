# cambia en la cola el link de un video viejo por el de la versión con fondos 3D: cambia.py NN NN ...
import json,os,sys,re,glob,subprocess
S=os.environ['SC']; url={}
for l in open(S+'/up16x.tsv'):
    n,i,u,_=l.rstrip('\n').split('\t'); url[n]=u
q=json.load(open('cola_publicacion.json')); ok=[]
for n in sys.argv[1:]:
    e=[x for x in q if x['num']==n and x['instagram']=='pendiente']
    if not e: print('no está pendiente',n); continue
    loc=os.path.getsize(glob.glob(f'{S}/va/listos/{n} *.mp4')[0])
    h=subprocess.run(['curl','-sI',url[n+'b']],capture_output=True,text=True).stdout
    r=int(re.search(r'content-length: (\d+)',h,re.I).group(1)); assert r==loc,(n,r,loc)
    e[0]['url']=url[n+'b']; ok.append(n)
json.dump(q,open('cola_publicacion.json','w'),indent=1,ensure_ascii=False)
print('cambiados',len(ok),*ok)
