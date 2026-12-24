"""ata dibujos a la voz: C = {num: ([(viejo,nuevo)...], tt)}; <214 edita proyectos/NN/video.py, el resto los guiones de t21"""
import re,glob,os
S=os.environ['SC']
def ata(C):
    hechos=set()
    for n in [x for x in C if x<214]:
        p=f'proyectos/{n}/video.py'; s=open(p,encoding='utf-8').read(); cam,tt=C[n]
        for a,b in cam: assert s.count(a)==1,(n,s.count(a),a); s=s.replace(a,b)
        assert s.count('tt={})')==1,n; s=s.replace('tt={})',f'tt={tt!r})'); open(p,'w',encoding='utf-8').write(s); hechos.add(n)
    cambios={}
    for f in sorted(glob.glob(S+'/t21/[c-z][0-9].py')):
        s=open(f,encoding='utf-8').read(); o=s
        for m in reversed(list(re.finditer(r'^v\((\d+),.*?(?=^v\(\d+,|\Z)',s,re.S|re.M))):
            n=int(m.group(1))
            if n not in C or n<214: continue
            b=m.group(0); cam,tt=C[n]
            for a,c in cam: assert b.count(a)==1,(n,b.count(a),a); b=b.replace(a,c)
            k=b.rstrip(); assert k.endswith(')') and (not tt or ',tt={' not in k),n
            if tt: b=k[:-1]+f',tt={tt!r})'+b[len(k):]
            s=s[:m.start()]+b+s[m.end():]; hechos.add(n)
        if s!=o: cambios[f]=s
    for f,s in cambios.items(): open(f,'w',encoding='utf-8').write(s)
    print('atados',sorted(hechos),'faltan',sorted(set(C)-hechos))
