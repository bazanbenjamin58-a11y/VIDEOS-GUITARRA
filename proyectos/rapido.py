"""Cuadro rápido (desde el #179): el mismo aspecto que comun.base + tarjetas + cámara, compuesto directo en 1080x1920 con OpenCV.

Antes cada cuadro se armaba entero a 2160x3840 (fondo, sombra, personaje, tarjetas) y recién ahí se achicaba. Acá cada pieza se
dibuja igual que siempre a doble tamaño, pero en un lienzo chico, y se pega ya ubicada por la cámara. Tarda unas 8 veces menos.
Lo usa formato36.modulo() solo si está OpenCV (`pip install opencv-python-headless`); con LENTO=1 se fuerza el camino viejo.
"""
import math, os, glob, hashlib, shutil
import numpy as np
from PIL import Image
from palitos import *
import comun
from personajes import personaje

try:
    import cv2
    cv2.setNumThreads(1)
except ImportError:
    cv2 = None
ACTIVO = cv2 is not None and not os.environ.get("LENTO")
GRANO = 1.6     # grano de película (antes 3.0: Instagram lo volvía ruido y gastaba bits)


# ---------------------------------------------------------------- composición
def encima(img, fg, x, y):
    """pega fg (RGBA con el color ya multiplicado por el alfa) sobre img (RGB) en (x, y)"""
    h, w = fg.shape[:2]
    roi = img[y:y + h, x:x + w]
    inv = cv2.bitwise_not(fg[..., 3])
    cv2.add(cv2.multiply(roi, cv2.merge((inv, inv, inv)), scale=1 / 255), fg[..., :3], dst=roi)


def sombreado(fg, f):
    """volumen de comun.volumen (borde claro, borde oscuro y contornos), calculado ya en el tamaño final. f = escala"""
    a = fg[..., 3]
    lleno = cv2.threshold(a, 0, 255, cv2.THRESH_BINARY)[1]
    b7 = cv2.GaussianBlur(a, (0, 0), 3.5 * f)
    b5 = cv2.GaussianBlur(a, (0, 0), 2.5 * f)

    def corre(m, d):
        return cv2.warpAffine(m, np.float32([[1, 0, d], [0, 1, d]]), (m.shape[1], m.shape[0]), flags=cv2.INTER_LINEAR)
    sombra, brillo = cv2.subtract(lleno, corre(b7, 7 * f)), cv2.subtract(lleno, corre(b5, -4.2 * f))
    quita = cv2.addWeighted(cv2.addWeighted(sombra, 0.5, cv2.subtract(lleno, b7), 0.22, 0), 1, brillo, 0.45, 0)
    m = cv2.bitwise_not(quita)
    n = cv2.multiply(cv2.convertScaleAbs(brillo, alpha=0.45), a, scale=1 / 255)
    rgb = cv2.add(cv2.multiply(fg[..., :3], cv2.merge((m, m, m)), scale=1 / 255), cv2.merge((n, n, n)))
    return cv2.merge((*cv2.split(cv2.min(rgb, cv2.merge((a, a, a)))), a))


