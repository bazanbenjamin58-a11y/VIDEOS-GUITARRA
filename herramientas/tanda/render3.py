"""renderiza los viejos aprobados (ok.txt) cuando ya están sus fondos finales; 2 a la vez. Crear $SC/t23/parar para cortar."""
import os, re, glob, subprocess, time, sys
from PIL import Image
S = os.environ['SC']; D = S + '/t23/'; R = '/home/user/videos-guitarra/'
visto = {}
def fin(n):
    if visto.get(n): return True
    if n == 9999: return False
    g = glob.glob(f'{R}fondos/fondo_{n:02d}_*.jpg')
    if n >= 78 and not os.path.exists(f'{R}fondos/prof/prof_{n:02d}.png'): return False
    try: visto[n] = bool(g) and Image.open(g[0]).size == (1080, 1920) and time.time() - os.path.getmtime(g[0]) > 5
    except Exception: visto[n] = False
    return visto[n]
def fondos(n):
    s = open(f'{R}proyectos/{n}/video.py').read()
    m = re.search(r'fondos\s*=\s*\[(.*?)\]\s*,[ ]*\n', s, re.S)      # si justo se está regenerando, el archivo puede estar a medias
    return [int(x) for x in re.findall(r',\s*(\d+)\)', m.group(1))] if m else [9999]
sys.path.insert(0, R + 'herramientas'); import hashlib
def voz(n):     # nunca lanzar uno sin la voz guardada: la pediría de nuevo y gasta cupo
    import gemini_voz as G
    ruta = f'{R}proyectos/{n}/video.py'; m = re.search(r"texto=('.*?'|\".*?\")\)\n", open(ruta).read())
    if not m or int(n) < 166: return True
    t = eval(m.group(1)); e = G.estilo_del_video(ruta)
    return os.path.exists(f'{R}trabajo/estilos_2d/gemini_Charon_{hashlib.sha1(f"Charon|{e}{t}".encode()).hexdigest()[:16]}.pcm')
def num(f, d):
    try: return float(open(D + f).read())
    except Exception: return d
act, falla = {}, {}
while True:
    for n, p in list(act.items()):
        if p.poll() is not None:
            print(open(f'{D}o{n}.txt').read().strip(), flush=True); del act[n]
            if not os.path.exists(f'{D}niv{n}'): falla[n] = time.time()
    ok = [x for x in open(D + 'ok.txt').read().split()]
    pend = [n for n in ok if n not in act and falla.get(n, 1e18) > 0 and not (n in falla and falla[n] > (os.path.getmtime(D + "reintentar") if os.path.exists(D + "reintentar") else 0)) and not os.path.exists(f'{D}niv{n}') and all(map(fin, fondos(n))) and voz(n)]
    if os.path.exists(D + 'parar'):
        if not act: print('PARADO'); break
    else:
        while pend and len(act) < num('paralelo', 2):
            n = pend.pop(0); act[n] = subprocess.Popen(f'nice -n 5 bash {D}fin2.sh {n} > {D}o{n}.txt 2>&1', shell=True)
    time.sleep(3)
