"""Edición de los reels adultos: python3 herramientas/adulto_edita.py NUM CUADROS BANDA.wav SALIDA.mp4   |   … NUM CUADROS prueba SALIDA.jpg 0.1 5 …   (imágenes sueltas)
Lee proyectos/NUM/montaje.py: DUR, TOMAS (letra, desde), TIT (desde, hasta, renglones, chico, tamaño), CORTES (subtítulos), VOZ (corrimientos de la voz), MARCA (cuándo aparece el nombre) y, si hace falta, TOPE (segundos donde un subtítulo se corta aunque le falte), SOMBRA (desde, hasta, cuánto): oscurece arriba para leer un título sobre algo claro; SUBY(t): hasta qué altura llegan los subtítulos (1372); SOMK(t): cuánto oscurece abajo y arriba (1, 1). Texto a la izquierda, dentro de la zona segura (y 230-1440, 230 px libres a la derecha)."""
import sys, os, glob, json, re, subprocess, tempfile, numpy as np
from PIL import Image, ImageDraw, ImageFont
R_ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); AQ = f'{R_}/proyectos/{sys.argv.pop(1)}'; W, H, FPS, X0, ANCHO = 1080, 1920, 30, 72, 778
exec(open(AQ + '/montaje.py').read())
CREMA, AMBAR = (246, 234, 214), (245, 168, 62)
gl = lambda s: ImageFont.truetype(R_ + '/proyectos3d/web/gloock.ttf', s)
def ins(s, w=600): f = ImageFont.truetype(R_ + '/proyectos3d/web/instrument.ttf', s); f.set_variation_by_axes([100, w] if f.get_variation_axes()[0]['name'] in (b'Width', 'Width') else [w, 100]); return f
PAL = [(w, corre(a), corre(b)) for w, a, b in json.load(open(AQ + '/palabras.json'))]
FS = ins(60, 600)
GR = []; _n = 0
for f in CORTES.split('|'): k = len(f.split()); GR.append(PAL[_n:_n + k]); assert [w for w, *_ in GR[-1]] == f.split(), f; _n += k
assert _n == len(PAL)
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
def letra(d, xy, t, f, c, a): d.text(xy, t, font=f, fill=c + (int(255 * a),))
def capa(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for a, b, ls, chico, s in TIT:
        if a <= t < b + .25:
            y = 250; sale = 1 - ease((t - b) / .25)
            if chico: letra(d, (X0 + 4, y), chico, ins(40, 600), AMBAR, ease((t - a) / .4) * sale); y += 58
            for i, l in enumerate(ls):
                k = 1 if a == 0 else ease((t - a - .08 * i) / .55); f = gl(s); letra(d, (X0, y + (1 - k) * 46), l, f, CREMA, k * sale); y += int(s * 1.02)
    if t >= MARCA: k = ease((t - MARCA) / .5); letra(d, (X0, 250), 'Mundo Guitarra', gl(92), CREMA, k); letra(d, (X0 + 4, 366), '@mundoguitarrab', ins(42, 500), AMBAR, k)
    for i, g in enumerate(GR):
        ini = g[0][1] - .06; fin = min(g[-1][2] + .45, GR[i + 1][0][1] - .06) if i + 1 < len(GR) else g[-1][2] + .3
        fin = min([fin] + [x for x in globals().get('TOPE', []) if x > ini])
        if ini <= t < fin:
            ren, x = [[]], 0
            for w in g:
                n = d.textlength(w[0] + ' ', font=FS)
                if x + n > ANCHO: ren.append([]); x = 0
                ren[-1].append((w, x)); x += n
            y = globals().get('SUBY', lambda t: 1372)(t) - 74 * len(ren); al = ease((t - ini) / .12)
            for r in ren:
                for (w, a, b), x in r: letra(d, (X0 + x, y), w, FS, AMBAR if a - .03 <= t < b + .05 else CREMA, al * (1 if t >= a - .03 else .5))
                y += 74
    return im
# degradés para que el texto se lea siempre + viñeta
yy = np.arange(H)[:, None]; SB, SA = [np.repeat(q, W, 1)[..., None].astype(np.float32) for q in (.62 * np.clip((yy - 1080) / 230, 0, 1) * np.clip((1620 - yy) / 160, 0, 1), .45 * np.clip((620 - yy) / 330, 0, 1))]
RU = np.random.default_rng(3).normal(0, 3.2, (8, H, W, 1)).astype(np.float32)
def compone(im, t, n):
    kb, ka = globals().get('SOMK', lambda t: (1, 1))(t); SOM = 1 - kb * SB - ka * SA
    q = np.asarray(im.convert('RGB').resize((W, H), Image.LANCZOS) if im.size != (W, H) else im.convert('RGB'), np.float32) * SOM; c = np.asarray(capa(t), np.float32); a = c[..., 3:] / 255
    som = np.asarray(Image.fromarray(c[..., 3].astype(np.uint8)).resize((W // 12, H // 12)).resize((W, H), Image.BICUBIC), np.float32)[..., None] / 255
    for a_, b_, k_ in globals().get('SOMBRA', []): q = q * (1 - k_ * ease((t - a_) / .5) * (1 - ease((t - b_) / .5)) * np.clip((900 - yy) / 420, 0, 1)[..., None]) if a_ <= t < b_ + .5 else q
    q = q * (1 - .55 * som); return np.clip(q * (1 - a) + c[..., :3] * a + RU[n % 8] * (1 - a), 0, 255).astype(np.uint8)
def toma(t): k = max(i for i, (_, a) in enumerate(TOMAS) if t >= a - 1e-6); return TOMAS[k][0], t - TOMAS[k][1], (TOMAS[k + 1][1] if k + 1 < len(TOMAS) else DUR) - TOMAS[k][1]
if __name__ == '__main__':
    cu, banda, sal = sys.argv[1:4]
    F = {l: {int(p[-7:-4]): p for p in glob.glob(f'{cu}/{l}_*.png')} for l, _ in TOMAS}
    if banda == 'prueba':
        I = []
        for t in map(float, sys.argv[4:]): l, u, _ = toma(t); k = min(F[l], key=lambda q: abs(q - u * 30)); I.append(Image.fromarray(compone(Image.open(F[l][k]), t, 0)).resize((432, 768)))
        S = Image.new('RGB', (436 * len(I), 768)); [S.paste(x, (i * 436, 0)) for i, x in enumerate(I)]; S.save(sal, quality=92); sys.exit()
    tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(sal)))
    def suelto(l):  # lleva los cuadros a 30 por segundo: donde hay uno de cada dos o tres, interpola siguiendo el movimiento
        ks = sorted(F[l]); partes = []; i = 0
        while i < len(ks) - 1:
            p = ks[i + 1] - ks[i]; j = i + 1
            while j + 1 < len(ks) and ks[j + 1] - ks[j] == p: j += 1
            partes.append((p, ks[i:j + 1])); i = j
        out = {}
        for p, L in partes:
            if p == 1: out.update({k: F[l][k] for k in L}); continue
            d = f'{tmp}/{l}{L[0]}'; os.makedirs(d); [os.symlink(os.path.abspath(F[l][k]), f'{d}/e{n:04}.png') for n, k in enumerate(L + [L[-1]])]
            subprocess.run(['ffmpeg', '-v', 'error', '-framerate', str(30 / p), '-i', f'{d}/e%04d.png', '-vf', 'minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1', f'{d}/s%04d.png'], check=True)
            for n, q in enumerate(sorted(glob.glob(d + '/s*.png'))): out.setdefault(L[0] + n, q)
            out.update({k: F[l][k] for k in L})  # donde hay cuadro real, va el real
        return out
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex: Q = dict(zip(F, ex.map(suelto, F)))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', banda, '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '18M', '-bufsize', '36M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(DUR), sal], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): t = n / FPS; l, u, _ = toma(t); k = min(Q[l], key=lambda q: abs(q - int(u * 30 + .501))); ff.stdin.write(compone(Image.open(Q[l][k]), t, n).tobytes())
    ff.stdin.close(); ff.wait()
