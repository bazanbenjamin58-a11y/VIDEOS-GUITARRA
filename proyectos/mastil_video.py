"""Formato "Tocalo en guitarra" (desde el #122): mástil en primer plano, sin personaje ni voz.

Cada nota se ilumina justo cuando suena, se anticipa la que viene, y abajo corre la tablatura.
Todo (guitarra dibujada y sonido) lo genera este archivo.
CANCION = dict(num, titulo, bajada, cierre, bpm, estilo="balada|pop|gospel|rock", compas=4, anacrusa=pulsos previos,
               notas="D3:1 G3:2 ...", acordes="SOL:7 DO:3 ..." (nota:pulsos), cuerpo=(r,g,b), luces=((r,g,b),(r,g,b)))
         o tipo="acordes", acordes="DO:4 SOL:4 ...", golpes=((0,"d"),(1,"d"),(1.5,"u"),...)  -> rasgueo por compás
Uso:  python3 proyectos/122/video.py [salida.mp4]     prueba: SOLO="0.5,3,8" python3 proyectos/122/video.py hoja.jpg
"""
import math, os, subprocess, sys, tempfile, wave
from functools import lru_cache
from multiprocessing import Pool
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import banda

W, H, FPS, SR = 1080, 1920, 30, 44100
FUENTE = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
COL = {6: (176, 124, 255), 5: (92, 146, 255), 4: (64, 214, 214), 3: (104, 222, 108), 2: (255, 184, 66), 1: (255, 98, 122)}
CREMA, ORO, NOCHE = (247, 236, 208), (255, 205, 92), (13, 13, 22)
# mundo: x=0 centro del mástil, y=0 cejuela; escala de 3400
L, X0, Y0, WW, WH = 3400, 900, 960, 1800, 5240
INICIO, COLA = 1.75, 2.7


def fy(f):
    return L * (1 - 2 ** (-f / 12))


def sx(s, y):
    return (3.5 - s) * (64 + 20 * max(0, y) / L)


def ny(f):
    return -46 if f == 0 else fy(f - 1) + (fy(f) - fy(f - 1)) * 0.56


def donde(nom):
    """nota ("F#3") -> cuerda y traste en primera posición"""
    m = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[nom[0]] + ("#" in nom) - ("b" in nom[1:]) + 12 * int(nom[-1]) + 12
    s = next(s for s in (1, 2, 3, 4, 5, 6) if m >= banda.AIRE[s])
    return s, m - banda.AIRE[s]


def suave(k):
    k = min(1, max(0, k))
    return k * k * (3 - 2 * k)


@lru_cache(None)
def letra(n):
    return ImageFont.truetype(FUENTE, n)


# ------------------------------------------------------------------ la guitarra
def curva(p, n=14):
    out = []
    for i in range(len(p)):
        a, b, c, d = (np.array(p[(i + k) % len(p)], float) for k in (-1, 0, 1, 2))
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return out


