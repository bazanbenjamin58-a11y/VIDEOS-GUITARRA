"""renderiza los viejos aprobados (ok.txt) cuando ya están sus fondos finales; 2 a la vez. Crear $SC/t23/parar para cortar."""
import os, re, glob, subprocess, time, sys
from PIL import Image
S = os.environ['SC']; D = S + '/t23/'; R = '/home/user/videos-guitarra/'
visto = {}
def fin(n):
    if visto.get(n): return True
    g = glob.glob(f'{R}fondos/fondo_{n:02d}_*.jpg')
    if n >= 78 and not os.path.exists(f'{R}fondos/prof/prof_{n:02d}.png'): return False
    try: visto[n] = bool(g) and Image.open(g[0]).size == (1080, 1920) and time.time() - os.path.getmtime(g[0]) > 5
    except Exception: visto[n] = False
    return visto[n]
def fondos(n):
    s = open(f'{R}proyectos/{n}/video.py').read()
    return [int(x) for x in re.findall(r',\s*(\d+)\)', re.search(r'fondos\s*=\s*\[(.*?)\]\s*,[ ]*\n', s, re.S).group(1))]
act, falla = {}, set()
while True:
    for n, p in list(act.items()):
        if p.poll() is not None:
            print(open(f'{D}o{n}.txt').read().strip(), flush=True); del act[n]
            if not os.path.exists(f'{D}niv{n}'): falla.add(n)
    ok = [x for x in open(D + 'ok.txt').read().split()]
    pend = [n for n in ok if n not in act and n not in falla and not os.path.exists(f'{D}niv{n}') and all(map(fin, fondos(n)))]
    if os.path.exists(D + 'parar'):
        if not act: print('PARADO'); break
    else:
        while pend and len(act) < 2:
            n = pend.pop(0); act[n] = subprocess.Popen(f'nice -n 5 bash {D}fin2.sh {n} > {D}o{n}.txt 2>&1', shell=True)
    time.sleep(3)
