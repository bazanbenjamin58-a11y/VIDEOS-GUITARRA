import re,glob,sys
p='TEMAS_HECHOS.md'; s=open(p).read()
pos=s.index('\nRepetidos que ya existen')
hay=set(int(x) for x in re.findall(r'^- (\d+) ',s,re.M))
nuevo=[]
for f in sorted(glob.glob('/tmp/claude-0/-home-user/69e3fcde-a3a3-5e4a-93f7-8c2410ca1e7c/scratchpad/t21/[c-m][0-9].py')):
    for m in re.finditer(r'^v\((\d+),"([^"]+)"',open(f).read(),re.M):
        n=int(m.group(1))
        if n not in hay: nuevo.append((n,m.group(2)))
nuevo.sort()
s=s[:pos].rstrip('\n')+'\n'+''.join(f'- {n} {t}\n' for n,t in nuevo)+s[pos:]
open(p,'w').write(s); print('sumados',len(nuevo),nuevo[:1],nuevo[-1:])
