"""mete (o reemplaza) funciones de escena en fondos3d.py de forma atómica: python3 mete.py archivo.py NN:nombre:funcion[:exp] ..."""
import re, sys, os
F = '/home/user/videos-guitarra/herramientas/fondos3d.py'
s = open(F).read()
nuevo = open(sys.argv[1]).read().rstrip() + '\n'
bloques = re.split(r'(?m)^(?=def )', nuevo)
bloques = [b.rstrip() + '\n' for b in bloques if b.startswith('def ')]
for b in bloques:
    n = re.match(r'def (\w+)', b)[1]
    pat = re.compile(r'(?ms)^def ' + n + r'\(.*?(?=^def |^[A-Z]{2,} = |^if __name__)')
    m = pat.search(s)
    if m:
        s = s[:m.start()] + b + '\n\n' + s[m.end():]
    else:
        i = s.index('\nESCENAS = {') + 1
        s = s[:i] + b + '\n\n' + s[i:]
for a in sys.argv[2:]:
    p = a.split(':')
    if f'\n    {p[0]}: (' not in s:
        i = s.index('\n}\n', s.index('ESCENAS = {'))
        s = s[:i] + f'\n    {p[0]}: ("{p[1]}", {p[2]}, {p[3] if len(p) > 3 else 0}),' + s[i:]
compile(s, F, 'exec')
open(F + '.tmp', 'w').write(s)
os.replace(F + '.tmp', F)
print('ok', len(bloques), 'funciones')