def madera(w, h, base, fuerza, semilla):
    r = np.random.default_rng(semilla)
    n = cv2.resize(r.normal(0, 1, (h // 90 + 2, w // 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    m = cv2.resize(r.normal(0, 1, (h // 14 + 2, w)).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)
    k = 1 + fuerza * (0.6 * n + 0.5 * m)
    return np.clip(np.array(base, np.float32) * k[..., None], 0, 255)


def guitarra(color=CREMA):
    """RGBA del mundo"""
    im = Image.new("RGBA", (WW, WH), (0, 0, 0, 0))
    P = lambda pts: [(x + X0, y + Y0) for x, y in pts]

    def pieza(pts, tex, luz=0.35, sombra=22):
        nonlocal im
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).polygon(P(pts), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(1.2))
        if sombra:
            s = Image.new("RGBA", im.size, (0, 0, 0, 0))
            s.putalpha(m.filter(ImageFilter.GaussianBlur(sombra)).point(lambda v: int(v * 0.6)))
            im = Image.alpha_composite(im, s)
        a = np.asarray(m, np.float32) / 255
        b = cv2.GaussianBlur(a, (0, 0), 16)
        borde = np.clip((a - b) * 2, 0, 1)
        gx = cv2.Sobel(b, cv2.CV_32F, 1, 0) + cv2.Sobel(b, cv2.CV_32F, 0, 1)
        rel = np.clip(gx * 14, -1, 1) * luz
        t = tex.astype(np.float32) * (1 - 0.35 * borde[..., None])
        t = np.where(rel[..., None] > 0, t + (255 - t) * rel[..., None], t * (1 + rel[..., None]))
        q = Image.fromarray(np.clip(t, 0, 255).astype(np.uint8)).convert("RGBA")
        q.putalpha(m)
        im = Image.alpha_composite(im, q)

    liso = lambda c: np.full((WH, WW, 3), c, np.float32)
    cuerpo = [(-235, 2360), (-300, 2170), (-430, 1950), (-530, 1930), (-575, 2070), (-545, 2350), (-485, 2600), (-480, 2760), (-570, 3010), (-650, 3350),
              (-610, 3750), (-390, 4060), (0, 4140), (390, 4060), (610, 3750), (650, 3350), (570, 3010), (480, 2780), (485, 2580), (545, 2380),
              (530, 2200), (440, 2170), (330, 2340), (235, 2430)]
    pieza(curva(cuerpo), liso(color), 0.5, 30)
    guarda = [(-300, 2430), (-400, 2250), (-455, 2300), (-420, 2620), (-395, 2800), (-420, 3060), (-300, 3230), (0, 3260), (250, 3290), (380, 3640),
              (480, 3780), (520, 3560), (450, 3080), (390, 2800), (410, 2540), (380, 2420), (250, 2450)]
    pieza(curva(guarda), liso((36, 34, 40)), 0.35, 8)
    for y, inc in ((2590, 0), (2830, 0), (3080, 26)):
        pieza(curva([(-215, y - 42 + inc), (215, y - 42 - inc), (240, y - inc), (215, y + 42 - inc), (-215, y + 42 + inc), (-240, y + inc)], 8), liso((240, 236, 226)), 0.4, 8)
    for x, y in ((365, 3330), (430, 3480), (475, 3640)):
        pieza([(x + 58 * math.cos(a), y + 58 * math.sin(a)) for a in np.linspace(0, 6.28, 40)], liso((244, 240, 230)), 0.5, 10)
    pieza([(-235, 3350), (235, 3350), (235, 3500), (-235, 3500)], liso((186, 188, 198)), 0.5, 10)
    pala = [(-200, 0), (-204, -70), (-255, -190), (-322, -330), (-330, -560), (-318, -760), (-225, -868), (-60, -890), (90, -840), (150, -700), (140, -480), (165, -250), (204, -70), (200, 0)]
    pieza(curva(pala, 10), madera(WW, WH, (226, 178, 112), 0.05, 3), 0.45, 26)
    fin = fy(22) + 40
    pieza([(-200, 0), (200, 0), (242, fin), (-242, fin)], madera(WW, WH, (104, 62, 40), 0.13, 5), 0.25, 26)
    d = ImageDraw.Draw(im)
    for f in range(1, 23):
        y, a = fy(f), 200 + 42 * fy(f) / fin
        d.line(P([(-a, y + 5), (a, y + 5)]), fill=(20, 12, 10, 170), width=8)
        d.line(P([(-a, y), (a, y)]), fill=(198, 198, 206, 255), width=9)
        d.line(P([(-a, y - 2), (a, y - 2)]), fill=(250, 250, 255, 255), width=3)
    for f in (3, 5, 7, 9, 12, 15, 17, 19, 21):
        y = (fy(f) + fy(f - 1)) / 2
        for x in ((-74, 74) if f == 12 else (0,)):
            r = 19 if f < 12 else 14
            d.ellipse((x - r + X0, y - r + Y0, x + r + X0, y + r + Y0), fill=(240, 232, 212, 255), outline=(190, 176, 150, 255), width=3)
    d.rounded_rectangle((X0 - 206, Y0 - 17, X0 + 206, Y0 + 9), 6, fill=(246, 240, 224, 255), outline=(170, 160, 140, 255), width=2)
    for s in range(1, 7):   # clavijas en línea, de la 6ª (cerca) a la 1ª (lejos)
        x, y = clavija(s)
        d.rounded_rectangle((X0 - 432, Y0 + y - 26, X0 - 350, Y0 + y + 26), 18, fill=(214, 216, 224, 255), outline=(130, 132, 142, 255), width=4)
        d.rectangle((X0 - 356, Y0 + y - 9, X0 - 300, Y0 + y + 9), fill=(180, 182, 192, 255))
        d.ellipse((X0 + x - 30, Y0 + y - 30, X0 + x + 30, Y0 + y + 30), fill=(206, 208, 216, 255), outline=(120, 122, 132, 255), width=4)
        d.ellipse((X0 + x - 13, Y0 + y - 13, X0 + x + 13, Y0 + y + 13), fill=(120, 122, 132, 255))
    return np.asarray(im).copy()


def clavija(s):
    k = 6 - s
    return -232 + k * 26, -230 - k * 112


def fondo(luces):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    im = np.zeros((H, W, 3), np.float32) + np.array(NOCHE, np.float32)
    for cx, cy, r, c, k in ((250, 500, 800, luces[0], 0.62), (900, 1350, 850, luces[1], 0.6), (560, 1750, 600, (150, 84, 40), 0.35)):
        im += (np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * (r * 0.5) ** 2))) * k)[..., None] * np.array(c, np.float32)
    im += np.random.default_rng(2).normal(0, 1.3, (H, W, 1))
    return np.clip(im, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ dibujitos en pantalla
def pega(img, sp, cx, cy, op=1.0):
    """pega un sprite RGBA (numpy) centrado"""
    h, w = sp.shape[:2]
    x, y = int(round(cx - w / 2)), int(round(cy - h / 2))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1 or op <= 0.01:
        return
    q = sp[y0 - y:y1 - y, x0 - x:x1 - x]
    a = q[..., 3:].astype(np.float32) / 255 * op
    z = img[y0:y1, x0:x1]
    z[:] = (z * (1 - a) + q[..., :3] * a).astype(np.uint8)


def brilla(img, cx, cy, r, c, k):
    r = int(r)
    x0, y0, x1, y1 = max(0, int(cx) - r), max(0, int(cy) - r), min(W, int(cx) + r), min(H, int(cy) + r)
    if x0 >= x1 or y0 >= y1 or k <= 0.01:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    g = np.clip(1 - np.hypot(xx - cx, yy - cy) / r, 0, 1) ** 2.2 * k
    z = img[y0:y1, x0:x1]
    z[:] = np.clip(z + g[..., None] * np.array(c, np.float32), 0, 255).astype(np.uint8)


@lru_cache(4000)
def texto(s, n, col, fondo=None, px=0, py=0, r=0, borde=None):
    f = letra(n)
    b = f.getbbox(s, stroke_width=0)
    w, h = b[2] - b[0] + 2 * px + 12, int(n * 1.0) + 2 * py + 12
    im = Image.new("RGBA", (w * 2, h * 2), col[:3] + (0,) if fondo is None else fondo[:3] + (0,))
    d = ImageDraw.Draw(im)
    if fondo:
        d.rounded_rectangle((8, 8, w * 2 - 9, h * 2 - 9), r * 2, fill=fondo, outline=borde, width=5 if borde else 0)
    d.text((w, h), s, font=letra(n * 2), fill=col, anchor="mm")
    return np.asarray(im.resize((w, h), Image.LANCZOS))


@lru_cache(4000)
def ficha(num, s, r, viva):
    c = COL[s]
    k = 4
    n = r * 2 + 16
    im = Image.new("RGBA", (n * k, n * k), c + (0,))
    d = ImageDraw.Draw(im)
    m, q = n * k / 2, r * k
    if viva:
        d.ellipse((m - q, m - q, m + q, m + q), fill=c + (255,), outline=(255, 255, 255, 255), width=5 * k)
    else:
        d.ellipse((m - q, m - q, m + q, m + q), fill=(18, 16, 24, 225), outline=c + (255,), width=5 * k)
    d.text((m, m), num, font=letra(int(r * 1.05 * k)), fill=(18, 14, 22, 255) if viva else c + (255,), anchor="mm")
    return np.asarray(im.resize((n, n), Image.LANCZOS))


def locutor(frase):
    """voz Charon enérgica (misma caché que los demás videos)"""
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ar, sys.argv = sys.argv, ["x", os.path.join(raiz, "proyectos", "121", "video.py"), "Charon"]
    sys.path.insert(0, os.path.join(raiz, "herramientas"))
    import gemini_voz as g
    sys.argv = ar
    os.makedirs(os.path.join(raiz, "trabajo", "estilos_2d"), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        d = np.fromfile(g.gemini_pcm(frase, "Charon", os.path.join(raiz, "trabajo", "estilos_2d")), "<i2") / 32768
    z = np.where(np.abs(d) > 0.01 * np.abs(d).max())[0]
    d = d[max(0, z[0] - 480):z[-1] + 2400]
    return np.interp(np.arange(int(len(d) * SR / 24000)) * 24000 / SR, np.arange(len(d)), d)


def con_voz(v, x):
    """la voz arriba y la música baja sola mientras habla"""
    if not v.voz:
        return x
    x, baja, voz = x.copy(), np.ones(len(x)), np.zeros(len(x))
    for d, t in zip(v.voz, (0.1, v.fin + 0.35)):
        a = int(t * SR)
        b = min(len(x), a + len(d))
        voz[a:b] += d[:b - a] / (np.percentile(np.abs(d), 99) + 1e-9) * 0.62
        baja[max(0, a - 4000):b + 6000] = 0.28
    baja = np.convolve(np.pad(baja, 4000, "edge"), np.ones(8001) / 8001, "valid")[:len(x)]
    x = x * baja[:, None] + voz[:, None]
    return np.tanh(x * 1.05) * 0.9


class Video:
    def __init__(self, c):
        self.c = c
        self.p = 60 / c["bpm"]
        pares = lambda x: [(a.replace("_", " "), float(b)) for a, b in (q.split(":") for q in x.split())]
        acs = pares(c["acordes"])
        self.total = sum(d for _, d in (pares(c["notas"]) if "notas" in c else acs))
        # el tempo respira apenas y afloja al final, como tocando de verdad
        balada = c.get("estilo", "balada") == "balada"
        bb = np.arange(0, self.total + 0.01, 0.05)
        k = 1 + (0.025 * np.sin(2 * np.pi * bb / (4 * c.get("compas", 4))) + 0.35 * np.clip((bb - self.total + 3) / 3, 0, 1) ** 2 if balada else 0 * bb)
        self.voz = [locutor(q) for q in c.get("voz", ())]      # (presentación, cierre)
        self.ini = max(INICIO, len(self.voz[0]) / SR + 0.45) if self.voz else INICIO
        self.cola = max(COLA, len(self.voz[1]) / SR + 1.3) if len(self.voz) > 1 else COLA
        tt = self.ini + self.p * np.concatenate([[0], np.cumsum(k[:-1] * 0.05)])
        self.T = lambda b: float(np.interp(b, bb, tt)) + max(0, b - self.total) * self.p
        self.B = lambda t: float(np.interp(t, tt, bb)) + min(0, t - self.ini) / self.p + max(0, t - tt[-1]) / self.p
        b, self.notas = 0, []
        for nom, d in pares(c.get("notas", "")):
            s, f = donde(nom)
            self.notas.append(dict(t=self.T(b), d=self.T(b + d) - self.T(b), s=s, f=f, e=f"DEDO {f}" if f else None, b=b))
            b += d
        self.fin = self.T(self.total)
        self.dur = self.fin + self.cola
        b, self.acs = 0, []
        for nom, d in acs:
            self.acs.append((b, nom))
            b += d
        self.golpes = []
        if c.get("tipo") == "acordes":
            q = 0
            while q < self.total - 0.01:
                self.golpes += [(q + o, d) for o, d in c["golpes"]]
                q += c.get("compas", 4)
        self.gtr, self.fon = guitarra(c.get('cuerpo', CREMA)), fondo(c.get('luces', ((86, 50, 130), (30, 84, 128))))
        self.gtr[..., :3][self.gtr[..., 3] == 0] = 0

    def camara(self, t):
        lejos = (0, 1640, 0.375, 960)               # x, y del mundo que va al centro, escala, y de pantalla
        fs = self.c.get("trastes", (0, 4))
        z = 1.33 if fs[0] == 0 else 1.7
        i = max([k for k, n in enumerate(self.notas) if n["t"] <= t + 0.25] or [0])
        if not self.notas:
            i = 0
        # la cámara sigue apenas a la nota
        def foco(k):
            if not self.notas:
                return 0, 0
            n = self.notas[min(k, len(self.notas) - 1)]
            return sx(n["s"], 200) * 0.16, (ny(n["f"]) - 300) * 0.10
        a, b = foco(max(0, i - 1)), foco(i)
        k = suave((t + 0.25 - self.notas[i]["t"]) / 0.6) if self.notas else 1
        cx, cy = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        medio = (fy(fs[0]) + fy(fs[1])) / 2 - 60
        cerca = (cx, medio + cy + 8 * math.sin(t * 0.8), z * (1 + 0.025 * math.sin(t * 0.5)), 885)
        k = suave((t - self.ini + 1.3) / 1.0) * (1 - suave((t - self.fin - 0.35) / 1.1))
        zz = math.exp(math.log(lejos[2]) + (math.log(cerca[2]) - math.log(lejos[2])) * k)
        q = (zz - lejos[2]) / (cerca[2] - lejos[2])
        giro = math.radians(1.1 * math.sin(t * 0.43) + 0.5 * math.sin(t * 0.91 + 1)) * k
        return [lejos[j] + (cerca[j] - lejos[j]) * (k if j == 3 else q ** 0.8) for j in (0, 1)] + [zz, lejos[3] + (cerca[3] - lejos[3]) * k, k, giro]

    def cuadro(self, t):
        cx, cy, z, py, k, g = self.camara(t)
        co, se = z * math.cos(g), z * math.sin(g)
        a = lambda x, y: (540 + (x - cx) * co - (y - cy) * se, py + (x - cx) * se + (y - cy) * co)
        img = self.fon.copy()
        for i in range(22):          # motas de luz
            u = (i * 0.377 + t * (0.02 + 0.02 * ((i * 0.739) % 1))) % 1
            brilla(img, W * ((i * 0.618) % 1) + 30 * math.sin(t * 0.7 + i), H * (1 - u), 9 + 16 * ((i * 0.29) % 1), (255, 214, 150), 0.6 * math.sin(math.pi * u))
        M = np.float32([[co, -se, 540 - (cx + X0) * co + (cy + Y0) * se], [se, co, py - (cx + X0) * se - (cy + Y0) * co]])
        if z < 0.8:
            chica = cv2.resize(self.gtr, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
            M2 = M.copy(); M2[:, :2] *= 2
            g = cv2.warpAffine(chica, M2, (W, H), flags=cv2.INTER_AREA)
        else:
            g = cv2.warpAffine(self.gtr, M, (W, H), flags=cv2.INTER_LINEAR)
        al = g[..., 3:].astype(np.float32) / 255
        img = (img * (1 - al) + g[..., :3] * al).astype(np.uint8)

        act = [n for n in self.notas if n["t"] <= t]
        bt = self.B(t)
        ras = [q for q in self.golpes if q[0] <= bt]
        ac = next((n for b, n in self.acs[::-1] if b <= bt + 0.02), self.acs[0][1])
        for s in range(6, 0, -1):    # cuerdas: vibran al sonar
            u = [n for n in act if n["s"] == s]
            if ras and self.forma(ac)[0][6 - s] is not None:
                u = [dict(t=self.T(ras[-1][0]) + (6 - s) * 0.012, f=self.forma(ac)[0][6 - s])]
                u = u if u[0]["t"] <= t else []
            amp = 7 * math.exp(-(t - u[-1]["t"]) * 2.6) if u else 0
            y0 = 0 if not u or u[-1]["f"] == 0 else fy(u[-1]["f"])
            ys = np.linspace(0, L, 90)
            f = np.where(ys > y0, np.sin(np.clip((ys - y0) / max(1, L - y0), 0, 1) * math.pi) ** 0.5, 0)
            xs = np.array([sx(s, y) for y in ys]) + amp * f * math.sin(t * 95)
            q = clavija(s)
            pts = np.array([a(*q)] + [a(x, y) for x, y in zip(xs, ys)] + [a(sx(s, L), L + 60)])
            pts = (pts * 16).astype(np.int32).reshape(-1, 1, 2)
            gr = (2.0 + (s - 1) * 0.75) * max(0.8, z)
            c = np.array(COL[s], float)
            viva = min(1, amp / 4)
            met = np.array((214, 210, 204), float)
            col = met + (c - met) * (0.35 + 0.65 * k)
            cv2.polylines(img, [pts + 48], False, (12, 8, 8), max(1, int(gr)), cv2.LINE_AA, 4)
            cv2.polylines(img, [pts], False, tuple(col + (255 - col) * 0.55 * viva), max(1, int(round(gr + viva * 2))), cv2.LINE_AA, 4)

        if k > 0.05:                 # números de traste
            for f in range(1, 16):
                x, y = a(-262, (fy(f) + fy(f - 1)) / 2)
                if 340 < y < 1330:
                    pega(img, texto(str(f), 40, (206, 200, 214, 255)), x, y, k * (1 if f in (3, 5, 7, 9, 12, 15) else 0.6))
        # notas: la que viene (con anillo que se cierra) y la que suena
        prox = [n for n in self.notas if n["t"] > t][:3]
        R = 50
        for j, n in reversed(list(enumerate(prox))):
            x, y = a(sx(n["s"], ny(n["f"])), ny(n["f"]))
            ap = suave((t - (n["t"] - 2.2)) / 0.4) * (1, 0.62, 0.4)[j] * k
            pega(img, ficha(str(n["f"]), n["s"], (42, 36, 32)[j], False), x, y, ap)
            if j == 0:
                q = (n["t"] - t) / 0.6
                if 0 < q < 1:
                    cv2.circle(img, (int(x * 16), int(y * 16)), int((R + 62 * q) * 16), COL[n["s"]], 5, cv2.LINE_AA, 4)
        if act:
            n = act[-1]
            e = t - n["t"]
            op = 1 - suave((e - n["d"] + 0.05) / 0.3) if n is not self.notas[-1] else 1 - suave((t - self.fin) / 0.5)
            x, y = a(sx(n["s"], ny(n["f"])), ny(n["f"]))
            if op > 0:
                brilla(img, x, y, 210, COL[n["s"]], (0.75 * math.exp(-e * 2.2) + 0.28) * op)
                if e < 0.45:
                    cv2.circle(img, (int(x * 16), int(y * 16)), int((R + 130 * e / 0.45) * 16), tuple(int(v) for v in COL[n["s"]]), max(1, int(7 * (1 - e / 0.45))), cv2.LINE_AA, 4)
                r = int(R * (1 + 0.28 * math.exp(-e * 14)))
                pega(img, ficha(str(n["f"]), n["s"], r, True), x, y, op)
                et = n["e"] or ("AL AIRE" if n["f"] == 0 else None)
                if et:
                    pega(img, texto(et, 30, (255, 255, 255, 255), (16, 14, 22, 235), 14, 9, 12), x, y + 84, op)
        if self.golpes and k > 0.3:
            self.acorde(img, t, bt, ac, a, k)
        self.carteles(img, t, k)
        return img

    def forma(self, nom):
        return banda.FORMAS[nom]

    def acorde(self, img, t, bt, ac, a, k):
        """dedos del acorde que suena y, tenue, el que viene"""
        i = max([q for q, (b, _) in enumerate(self.acs) if b <= bt + 0.02] or [0])
        sig = self.acs[i + 1] if i + 1 < len(self.acs) else None
        gol = next((self.T(b) for b, d in self.golpes[::-1] if b <= bt), -9)
        op = k * (1 - suave((t - self.fin) / 0.4))
        if sig and sig[0] - bt < 1.3 and sig[1] != ac:
            for q, (f, d) in enumerate(zip(*self.forma(sig[1]))):
                if f:
                    x, y = a(sx(6 - q, ny(f)), ny(f))
                    pega(img, ficha(str(d), 6 - q, 38, False), x, y, 0.75 * op * suave((1.3 - sig[0] + bt) / 0.4))
        ent = suave((t - self.T(self.acs[i][0]) + 0.05) / 0.12) if bt >= 0 else suave((t - self.ini + 0.55) / 0.4)
        for q, (f, d) in enumerate(zip(*self.forma(ac))):
            s = 6 - q
            x, y = a(sx(s, ny(f or 0)), ny(f or 0) + (0 if f else -8))
            if f:
                brilla(img, x, y, 170, COL[s], (0.55 * math.exp(-(t - gol) * 4) + 0.2) * op)
                pega(img, ficha(str(d), s, int(48 * (1 + 0.14 * math.exp(-(t - gol) * 12))), True), x, y, op * ent)
            else:
                pega(img, texto("O" if f == 0 else "X", 40, (COL[s] if f == 0 else (255, 90, 90)) + (255,), (16, 14, 22, 235), 6, 4, 14), x, y, op * ent)
        pega(img, texto(ac, 78 if len(ac) < 4 else 64, (24, 18, 26, 255), ORO + (255,), 22, 16, 22), 945, 640, op * ent)
        if sig:
            pega(img, texto("SIGUE " + sig[1], 30, (240, 236, 246, 255), (16, 14, 24, 235), 14, 10, 14), 945, 745, op)
        pega(img, texto("N° = DEDO", 26, (206, 200, 214, 255), (16, 14, 24, 215), 12, 9, 12), 945, 812, op)

    def carteles(self, img, t, k):
        c = self.c
        # degradé para leer arriba y abajo
        # tablatura que corre
        X, Y, DY, PB = 250, 1420, 34, 132
        op = suave((k - 0.6) / 0.4)
        if op > 0:
            y0, y1 = Y - 44, Y + 5 * DY + 40
            img[y0:y1] = (img[y0:y1] * (1 - 0.9 * op) + np.array((12, 11, 20)) * 0.9 * op).astype(np.uint8)
            base = img[y0 - 80:y1 + 4].copy()
            for s in range(1, 7) if self.notas else ():
                cv2.line(img, (0, Y + (s - 1) * DY), (W, Y + (s - 1) * DY), tuple(int(v * 0.62) for v in COL[s]), 3, cv2.LINE_AA)
            b = self.B(t)
            for (ta, nom) in self.acs:
                x = X + (ta - b) * PB
                if -80 < x < W + 80:
                    pega(img, texto(nom, 34 if self.notas else 44, ORO + (255,), (24, 20, 30, 240), 16, 8, 14), x, y0 - 34)
            for n in self.notas:
                x = X + (n["b"] - b) * PB
                if -40 < x < W + 40:
                    ya = n["t"] <= t < n["t"] + n["d"]
                    pega(img, ficha(str(n["f"]), n["s"], 25 if ya else 21, ya), x, Y + (n["s"] - 1) * DY, 1 if n["t"] + n["d"] > t else 0.4)
            for q, d in self.golpes:
                x = int(X + (q - b) * PB)
                if -40 < x < W + 40:
                    ya = q <= b < q + 0.4
                    col = ORO if ya else (150, 144, 164) if q > b else (74, 70, 84)
                    m, l, s = Y + 85, 74 if d == "d" else 54, 1 if d == "d" else -1
                    cv2.line(img, (x, m - l * s), (x, m + (l - 26) * s), col, 14 if d == "d" else 10, cv2.LINE_AA)
                    cv2.fillPoly(img, [np.array([(x - 26, m + (l - 34) * s), (x + 26, m + (l - 34) * s), (x, m + l * s)], np.int32)], col, cv2.LINE_AA)
            cv2.line(img, (X, y0 + 6), (X, y1 - 6), (255, 255, 255), 4, cv2.LINE_AA)
            if op < 1:
                z = img[y0 - 80:y1 + 4]
                z[:] = (base * (1 - op) + z * op).astype(np.uint8)
        # títulos: grandes al principio y al final, chicos mientras se toca
        g = max(1 - suave((t - self.ini + 0.6) / 0.35), suave((t - self.fin - 0.5) / 0.4))
        cierre = t > self.fin
        if g > 0:
            y = 300 - 30 * (1 - g)
            tit = c["titulo"]
            pega(img, texto(tit, min(104, int(1500 / len(tit))), (255, 255, 255, 255), (18, 14, 28, 235), 34, 20, 26, ORO + (255,)), 540, y, g)
            l = c["cierre"] if cierre else c["bajada"]
            pega(img, texto(l, min(56, int(1580 / len(l))), (24, 18, 26, 255), ORO + (255,), 30, 15, 22), 540, y + 128, g)
        if g < 1:
            pega(img, texto(c["titulo"] + "  ·  " + c["bajada"], min(46, int(1500 / len(c["titulo"] + c["bajada"]))), ORO + (255,), (16, 14, 24, 235), 24, 13, 20), 540, 262, 1 - g)
        pega(img, texto(f"TOCALO EN GUITARRA  #{c['num']}", 30, (24, 18, 26, 255), CREMA + (255,), 24, 11, 22), 540, 190)
        pega(img, texto("@mundoguitarrab", 28, (240, 236, 246, 255), (16, 14, 24, 225), 18, 9, 18), 540, Y + 5 * DY + 82, 0.9)


_V = None


def _cuadro(i):
    return cv2.cvtColor(_V.cuadro(i / FPS), cv2.COLOR_RGB2BGR).tobytes()


def hacer(c, salida):
    global _V
    cv2.setNumThreads(1)
    v = _V = Video(c)
    print(f"{v.dur:.1f} s, {len(v.notas)} notas")
    if os.environ.get("SOLO"):
        ts = [float(x) for x in os.environ["SOLO"].split(",")]
        ims = [Image.fromarray(v.cuadro(t)) for t in ts]
        e = 1 if len(ims) == 1 else 0.4
        o = Image.new("RGB", (int(W * e) * min(5, len(ims)), int(H * e) * ((len(ims) + 4) // 5)))
        for i, im in enumerate(ims):
            o.paste(im.resize((int(W * e), int(H * e)), Image.LANCZOS), (i % 5 * int(W * e), i // 5 * int(H * e)))
        return o.save(salida, quality=90)
    with tempfile.TemporaryDirectory() as tmp:
        wav = tmp + "/a.wav"
        with wave.open(wav, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((con_voz(v, banda.sonido(v)[0]) * 32767).astype("<i2").tobytes())
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                               "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-maxrate", "16M", "-bufsize", "32M",
                               "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", salida], stdin=subprocess.PIPE)
        with Pool(4) as p:
            for b in p.imap(_cuadro, range(int(v.dur * FPS)), chunksize=8):
                ff.stdin.write(b)
        ff.stdin.close()
        if ff.wait():
            sys.exit("ffmpeg falló")
    print("OK", salida)
