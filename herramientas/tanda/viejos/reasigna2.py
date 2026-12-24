"""pasa historias de #186 en adelante a los escenarios nuevos (148-164), en las fuentes y en los proyectos"""
import re,os,glob
S=os.environ['SC']; R='/home/user/videos-guitarra'
M='''188 1:164|189 0:153|191 1:159|192 2:164|196 1:158|211 0:156|216 1:158|234 1:157|235 1:153|247 2:156|248 1:157|272 1:164 2:153|273 0:153|274 1:153|277 2:153|280 0:150|281 1:163|286 2:161|287 0:161 1:158|288 1:158|290 1:158|292 0:161|332 0:156|335 1:160|348 0:159|350 1:163|351 0:153|352 2:164|354 1:164|355 1:163|356 1:164|357 1:159|358 0:153 2:95|359 2:153|361 0:164|362 1:164 2:159|363 2:162|364 0:164 1:153 2:112|365 0:153 1:150|366 2:153|368 0:164|369 0:156|374 2:157|378 2:156|385 0:161|389 1:156'''
M={int(x.split()[0]):[tuple(map(int,y.split(':'))) for y in x.split()[1:]] for x in M.split('|')}
fu={f:open(f).read() for f in [S+'/t16/a.py',S+'/t16/b.py']+sorted(glob.glob(S+'/t21/[c-h][0-9].py'))}
def cambia(l,cs):
    p=list(re.finditer(r'\(([^()]*?),\s?(\d+)\)',l)); assert len(p)==3,(l,len(p))
    for i,nv in sorted(cs,reverse=True):
        a,b=p[i].span(2); l=l[:a]+str(nv)+l[b:]
    x=re.findall(r',\s?(\d+)\)',l); assert len(set(x))==3,(l)
    return l
for n,cs in M.items():
    f=[k for k,s in fu.items() if f'v({n},' in s]; assert len(f)==1,(n,f)
    s=fu[f[0]]; i=s.index(f'v({n},'); j=s.index('[(None,',i); k=s.index(')]',j)+2
    fu[f[0]]=s[:j]+cambia(s[j:k],cs)+s[k:]
    p=f'{R}/proyectos/{n}/video.py'; t=open(p).read(); m=re.search(r'fondos=(\[.*?\)\])',t,re.S)
    t=t[:m.start(1)]+cambia(m.group(1),cs)+t[m.end(1):]; compile(t,p,'exec'); open(p,'w').write(t)
for f,s in fu.items(): compile(s,f,'exec'); open(f,'w').write(s)
print(len(M),'videos')
