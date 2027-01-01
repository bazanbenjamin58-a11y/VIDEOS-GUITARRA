"""Edición del 722: python3 edita.py CUADROS BANDA.wav SALIDA.mp4        |   python3 edita.py CUADROS prueba SALIDA.jpg 0.1 5 …   (imágenes sueltas)
Texto alineado a la izquierda, siempre dentro de la zona segura de Instagram (y 230-1440, los 230 px de la derecha libres)."""
import sys, os, glob, json, re, subprocess, tempfile, numpy as np
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, DUR, X0, ANCHO = 1080, 1920, 30, 28.3, 72, 778
TOMAS = [('A', 0), ('B', 3.55), ('C', 7.2), ('D', 11.0), ('E', 13.6), ('F', 20.05), ('G', 23.15)]
CREMA, AMBAR = (246, 234, 214), (245, 168, 62)
gl = lambda s: ImageFont.truetype(AQ + '/../../proyectos3d/web/gloock.ttf', s)
def ins(s, w=600): f = ImageFont.truetype(AQ + '/../../proyectos3d/web/instrument.ttf', s); f.set_variation_by_axes([100, w] if f.get_variation_axes()[0]['name'] in (b'Width', 'Width') else [w, 100]); return f
TIT = [(0, 3.4, ['El sonido', 'de Netflix', 'esconde una', 'guitarra'], None, 112), (7.45, 10.9, ['El anillo'], 'Capa 1', 132), (11.1, 13.5, ['El yunque'], 'Capa 2', 132), (14.1, 17.0, ['La guitarra,', 'al revés'], 'Capa 3', 124), (20.35, 23.0, ['Casi fue', 'una cabra'], None, 124)]
PIE = [(7.7, 10.9, 'Lon Bender, diseñador de sonido')]
TXT = 'Este sonido lo escuchaste mil veces. Y adentro, hay una guitarra escondida. Lon Bender golpeó su anillo de casado contra un mueble. Le sumó un yunque, en cámara lenta. Y después, una guitarra eléctrica… al revés. Por eso sentís que el sonido se abre. Casi termina con el balido de una cabra. La próxima vez que lo escuches, buscá la guitarra.'.split()
PAL = [(w, a + .3, b + .3) for w, (_, a, b) in zip(TXT, json.load(open(AQ + '/palabras.json')))]; assert len(TXT) == len(json.load(open(AQ + '/palabras.json')))
FS = ins(60, 600)
CORTES = 'Este sonido lo escuchaste mil veces.|Y adentro, hay una guitarra escondida.|Lon Bender golpeó|su anillo de casado|contra un mueble.|Le sumó un yunque,|en cámara lenta.|Y después, una guitarra eléctrica…|al revés.|Por eso sentís|que el sonido se abre.|Casi termina con|el balido de una cabra.|La próxima vez que lo escuches,|buscá la guitarra.'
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
            for a2, b2, q in PIE:
                if a2 >= a and b2 <= b and t >= a2: letra(d, (X0 + 4 + d.textlength(chico + '  ', font=ins(40, 600)), 250), q, ins(40, 500), CREMA, .85 * ease((t - a2) / .5) * sale)
    if t > 26.65:
        k = ease((t - 27.1) / .5); letra(d, (X0, 1240), 'Mundo Guitarra', gl(76), CREMA, k); letra(d, (X0 + 3, 1340), '@mundoguitarrab', ins(40, 500), AMBAR, k)
    for i, g in enumerate(GR):
        ini = g[0][1] - .06; fin = min(g[-1][2] + .45, GR[i + 1][0][1] - .06) if i + 1 < len(GR) else g[-1][2] + .3
        if ini <= t < fin:
            ren, x = [[]], 0
            for w in g:
                n = d.textlength(w[0] + ' ', font=FS)
                if x + n > ANCHO: ren.append([]); x = 0
                ren[-1].append((w, x)); x += n
            y = 1372 - 74 * len(ren); al = ease((t - ini) / .12)
            for r in ren:
                for (w, a, b), x in r: letra(d, (X0 + x, y), w, FS, AMBAR if a - .03 <= t < b + .05 else CREMA, al * (1 if t >= a - .03 else .5))
                y += 74
    return im
# degradés para que el texto se lea siempre + viñeta
yy = np.arange(H)[:, None]; SOM = 1 - .62 * np.clip((yy - 1080) / 230, 0, 1) * np.clip((1620 - yy) / 160, 0, 1) - .45 * np.clip((620 - yy) / 330, 0, 1); SOM = np.repeat(SOM, W, 1)[..., None].astype(np.float32)
RU = np.random.default_rng(3).normal(0, 3.2, (8, H, W, 1)).astype(np.float32)
def compone(im, t, n):
    q = np.asarray(im.convert('RGB').resize((W, H), Image.LANCZOS) if im.size != (W, H) else im.convert('RGB'), np.float32) * SOM; c = np.asarray(capa(t), np.float32); a = c[..., 3:] / 255
    som = np.asarray(Image.fromarray(c[..., 3].astype(np.uint8)).resize((W // 12, H // 12)).resize((W, H), Image.BICUBIC), np.float32)[..., None] / 255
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
        return out
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex: Q = dict(zip(F, ex.map(suelto, F)))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', banda, '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '18M', '-bufsize', '36M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(DUR), sal], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): t = n / FPS; l, u, _ = toma(t); k = min(Q[l], key=lambda q: abs(q - int(u * 30 + .501))); ff.stdin.write(compone(Image.open(Q[l][k]), t, n).tobytes())
    ff.stdin.close(); ff.wait()