def pega(img, tile, cx, cy, q, ang=0.0, alfa=1.0, f=1.0):
    """tile: imagen PIL RGBA a doble tamaño, o ya lista (sombreada y con el color multiplicado por el alfa) como matriz.
    (cx, cy): centro en pantalla. q: escala. ang: grados, sentido antihorario"""
    lista = isinstance(tile, np.ndarray)
    src = tile if lista else np.asarray(tile if tile.mode == "RGBa" else tile.convert("RGBa"))
    th, tw = src.shape[:2]
    c, s = math.cos(math.radians(ang)) * q, math.sin(math.radians(ang)) * q
    hw, hh = (abs(c) * tw + abs(s) * th) / 4, (abs(s) * tw + abs(c) * th) / 4
    x0, x1 = max(0, int(cx - hw) - 1), min(W, int(math.ceil(cx + hw)) + 1)
    y0, y1 = max(0, int(cy - hh) - 1), min(H, int(math.ceil(cy + hh)) + 1)
    if x1 <= x0 or y1 <= y0:
        return
    ux, uy = 0.5 - tw / 2, 0.5 - th / 2
    M = np.float64([[c, s, c * ux + s * uy + 2 * (cx - x0) - 0.5], [-s, c, -s * ux + c * uy + 2 * (cy - y0) - 0.5]])
    g = cv2.warpAffine(src, M, ((x1 - x0) * 2, (y1 - y0) * 2), flags=cv2.INTER_LINEAR if q >= 1 else cv2.INTER_AREA)
    g = cv2.resize(g, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    if not lista:
        g = sombreado(g, f * q)
    if alfa < 1:
        g = cv2.convertScaleAbs(g, alpha=alfa)
    encima(img, g, x0, y0)


# ---------------------------------------------------------------- fondo
FOCAL = 1346.0  # distancia focal de los fondos 3D (71 grados de alto), en pixeles de 1080x1920


class Capas:
    """separa un fondo 3D en capas según su mapa de distancias (fondos/prof), como una maqueta de cartón: cada capa sigue un poco por
    detrás de la que tiene adelante, así cuando la cámara se mueve asoma lo de atrás y las líneas rectas siguen rectas"""
    RELLENO = 46     # pixeles que cada capa se mete por detrás de la de adelante

    def __init__(self, f, im, px, py):
        d = self.limpia(cv2.imread(f, cv2.IMREAD_GRAYSCALE))
        self.piso = d[py - 8:py + 8].copy()
        pie = self.pie(px)
        ts = self.umbrales(d)
        self.capas = []      # de atrás para adelante: (imagen, distancia, transparencia, mínimo y máximo de la transparencia por zonas)
        for j in range(len(ts) + 1):
            img, dj = self.pela(im, d, ts[j]) if j < len(ts) else (im, d)
            if j == 0:
                self.capas.append((img, self.chico(dj - pie), None, None, None))
                continue
            m = dj >= ts[j - 1]
            _, gx, gy = self.cerca(m)
            dm = np.where(m, dj, cv2.dilate(dj, disco(9))[gy, gx])
            al = cv2.GaussianBlur(m.astype(np.uint8) * 255, (0, 0), 0.7)
            zona = al.reshape(H // 16, 16, W // 24, 24)
            self.capas.append((img, self.chico(dm - pie), al, zona.min((1, 3)), zona.max((1, 3))))
        self.extremos()

    def pie(self, px):   # el piso bajo los pies queda quieto; adelante y atrás se mueven en sentidos opuestos
        return float(np.median(self.piso[:, px - 80:px + 80]))

    def extremos(self):
        self.k = [min(float(c[1].min()) for c in self.capas), 0.0, max(float(c[1].max()) for c in self.capas)]

    # -- separar un fondo lleva unos 15 s de procesador: con CAPAS=carpeta queda guardado para los demás videos que lo usan
    def guarda(self, dire, px):
        tmp = f"{dire}.{os.getpid()}"
        os.makedirs(tmp, exist_ok=True)
        pie = self.pie(px)
        np.save(f"{tmp}/piso.npy", self.piso)
        for j, c in enumerate(self.capas):
            for nom, a in zip(("img", "dis", "al", "mi", "ma"), (c[0], c[1] + np.float32(pie), *c[2:])):
                if a is not None:
                    np.save(f"{tmp}/{j}{nom}.npy", a)
        try:
            os.rename(tmp, dire)
        except OSError:      # otro proceso lo guardó primero
            shutil.rmtree(tmp, ignore_errors=True)

    @classmethod
    def abre(cls, dire, px):
        s = cls.__new__(cls)
        s.piso, s.capas = np.load(f"{dire}/piso.npy"), []
        pie, j = np.float32(s.pie(px)), 0
        while os.path.exists(f"{dire}/{j}img.npy"):
            al = [np.load(f"{dire}/{j}{n}.npy") for n in ("al", "mi", "ma")] if j else [None] * 3
            s.capas.append((np.load(f"{dire}/{j}img.npy", mmap_mode="r"), np.load(f"{dire}/{j}dis.npy") - pie, *al))
            j += 1
        s.extremos()
        return s

    @staticmethod
    def limpia(d):
        lineas = np.zeros_like(d)
        for i in range(12):  # sin motas, copos ni chispas: solo lo que mide 17 pixeles en alguna dirección
            k = np.zeros((17, 17), np.uint8)
            c, s_ = math.cos(math.pi * i / 12) * 8, math.sin(math.pi * i / 12) * 8
            cv2.line(k, (round(8 - c), round(8 - s_)), (round(8 + c), round(8 + s_)), 1)
            lineas = cv2.max(lineas, cv2.morphologyEx(d, cv2.MORPH_OPEN, k))
        for _ in range(12):
            lineas = cv2.min(cv2.dilate(lineas, disco(3)), d)                      # lo pegado a un objeto (lamparitas, clavijas) vuelve entero
        d = cv2.max(lineas, cv2.morphologyEx(lineas, cv2.MORPH_CLOSE, disco(31)))  # las cuerdas de un arpa se mueven con el arpa
        d = cv2.dilate(d, disco(5))                                                # cada cosa lleva un borde finito de lo que tiene atrás
        return cv2.GaussianBlur(np.minimum(d.astype(np.float32) * (0.8 / 255), 0.42), (0, 0), 0.8)

    @staticmethod
    def umbrales(d):
        """las distancias por donde conviene cortar: que cada borde importante tenga un corte entre lo de adelante y lo de atrás"""
        sube = cv2.dilate(d, disco(7))
        borde = sube - d > 0.02
        kf, kn = d[borde][::3], sube[borde][::3]
        falta, ts = np.ones(len(kf), bool), []
        while len(ts) < 5 and falta.sum() > max(60, 0.01 * len(kf)):
            q = np.arange(0.02, 0.41, 0.004)
            n = np.array([(falta & (kf < t - 0.003) & (kn > t + 0.003)).sum() for t in q])
            t = float(np.median(q[n >= n.max() * 0.97]))
            ts.append(t)
            falta &= ~((kf < t) & (kn >= t))
        return sorted(ts)

    def pela(self, im, d, t):
        """saca del fondo lo que está más cerca que t, a RELLENO pixeles de cada borde, y completa con lo que sigue por detrás"""
        borde = (d < t) & (cv2.dilate(d, disco(7)) >= t) & (cv2.dilate(d, disco(7)) - d > 0.02)
        if not borde.any():
            return im, d
        de, _, _ = self.cerca(borde)
        saca = ((d >= t) & (de <= self.RELLENO)).astype(np.uint8)
        tapa = cv2.dilate(saca, disco(5)) > 0
        libre = (d < t) & ~tapa
        if not libre.any():
            return im, d
        _, cx, cy = self.cerca(libre)
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        largo = np.maximum(np.hypot(cx - x, cy - y), 1)
        mx, my = cx.astype(np.float32), cy.astype(np.float32)
        for q in (2, largo * 0.9):  # copia espejada de lo que sigue al borde; si ahí hay otra cosa, el punto libre más cercano
            nx, ny = np.clip(cx + (cx - x) / largo * q, 0, W - 1), np.clip(cy + (cy - y) / largo * q, 0, H - 1)
            va = libre[ny.astype(int), nx.astype(int)]
            mx, my = np.where(va, nx, mx), np.where(va, ny, my)
        # la cámara va sobre todo de costado: si hay algo libre cerca en la misma fila, se sigue de ahí (las tablas y los techos continúan)
        izq = np.maximum.accumulate(np.where(libre, x, -9999), axis=1)
        der = np.minimum.accumulate(np.where(libre, x, 9999)[:, ::-1], axis=1)[:, ::-1]
        lado = np.where(x - izq <= der - x, -1, 1)
        dist = np.minimum(x - izq, der - x)
        fila = tapa & (dist < 64) & (dist <= 1.5 * largo + 1)   # en un cable casi horizontal, no
        for q in (0, 2, dist * 0.9):
            nx = np.clip(x + lado * (dist + q), 0, W - 1)
            va = fila & libre[y.astype(int), nx.astype(int)]
            mx, my = np.where(va, nx, mx), np.where(va, y, my)
        e, g = im.shape[1] / W, im.shape[0] / H
        tam = (im.shape[1], im.shape[0])
        yy, xx = np.mgrid[0:tam[1], 0:tam[0]].astype(np.float32)
        va = cv2.resize(tapa.astype(np.uint8), tam, interpolation=cv2.INTER_NEAREST) > 0
        mx = np.where(va, (cv2.resize(mx.astype(np.float32), tam, interpolation=cv2.INTER_NEAREST) + 0.5) * e, xx)
        my = np.where(va, (cv2.resize(my.astype(np.float32), tam, interpolation=cv2.INTER_NEAREST) + 0.5) * g, yy)
        llena = cv2.remap(im, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
        va = cv2.GaussianBlur(va.astype(np.uint8) * 255, (0, 0), 1.2)
        no = cv2.bitwise_not(va)
        suave = cv2.GaussianBlur(llena, (0, 0), 1.2, sigmaY=3)
        llena = cv2.add(cv2.multiply(llena, cv2.merge((no, no, no)), scale=1 / 255), cv2.multiply(suave, cv2.merge((va, va, va)), scale=1 / 255))
        tapa = cv2.dilate(saca, disco(9)) > 0
        _, cx, cy = self.cerca((d < t) & ~tapa)
        return llena, np.where(tapa, cv2.erode(d, disco(5))[cy, cx], d).astype(np.float32)

    @staticmethod
    def cerca(m):
        """distancia y coordenadas del pixel de la máscara m más cercano a cada punto"""
        de, lab = cv2.distanceTransformWithLabels((~m).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
        y, x = np.nonzero(m)
        t = np.zeros((2, int(lab.max()) + 1), np.int32)
        t[0, lab[y, x]], t[1, lab[y, x]] = x, y
        return de, t[0][lab], t[1][lab]

    @staticmethod
    def chico(d):  # los saltos chicos que quedaron dentro de una capa se vuelven suaves
        d = cv2.GaussianBlur(cv2.dilate(d.astype(np.float32), disco(5)), (0, 0), 3.5)
        return cv2.resize(d, (W // 2, H // 2), interpolation=cv2.INTER_AREA)


def disco(q):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (q, q))


VERSION = 1      # cambiarlo si cambia la forma de separar las capas o el acabado del fondo
ESCALA = 1.5     # tamaño de los fondos separados en capas, respecto de 1080x1920


def carpeta(n):
    """donde se guardan las capas del fondo n (None si no se usa el guardado)"""
    f, g = comun.FONDOS + f"prof/prof_{n:02d}.png", glob.glob(comun.FONDOS + f"fondo_{n:02d}_*.jpg")
    if not os.environ.get("CAPAS") or os.environ.get("PLANO") or not g or not os.path.exists(f):
        return None
    k = hashlib.sha1(repr([VERSION, ESCALA, comun.GROUND] + [hashlib.sha1(open(x, "rb").read()).hexdigest() for x in (g[0], f)]).encode())
    return os.path.join(os.environ["CAPAS"], f"{n:02d}_{k.hexdigest()[:12]}")


def guardados(ctx, SPEC):
    """los fondos de este video que ya están separados y guardados: {n: Capas}"""
    px = W - SPEC.get("pos_x", 250) if SPEC.get("espejo") else SPEC.get("pos_x", 250)
    ctx.carpetas = {n: carpeta(n) for n in {n for _, n in SPEC["fondos"]}}
    return {n: Capas.abre(d, px) for n, d in ctx.carpetas.items() if d and os.path.isdir(d)}


def preparar(ctx):
    px, py = ctx.SPEC.get("pos_x", 250), comun.GROUND + 6
    px = W - px if ctx.SPEC.get("espejo") else px
    ctx.fnp, ctx.prof, ctx.ult, ya = [], {}, None, {}
    for j, (a, im) in enumerate(ctx.fondos):   # el último es otra vez el primero, para empalmar el loop
        if id(im) not in ya:
            c, n = im, ctx.SPEC["fondos"][j][1]
            f = comun.FONDOS + f"prof/prof_{n:02d}.png"
            if not isinstance(im, Capas):
                c = np.asarray(im)
                if os.path.exists(f) and not os.environ.get("PLANO"):
                    c = Capas(f, cv2.resize(c, (int(W * ESCALA), int(H * ESCALA)), interpolation=cv2.INTER_AREA), px, py)
                    if ctx.carpetas.get(n):
                        c.guarda(ctx.carpetas[n], px)
            ya[id(im)] = c
            if isinstance(c, Capas):
                ctx.prof[id(c)] = c
        ctx.fnp.append((a, ya[id(im)]))
    ctx.fondos = [(a, None) for a, _ in ctx.fondos]
    # sombra en el piso: una sola vez
    x = ctx.SPEC.get("pos_x", 250)
    som = Image.new("L", (440 * 2, 200 * 2), 0)
    Pen(som, 2, ox=220 - x, oy=100 - comun.GROUND).ellipse(x - 120, comun.GROUND - 14, x + 120, comun.GROUND + 22, fill=140)
    m = cv2.GaussianBlur(np.asarray(som), (0, 0), 18)
    ctx.sombra = cv2.merge([cv2.multiply(m, k / 255.0) for k in (10, 6, 20)] + [m])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ctx.yy, ctx.xx = yy, xx
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.46) / (H * 0.62)) ** 2)
    v = ((1 - 0.32 * np.clip(r - 0.45, 0, 1) ** 1.4) * 255 + 0.5).astype(np.uint8)
    ctx.vin = cv2.merge((v, v, v))
    g = np.random.default_rng(1).normal(0, GRANO, (H + 64, W + 64))
    mas, men = np.clip(np.rint(g), 0, 255).astype(np.uint8), np.clip(np.rint(-g), 0, 255).astype(np.uint8)
    ctx.grano = cv2.merge((mas, mas, mas)), cv2.merge((men, men, men))


def vista(ctx, cam):
    z, cx, cy = cam
    hw, hh = W / 2 / z, H / 2 / z
    return z, clamp(cx, hw, W - hw) - hw, clamp(cy, hh, H - hh) - hh


EMPUJE = 0.4


def camara3d(ctx, t, desde):
    a = 2 * math.pi * t / ctx.dur
    # al entrar cada escenario lo del fondo arranca más cerca y se acomoda en un segundo; el final vuelve a ese lugar para empalmar el loop
    if desde > ctx.dur - 1.3:
        emp = 1.0
    else:
        emp = max(1 - ramp(t, max(desde - 0.3, 0), 1.0), 0 if ctx.fnp[-1][0] > ctx.dur - 1.3 else ramp(t, ctx.dur - 0.8, 0.8))
    return 0.076 * math.sin(a), 0.028 * math.sin(2 * a), 0.12 * math.cos(a), emp


REJA = np.stack(np.meshgrid(np.linspace(0, W, 5), np.linspace(0, H, 7))).reshape(2, -1)


def donde(p, cam3, v):
    """a qué punto del fondo mira una reja de puntos de la pantalla, para lo más lejano, lo del medio y lo más cercano"""
    (z, vx, vy), (tx, ty, dz, emp), r = v, cam3, []
    x, y = W / 2 + (vx + REJA[0] / z - W / 2) / 1.055, H / 2 + (vy + REJA[1] / z - H / 2) / 1.055
    for k in p.k:
        e = min(k, 0) * EMPUJE * emp
        r.append((x - k * (FOCAL * tx + (x - W / 2) * dz) + e * (x - W / 2), y - k * (FOCAL * ty + (y - H / 2) * dz) + e * (y - H / 2)))
    return np.array(r)


def fondo3d(ctx, p, t, v, desde=0.0):
    """el fondo se vuelve a calcular recién cuando se corrió 0,8 pixeles desde la última vez (o a los cuatro cuadros)"""
    c3 = camara3d(ctx, t, desde)
    m = donde(p, c3, v)
    u = ctx.ult
    if u and u[0] is p and u[4] == desde and 0 < t - u[1] < 3.5 / FPS and np.hypot(*(m - u[2]).transpose(1, 0, 2)).max() < 0.8:
        return u[3].copy()
    img = encuadre3d(ctx, p, c3, v)
    ctx.ult = (p, t, m, img.copy(), desde)
    return img


def encuadre3d(ctx, p, cam3, v):
    """el fondo visto por una cámara que se mueve de verdad: cada punto se corre según su distancia. Da una vuelta por video"""
    z, vx, vy = v
    tx, ty, dz, emp = cam3
    m, tw, th, ma = 1 / 1.055, 216, 192, 52 + int(100 * EMPUJE * emp)
    e, g = p.capas[0][0].shape[1] / W, p.capas[0][0].shape[0] / H
    img = np.empty((H, W, 3), np.uint8)
    for y0 in range(0, H, th):
        for x0 in range(0, W, tw):
            # posición de cada pixel de salida dentro del fondo, sin mover (a mitad de tamaño y con un punto de más por lado)
            lx, ly = np.arange(x0 - 1, x0 + tw + 2, 2, dtype=np.float32), np.arange(y0 - 1, y0 + th + 2, 2, dtype=np.float32)
            lx, ly = W / 2 + (vx + lx / z - W / 2) * m, H / 2 + (vy + ly / z - H / 2) * m
            c0, c1 = max(0, int(lx[0] - ma) // 24), min(W // 24, int(lx[-1] + ma) // 24 + 1)
            f0, f1 = max(0, int(ly[0] - ma) // 16), min(H // 16, int(ly[-1] + ma) // 16 + 1)
            usa = [0]
            for j in range(1, len(p.capas)):
                if p.capas[j][4][f0:f1, c0:c1].max() > 0:
                    usa.append(j)
                    if p.capas[j][3][f0:f1, c0:c1].min() == 255:
                        usa = [j]  # tapa todo: lo de atrás no se ve
            x, y = np.meshgrid(lx, ly)
            ax, ay = FOCAL * tx + (x - W / 2) * dz, FOCAL * ty + (y - H / 2) * dz
            ex, ey = (x - W / 2) * EMPUJE * emp, (y - H / 2) * EMPUJE * emp
            roi = None
            for j in usa:
                im, d, al = p.capas[j][:3]
                px, py = x, y
                for _ in range(3):
                    k = cv2.remap(d, px / 2 - 0.5, py / 2 - 0.5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                    px, py = x - k * ax, y - k * ay
                    if emp > 0:
                        k = np.minimum(k, 0)
                        px, py = px + k * ex, py + k * ey
                px = cv2.resize(px, (tw + 4, th + 4), interpolation=cv2.INTER_LINEAR)[2:-2, 2:-2]
                py = cv2.resize(py, (tw + 4, th + 4), interpolation=cv2.INTER_LINEAR)[2:-2, 2:-2]
                fg = cv2.remap(im, px * e - 0.5, py * g - 0.5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
                if roi is None:
                    roi = fg
                    continue
                al = cv2.remap(al, px - 0.5, py - 0.5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                no = cv2.bitwise_not(al)
                roi = cv2.add(cv2.multiply(roi, cv2.merge((no, no, no)), scale=1 / 255), cv2.multiply(fg, cv2.merge((al, al, al)), scale=1 / 255))
            img[y0:y0 + th, x0:x0 + tw] = roi
    return img


def encuadre(ctx, im, t, v, desde=0.0):
    if id(im) in ctx.prof:
        return fondo3d(ctx, ctx.prof[id(im)], t, v, desde)
    z, vx, vy = v
    a = 2 * math.pi * t / ctx.dur
    x = (im.shape[1] - W * SS) * (0.5 + 0.48 * math.sin(a))
    y = (im.shape[0] - H * SS) * (0.5 + 0.3 * math.sin(a * 2))
    k = SS / z
    M = np.float64([[k, 0, x + SS * vx + k / 2 - 0.5], [0, k, y + SS * vy + k / 2 - 0.5]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


def transicion(ctx, tipo, a, b, k):
    k = smooth(k)
    if tipo == "fundido":
        return cv2.addWeighted(a, 1 - k, b, k, 0)
    if tipo == "circulo":
        m = k * math.hypot(W, H) * 0.62 - np.sqrt((ctx.xx - W / 2) ** 2 + (ctx.yy - H / 2) ** 2)
    elif tipo == "persiana":
        m = k * H / 9 + 0.5 - ctx.yy % (H / 9)
    else:
        m = -H * 0.25 + k * (W + H * 0.25) + H * 0.25 * (1 - ctx.yy / H) - ctx.xx
    m = (np.clip(m + 0.5, 0, 1) * 255).astype(np.uint8)
    m3, i3 = cv2.merge((m, m, m)), cv2.bitwise_not(m)
    return cv2.add(cv2.multiply(b, m3, scale=1 / 255), cv2.multiply(a, cv2.merge((i3, i3, i3)), scale=1 / 255))


def mancha(img, x, y, r, col, alfa, dibuja):
    """mezcla una forma chica: dibuja(mascara, punto) con punto -> coordenadas en 1/16 de pixel"""
    x0, y0 = int(x - r) - 2, int(y - r) - 2
    n = int(2 * r) + 5
    x1, y1 = x0 + n, y0 + n
    if x1 <= 0 or y1 <= 0 or x0 >= W or y0 >= H or alfa <= 0:
        return
    m = np.zeros((n, n), np.uint8)
    dibuja(m, lambda px, py: (int(round((px - x0 - 0.5) * 16)), int(round((py - y0 - 0.5) * 16))))
    a, b, c, d = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    m = m[b - y0:d - y0, a - x0:c - x0, None].astype(np.float32) * (alfa / 65025)
    roi = img[b:d, a:c]
    roi[:] = (roi + (np.float32(col) - roi) * m + 0.5).astype(np.uint8)


def ambiente(img, tipo, t, v):
    """las mismas partículas de comun.ambiente"""
    z, vx, vy = v
    for i in range(16):
        r1, r2, r3 = (i * 0.618) % 1, (i * 0.377 + 0.2) % 1, (i * 0.739 + 0.5) % 1
        u = (r2 + t * (0.05 + 0.05 * r3)) % 1
        x = (1080 * r1 + 40 * math.sin(t * (0.8 + r3) + i) - vx) * z
        a = int(190 * math.sin(math.pi * u))
        if tipo == "hojas":
            y, s, q = (1500 * u - vy) * z, (9 + 8 * r3) * z, t * 2 + i
            c, sn = math.cos(q) * s, math.sin(q) * s
            pts = [(x + 1.6 * c, y + 1.6 * sn), (x - 0.6 * sn, y + 0.6 * c), (x - 1.6 * c, y - 1.6 * sn), (x + 0.6 * sn, y - 0.6 * c)]
            mancha(img, x, y, 1.7 * s, ((250, 190, 80), (240, 130, 70), (150, 200, 90))[i % 3], a,
                   lambda m, P: cv2.fillPoly(m, [np.int32([P(*p) for p in pts])], 255, cv2.LINE_AA, 4))
        elif tipo == "notas":
            if i % 2:
                continue
            y, s = (1400 * (1 - u) - vy) * z, (13 + 7 * r3) * z

            def nota(m, P, x=x, y=y, s=s):
                g = max(1, int(round(s * 0.45)))
                cv2.circle(m, P(x, y), int(s * 16), 255, -1, cv2.LINE_AA, 4)
                cv2.line(m, P(x + s * 0.8, y), P(x + s * 0.8, y - s * 3.6), 255, g, cv2.LINE_AA, 4)
                cv2.line(m, P(x + s * 0.8, y - s * 3.6), P(x + s * 2.3, y - s * 2.6), 255, g, cv2.LINE_AA, 4)
            mancha(img, x, y, 4 * s, (255, 255, 255), a, nota)
        else:
            y, s = (1450 * (1 - u) - vy) * z, (4 + 7 * r3) * z
            for r, col, al in ((s * 2.2, (255, 210, 130), a // 4), (s, (255, 232, 170), a)):
                mancha(img, x, y, r, col, al, lambda m, P, r=r: cv2.circle(m, P(x, y), int(r * 16), 255, -1, cv2.LINE_AA, 4))


# partículas propias de cada escenario 3D (reemplazan a las luces u hojas sueltas; las notas se dibujan igual)
DE_ESCENA = {**{n: "nieve" for n in (101, 135, 148, 149)}, **{n: "chispas" for n in (93, 94, 124, 155)}, 127: "burbujas", 126: "petalos",
             **{n: "luciernagas" for n in (159, 150)}, **{n: "hojas" for n in (85, 139)}, **{n: "confeti" for n in (103, 144)},
             **{n: "polvo" for n in (80, 81, 95, 107, 108, 114, 122, 146, 151, 152, 153, 157, 158, 162)}}
CONFETI = ((250, 205, 60), (240, 80, 100), (80, 190, 240), (120, 210, 110), (250, 250, 250))


def de_escena(img, tipo, t, v):
    z, vx, vy = v
    punto = lambda x, y, r, col, al: mancha(img, x, y, r, col, al, lambda m, P: cv2.circle(m, P(x, y), int(r * 16), 255, -1, cv2.LINE_AA, 4))
    for i in range({"nieve": 46, "polvo": 30, "confeti": 26, "chispas": 24}.get(tipo, 16)):
        r1, r2, r3 = (i * 0.618034) % 1, (i * 0.377 + 0.2) % 1, (i * 0.7393 + 0.5) % 1
        if tipo == "nieve":  # la de adelante cae más rápido y es más grande
            s = 2.5 + 8.5 * r3 ** 2
            y = ((r2 + t * (0.03 + 0.014 * s)) % 1) * 2000 - 40
            punto((1080 * r1 + 34 * math.sin(t * (0.5 + r2) + i) - vx) * z, (y - vy) * z, s * z, (246, 250, 255), 120 + 90 * r3)
        elif tipo == "chispas":
            u = (r2 + t * (0.10 + 0.16 * r3)) % 1
            x, y = 1080 * r1 + 46 * math.sin(t * (1.2 + r3) + i * 2), 1260 - 860 * u
            a, s = 235 * math.sin(math.pi * u), (1.8 + 2.6 * r3) * z
            punto((x - vx) * z, (y - vy) * z, s * 3, (255, 130, 40), a / 5)
            punto((x - vx) * z, (y - vy) * z, s, (255, 196, 110), a)
        elif tipo == "luciernagas":
            x = 1080 * r1 + 90 * math.sin(t * (0.25 + 0.3 * r3) + i)
            y = 620 + 720 * r2 + 60 * math.sin(t * (0.35 + 0.3 * r1) + 2 * i)
            a = 230 * max(0, math.sin(t * (0.9 + r3) + 3 * i)) ** 1.5
            punto((x - vx) * z, (y - vy) * z, 13 * z, (190, 235, 90), a / 5)
            punto((x - vx) * z, (y - vy) * z, 3.4 * z, (240, 255, 170), a)
        elif tipo == "burbujas":
            u = (r2 + t * (0.05 + 0.05 * r3)) % 1
            x, y, s = 1080 * r1 + 30 * math.sin(t * 1.6 + i), 1500 - 1500 * u, (7 + 15 * r3) * z
            x, y, a = (x - vx) * z, (y - vy) * z, 170 * min(1, 6 * u, 6 * (1 - u))
            mancha(img, x, y, s + 3, (215, 245, 255), a, lambda m, P: cv2.circle(m, P(x, y), int(s * 16), 255, max(1, round(s * 0.16)), cv2.LINE_AA, 4))
            punto(x - s * 0.38, y - s * 0.4, s * 0.2, (255, 255, 255), a)
        elif tipo in ("petalos", "confeti"):
            u = (r2 + t * (0.05 + 0.06 * r3)) % 1
            x, y, s = (1080 * r1 + 70 * math.sin(t * (0.6 + r3) + i) - vx) * z, (1700 * u - 40 - vy) * z, (6 + 6 * r3) * z
            c, sn, k = math.cos(t * 1.7 + i) * s, math.sin(t * 1.7 + i) * s, 0.35 + 0.65 * abs(math.sin(t * 2.3 + 2 * i))  # gira en el aire
            pts = [(x + 1.5 * c - k * sn, y + 1.5 * sn + k * c), (x - 1.5 * c - k * sn, y - 1.5 * sn + k * c),
                   (x - 1.5 * c + k * sn, y - 1.5 * sn - k * c), (x + 1.5 * c + k * sn, y + 1.5 * sn - k * c)]
            if tipo == "petalos":
                pts = [pts[0], (x - 1.5 * c, y - 1.5 * sn), pts[3], (x + 1.9 * c, y + 1.9 * sn)]
            col = CONFETI[i % 5] if tipo == "confeti" else ((255, 196, 214), (250, 170, 196), (255, 224, 232))[i % 3]
            mancha(img, x, y, 2.4 * s, col, 225, lambda m, P: cv2.fillPoly(m, [np.int32([P(*p) for p in pts])], 255, cv2.LINE_AA, 4))
        else:  # polvo en la luz
            u = (r2 + t * 0.025 * (0.6 + r3)) % 1
            x, y = 1080 * r1 + 60 * math.sin(t * (0.2 + 0.2 * r3) + i), 1450 * (1 - u)
            punto((x - vx) * z, (y - vy) * z, (1.4 + 2.2 * r3) * z, (255, 236, 200), 150 * math.sin(math.pi * u) * (0.6 + 0.4 * math.sin(t + i)))


# ---------------------------------------------------------------- personaje
def actor(ctx, t):
    """pose del momento (la misma cuenta de comun.base) y dibujo en un lienzo chico; devuelve (tile, centro x, centro y)"""
    s = 560
    x = ctx.SPEC.get("pos_x", 250)
    facing = 1
    for tf, f in ctx.gira:
        if t >= tf:
            facing = f
    G = comun.GESTOS
    ps = G["saluda"]
    first = ctx.poses[0][0] if ctx.poses else 1e9
    if t < first - 0.2:
        ps = dict(ps, re=25 + 30 * math.sin(t * 14))
    for tp_, g in ctx.poses:
        if t > tp_ - 0.2:
            ps = blend(ps, G[g], ramp(t, tp_ - 0.2, 0.25))
            if g == "explica":
                ps = dict(ps, re=ps["re"] + 18 * math.sin(t * 6))
    holding, bob = None, 0
    for a, b, kind in ctx.toca:
        if a - 0.2 < t < b:
            k = ramp(t, a - 0.2, 0.3) * (1 - ramp(t, b - 0.3, 0.3))
            ps = blend(ps, G["carga"], k)
            ps = dict(ps, re=ps["re"] + 22 * math.sin(t * 16) * k)
            bob = -abs(math.sin((t - a) * 5)) * 12 * k
            if k > 0.5:
                holding = kind
    expr = "neutral"
    for a, b, e in ctx.caras:
        if a <= t < b:
            expr = e
    ps = dict(ps, head=ps["head"] + 4 * math.sin(t * 3))
    hip = comun.GROUND - 0.43 * s + bob
    esp = ctx.SPEC.get("espejo")
    xd = W - x if esp else x
    for ax, ar in ((360, 700), (900, 1300)):
        rx, ry, w, h = xd - ax, comun.GROUND + 45 - ar, ax * 2, ar
        capa = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
        personaje(Pen(capa, SS, ox=-rx, oy=-ry), "vos", xd, hip, s, ps, facing, ctx.mouth(t), blink_at(t, 3), expr, holding=holding, t=t)
        bb = capa.getbbox()
        if bb[0] > 0 and bb[1] > 0 and bb[2] < w * SS and bb[3] < h * SS:
            break
    if esp:
        capa = capa.transpose(Image.FLIP_LEFT_RIGHT)
        bb = (w * SS - bb[2], bb[1], w * SS - bb[0], bb[3])
        rx = W - rx - w
    pad = 24
    bb = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(w * SS, bb[2] + pad), min(h * SS, bb[3] + pad))
    return capa.crop(bb), rx + (bb[0] + bb[2]) / 2 / SS, ry + (bb[1] + bb[3]) / 2 / SS


# ---------------------------------------------------------------- cuadro completo
def cuadro(ctx, t, cam, kr=1.0):
    v = z, vx, vy = vista(ctx, cam)
    fs = ctx.fnp
    i = 0
    for n in range(len(fs)):
        if t >= fs[n][0] - 0.3:
            i = n
    img = encuadre(ctx, fs[i][1], t, v, fs[i][0])
    if i > 0:
        k = ramp(t, fs[i][0] - 0.3, 0.4)
        if k < 1:
            img = transicion(ctx, ctx.SPEC.get("transicion", "fundido"), encuadre(ctx, fs[i - 1][1], t, v, fs[i - 1][0]), img, k)
    fs3 = ctx.SPEC["fondos"]
    propio, comun_ = DE_ESCENA.get(fs3[i][1] if i < len(fs3) else fs3[0][1]), ctx.SPEC.get("ambiente")
    if propio == "hojas":
        propio, comun_ = None, "hojas"
    if comun_ and (not propio or comun_ == "notas"):
        ambiente(img, comun_, t, v)
    if propio:
        de_escena(img, propio, t, v)
    # sombra en el piso
    sx, sy = (ctx.SPEC.get("pos_x", 250) - 220 - vx) * z, (comun.GROUND - 100 - vy) * z
    x0, y0 = max(0, int(sx)), max(0, int(sy))
    w, h = min(W, int(sx + 440 * z)) - x0, min(H, int(sy + 200 * z)) - y0
    k = SS / z
    encima(img, cv2.warpAffine(ctx.sombra, np.float64([[k, 0, (x0 - sx) * k + k / 2 - 0.5], [0, k, (y0 - sy) * k + k / 2 - 0.5]]), (w, h),
                               flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP), x0, y0)
    tile, cx, cy = actor(ctx, t)
    pega(img, tile, (cx - vx) * z, (cy - vy) * z, z)
    if kr > 0:
        comun.draw_cards(ctx, t, (img, v, kr))
    # viñeta y grano
    ox, oy = int(t * 997) % 64, int(t * 613) % 64
    mas, men = ctx.grano
    img = cv2.multiply(img, ctx.vin, scale=1 / 255)
    img = cv2.subtract(cv2.add(img, mas[oy:oy + H, ox:ox + W]), men[oy:oy + H, ox:ox + W])
    return Image.fromarray(img)
