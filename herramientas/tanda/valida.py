import re,os,sys,ast
sys.path.insert(0,'skill/videos-animados/motores/estilos_2d')
import unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return re.sub(r'[^a-z0-9ñ]','',''.join(c for c in s if unicodedata.category(c)!='Mn'))
import collections
V=[]
def v(num,nombre,pal,mus,texto,g,hasta,err,sello,fondos,poses,tarj,preg,*a,**k): V.append((num,texto,g,hasta,err,fondos,poses,tarj,preg,k,sello,a))
import glob
src='\n'.join(open(f).read() for f in sorted(glob.glob(os.environ['SC']+'/t21/[c-m][0-9].py')))
exec(src)
uso=collections.Counter()
for num,texto,g,hasta,err,fondos,poses,tarj,preg,k,sello,a in V:
    W=[w for w in texto.split() if norm(w)]
    def f(s):
        if s is None: return 0
        w,n,ex=(s,0,False) if isinstance(s,str) else (s[0],s[1],'exact' in s[2:])
        P=[norm(p) for p in w.split() if norm(p)]; m=len(P); X=[norm(x) for x in W]
        def va(i):
            y=X[i:i+m]
            if ex or len(y)<m: return y==P
            if m==1: return P[0] in y[0]
            return y[0].endswith(P[0]) and y[1:-1]==P[1:-1] and y[-1].startswith(P[-1])
        h=[i for i in range(len(X)) if va(i)]
        if not h: print(num,'FALTA',s); return -1
        i=h[min(n,len(h)-1)]
        if not X[i].startswith(P[0]): print(num,'ojo',s,'->',W[i],i)
        return i
    h,e=f(hasta),f(err)
    if not e<h: print(num,'err>=hasta',err,e,hasta,h)
    c=[f(x[0]) for x in tarj]+[f(tarj[-1][1]),f(preg[0])]
    b=[f(x[1]) for x in tarj]
    seq=[f(tarj[0][0])]
    for i,x in enumerate(tarj):
        A,B=f(x[0]),f(x[1])
        if not A<B: print(num,'tarjeta',x)
        if i and A<f(tarj[i-1][1]): print(num,'solapa',tarj[i-1],x)
        if B-A<3: print(num,'corta',x,B-A)
    if c[0]<h: print(num,'tarj antes de hasta')
    if f(preg[0])<b[-1]: print(num,'preg antes')
    if len(W)-f(preg[0])<2 and len(W)-f(preg[0])<1: print(num,'preg tarde')
    fo=[f(x[0]) for x in fondos]
    if fo!=sorted(fo) or len(set(fo))<3: print(num,'fondos',fo)
    po=[f(x[0]) for x in poses]
    if po!=sorted(po): print(num,'poses',po,[x[0] for x in poses])
    for x in fondos: uso[x[1]]+=1
    if not 38<=len(W)<=49: print(num,'palabras',len(W))
    for x in tarj:
        for l in x[2:]:
            if len(l)>21: print(num,'largo',l)
    q=[(f(z),y) for y,z in (k.get('tt') or {}).items()]
    if any(i<0 for i,_ in q): print(num,'tt FALTA',k['tt'])
    if q!=sorted(q): print(num,'tt desordenado',q)
    if len(k['alts'])!=2 or not k['tit']: print(num,'alts')
print(sorted(uso.items()))
