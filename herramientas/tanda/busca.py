import glob,re,sys,unicodedata
def n(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
T={}
for f in glob.glob('/home/user/videos-guitarra/proyectos/*/video.py'):
    k=f.split('/')[-2]
    if not k.isdigit(): continue
    s=open(f).read(); i=s.find('texto'); T[int(k)]=n(s[i:i+1100])
for w in ' '.join(sys.argv[1:]).split('|'):
    w=w.strip(); h=[k for k in sorted(T) if re.search(r'\b'+re.escape(n(w)),T[k])]
    print(f'{w}: {h[:12] if h else "—"}',end='  ·  ')
print()
