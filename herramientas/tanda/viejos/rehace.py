"""cambia los fondos de los videos viejos por los 3D (y les da movimiento). Uso: rehace.py NN …"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapa import M
for n in map(int, sys.argv[1:] or M):
    f = f'/home/user/videos-guitarra/proyectos/{n}/video.py'
    s = open(f).read(); nums, tr, amb = M[n]
    m = re.search(r'fondos\s*=\s*\[(.*?)\]\s*,[ ]*\n', s, re.S)
    viejo = m.group(1)
    it = iter(nums); cuenta = [0]
    def pon(x):
        cuenta[0] += 1
        return x.group(1) + str(next(it)) + ')'
    nuevo = re.sub(r'((?:None|["\'][^"\']+["\']|\([^()]*\))\s*,\s*)\d+\)', pon, viejo)
    assert cuenta[0] == len(nums), (n, viejo, cuenta[0], nums)
    s2 = s[:m.start(1)] + nuevo + s[m.end(1):]
    if tr and 'vivo=True' not in s2:
        i = s2.index(nuevo) + len(nuevo)
        j = s2.index('\n', i)
        s2 = s2[:j + 1] + f'    vivo=True, transicion="{tr}", ambiente="{amb}",\n' + s2[j + 1:]
    if 'acabado=True' not in s2 and 'P.spec' not in s2:
        s2 = s2.replace('SPEC = dict(\n', 'SPEC = dict(\n    acabado=True,\n', 1)
    compile(s2, f, 'exec')
    open(f, 'w').write(s2)
    print(n, nuevo.replace('\n', ' '))
