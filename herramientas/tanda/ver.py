# muestra el guion completo de los videos pedidos: python3 $SC/ver.py 300 321
import re,glob,os,sys
S=os.environ['SC']; q=set(sys.argv[1:])
for f in sorted(glob.glob(S+'/t21/[c-z][0-9].py')):
    s=open(f,encoding='utf-8').read()
    for m in re.finditer(r'^v\((\d+),.*?(?=^v\(\d+,|\Z)',s,re.S|re.M):
        if m.group(1) in q: print('#',os.path.basename(f)); print(m.group(0).strip()); print()
