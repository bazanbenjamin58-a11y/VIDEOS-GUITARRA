"""Objetos compartidos entre estilos (nube, lluvia, fuego, flechas, palomita...)."""
from motor import *

NUBE = [(-120, 22, 62), (-55, -28, 84), (40, -22, 76), (118, 24, 60), (0, 30, 78), (-60, 34, 60), (62, 36, 58)]
def nube(img, cx, cy, esc=1.0, relleno=(255, 255, 255), borde=(25, 25, 25), w=10):
    if borde is not None:
        for x, y, r in NUBE: circ(img, (cx + x * esc, cy + y * esc), r * esc + w / 2, borde)
    for x, y, r in NUBE: circ(img, (cx + x * esc, cy + y * esc), max(1, r * esc - (w / 2 if borde is not None else 0)), relleno)

def lluvia(img, t, x0, x1, y0, yfun, col, n=16, vel=620, largo=34, w=6, seed=0, incl=0.0):
    """Gotas que caen de y0 hasta yfun(x). Devuelve lista de impactos recientes."""
    hits = []
    for i in range(n):
        x = x0 + (x1 - x0) * azar(seed, i, 1); ph = azar(seed, i, 2)
        yf = yfun(x) if callable(yfun) else yfun
        ciclo = (yf - y0) / vel + 0.12
        u = ((t / ciclo) + ph) % 1.0; y = y0 + u * ciclo * vel
        if y < yf:
            linea(img, (x + incl * (y - y0), max(y0, y - largo)), (x + incl * (y - y0), y), col, w)
        else:
            k = (y - yf) / (0.12 * vel); hits.append((x + incl * (yf - y0), yf, k))
    return hits

def salpica(img, hits, col, w=4, r=16):
    for x, y, k in hits:
        linea(img, (x - r * k, y - 4 - 10 * k * (1 - k) * 4), (x - r * k - 5, y - 8 - 10 * k * (1 - k) * 4), col, w)
        linea(img, (x + r * k, y - 4 - 10 * k * (1 - k) * 4), (x + r * k + 5, y - 8 - 10 * k * (1 - k) * 4), col, w)

def lengua(x, y, ancho, alto, vaiven):
    L = [(x - ancho / 2, y), (x - ancho * 0.55, y - alto * 0.3), (x - ancho * 0.25 + vaiven * 0.5, y - alto * 0.72),
         (x + vaiven, y - alto), (x + ancho * 0.22 + vaiven * 0.5, y - alto * 0.66), (x + ancho * 0.55, y - alto * 0.28), (x + ancho / 2, y)]
    return suave(L, 6)

def fuego(img, x, y, ancho, alto, t, cols=((214, 60, 20), (245, 140, 20), (255, 220, 90)), seed=0, n=4):
    if alto < 3: return
    for k, col in enumerate(cols):
        s = (1.0, 0.68, 0.38)[k]
        for j in range(n):
            off = (j - (n - 1) / 2) / max(1, n - 1)
            h = alto * s * (1 - 0.55 * abs(off) * 1.6) * (0.78 + 0.22 * math.sin(t * (8 + j * 1.3) + j * 2.1 + seed) + 0.12 * math.sin(t * 19 + j + k))
            v = math.sin(t * (5 + j) + j * 1.7 + seed) * h * 0.14
            poli(img, lengua(x + off * ancho * 0.75 * s, y, ancho * 0.5 * s, max(4, h), v), col)

def palomita(img, x, y, tam, k, col, w=12):
    """Check animado: k 0..1."""
    pts = [(x - tam * 0.5, y), (x - tam * 0.12, y + tam * 0.38), (x + tam * 0.55, y - tam * 0.42)]
    P = parcial(pts, k)
    if len(P) > 1: polilinea(img, P, col, w)

def flecha(img, a, b, col, w=8, punta=26, k=1.0):
    a = np.asarray(a, float); b = np.asarray(b, float); b = a + (b - a) * k
    d = b - a; L = np.linalg.norm(d)
    if L < 2: return
    d /= L; nrm = np.array([-d[1], d[0]])
    linea(img, a, b, col, w)
    polilinea(img, [b - d * punta + nrm * punta * 0.6, b, b - d * punta - nrm * punta * 0.6], col, w)

def estrella_pts(cx, cy, r1, r2, n=5, rot=-90):
    return [(cx + (r1 if i % 2 == 0 else r2) * math.cos(math.radians(rot + i * 180 / n)),
             cy + (r1 if i % 2 == 0 else r2) * math.sin(math.radians(rot + i * 180 / n))) for i in range(2 * n)]

def pasto(pl, img, x, y, h=22, col=None, w=None):
    pl.camino(img, [(x - 10, y), (x - 14, y - h * 0.8)], col, w); pl.camino(img, [(x, y), (x + 1, y - h)], col, w); pl.camino(img, [(x + 10, y), (x + 15, y - h * 0.75)], col, w)

def confeti(img, t, t0, n=60, cols=((255, 90, 90), (255, 200, 40), (60, 180, 250), (80, 210, 120)), seed=0, cx=W / 2, cy=700):
    if t < t0: return
    u = t - t0
    for i in range(n):
        a = azar(seed, i, 1) * 2 * math.pi; v = 500 + 900 * azar(seed, i, 2)
        x = cx + math.cos(a) * v * u * 0.8; y = cy + math.sin(a) * v * u * 0.6 - 500 * u + 900 * u * u
        r = 360 * azar(seed, i, 3) + u * 500 * (azar(seed, i, 4) - 0.5); s = 12 + 12 * azar(seed, i, 5)
        c = cols[i % len(cols)]; rr = math.radians(r); dx, dy = math.cos(rr) * s, math.sin(rr) * s
        poli(img, [(x - dx, y - dy), (x - dy * 0.5, y + dx * 0.5), (x + dx, y + dy), (x + dy * 0.5, y - dx * 0.5)], c)
