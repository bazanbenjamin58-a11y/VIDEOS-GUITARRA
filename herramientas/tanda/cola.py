import json,os,sys,re,glob,subprocess
S=os.environ['SC']; cap={}
for f in ('cap12x','cap13x','cap14x','cap15x','cap16x','cap21x'): cap.update(json.load(open(f'{S}/{f}.json')))
url={}
for f in glob.glob(S+'/up1[2-6]x.tsv'):
    for l in open(f):
        n,i,u,_=l.rstrip('\n').split('\t'); url[n]=u
q=json.load(open('cola_publicacion.json')); ya={e['num'] for e in q}
for a in sys.argv[1:]:
    n,pos=a.split(':'); assert n not in ya,n
    loc=os.path.getsize((glob.glob(f'{S}/va/listos/{n} *.mp4')+glob.glob(f'listos/{n} *.mp4'))[0])
    h=subprocess.run(['curl','-sI',url[n]],capture_output=True,text=True).stdout
    r=int(re.search(r'content-length: (\d+)',h,re.I).group(1)); assert r==loc,(n,r,loc)
    pend=[i for i,e in enumerate(q) if e['instagram']=='pendiente']
    p=int(pos)-1; at=pend[p] if p<len(pend) else len(q)
    q.insert(at,dict(num=n,url=url[n],titulo=cap[n]['titulo'],caption=cap[n]['caption'],instagram='pendiente',tiktok=q[pend[0]]['tiktok']))
json.dump(q,open('cola_publicacion.json','w'),indent=1,ensure_ascii=False)
print(' '.join(e['num'] for e in q if e['instagram']=='pendiente'))
