"""Fondos nuevos sin plataformas pagas: escenas dibujadas de cero y variantes de los fondos que ya hay.

Uso:  python3 herramientas/fondos_nuevos.py            (genera todos en fondos/)
      python3 herramientas/fondos_nuevos.py 51 53      (solo esos)
Salen como fondos/fondo_NN_nombre.jpg (1080x1920), así que se usan igual que los otros: fondos=[(None, 51), ...].
"""
import glob, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FON = REPO + "/fondos/"
W, H = 1080, 1920


# ---------- ayudas ----------
def grad(stops):
    ys = np.arange(H)
    a = np.zeros((H, W, 3), np.float32)
    for c in range(3):
        a[..., c] = np.interp(ys, [s[0] for s in stops], [s[1][c] for s in stops])[:, None]
    return Image.fromarray(a.astype(np.uint8))


def brillo(im, pts, blur, k=1.0):
    """Luz que suma: pts = [(x, y, radio, color)]."""
    capa = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(capa)
    for x, y, r, c in pts:
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    g = np.asarray(capa.filter(ImageFilter.GaussianBlur(blur))).astype(np.float32) * k
    return Image.fromarray(np.clip(np.asarray(im).astype(np.float32) + g, 0, 255).astype(np.uint8))


def rayos(im, origen, angulos, largo, ancho, color, blur, k):
    capa = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(capa)
    ox, oy = origen
    for a in angulos:
        r = math.radians(a)
        ex, ey = ox + largo * math.cos(r), oy + largo * math.sin(r)
        px, py = -math.sin(r) * ancho, math.cos(r) * ancho
        d.polygon([(ox, oy), (ex + px, ey + py), (ex - px, ey - py)], fill=color)
    g = np.asarray(capa.filter(ImageFilter.GaussianBlur(blur))).astype(np.float32) * k
    return Image.fromarray(np.clip(np.asarray(im).astype(np.float32) + g, 0, 255).astype(np.uint8))


def loma(d, base, amp, fr, fase, col, cresta=None):
    pts = [(x, base - amp * math.sin(x * fr + fase) - 0.4 * amp * math.sin(x * fr * 2.3 + fase * 2))
           for x in range(-20, W + 40, 20)]
    d.polygon([(-20, H)] + pts + [(W + 40, H)], fill=col)
    if cresta:
        d.line(pts, fill=cresta, width=5)


def estrellas(d, rnd, n, ymax):
    for _ in range(n):
        x, y = rnd.randint(0, W), rnd.randint(0, ymax)
        r = rnd.choice([1, 1, 1, 2, 2, 3])
        v = rnd.randint(150, 255)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(v, v, min(255, v + 20)))


def nieve(im, rnd, n, ymin=0):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    for _ in range(n):
        x, y = rnd.randint(0, W), rnd.randint(ymin, H)
        r = rnd.choice([2, 2, 3, 3, 4, 5, 6])
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, rnd.randint(140, 230)))
    im = im.convert("RGBA")
    im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(1.2)))
    return im.convert("RGB")


def vineta(im, k=0.5):
    a = np.asarray(im).astype(np.float32)
    y, x = np.mgrid[0:H, 0:W]
    dd = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 1.6)) ** 2)
    a = a * (1 - k * np.clip(dd - 0.55, 0, 1)[..., None])
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def palmera(d, x, y, s, col):
    tr = [(x + s * 1.2 * math.sin(t / 25), y - t * s / 2.2) for t in range(0, 40)]
    d.line(tr, fill=col, width=int(16 * s / 10))
    tx, ty = tr[-1]
    for ang in (200, 235, 270, 305, 340, 160):
        q = [(tx + k * s * 1.1 * math.cos(math.radians(ang)),
              ty + k * s * 1.1 * math.sin(math.radians(ang)) + 0.06 * k * k * s) for k in range(0, 12)]
        d.line(q, fill=col, width=int(9 * s / 10))


def fondo(n):
    return Image.open(glob.glob(FON + f"fondo_{n:02d}_*.jpg")[0]).convert("RGB")


def arr(im):
    return np.asarray(im).astype(np.float32) / 255


def img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


# ---------- escenas dibujadas de cero ----------
def belen():
    rnd = random.Random(51)
    im = grad([(0, (10, 14, 44)), (420, (28, 30, 84)), (840, (70, 52, 110)), (1250, (150, 90, 110))])
    d = ImageDraw.Draw(im)
    estrellas(d, rnd, 280, 1100)
    sx, sy = 770, 330
    im = brillo(im, [(sx, sy, 90, (255, 230, 160)), (sx, sy, 30, (255, 255, 230))], 40, 0.9)
    d = ImageDraw.Draw(im)
    for ang, lg, w in [(90, 420, 7), (270, 170, 7), (0, 190, 6), (180, 190, 6),
                       (45, 90, 4), (135, 90, 4), (225, 90, 4), (315, 90, 4)]:
        r = math.radians(ang)
        ex, ey = sx + lg * math.cos(r), sy + lg * math.sin(r)
        d.polygon([(sx - w * math.sin(r), sy + w * math.cos(r)), (ex, ey),
                   (sx + w * math.sin(r), sy - w * math.cos(r))], fill=(255, 248, 220))
    d.ellipse((sx - 16, sy - 16, sx + 16, sy + 16), fill=(255, 255, 240))
    loma(d, 1180, 60, 0.006, 0.5, (44, 36, 80))
    casas = [(70, 110, 90), (170, 90, 130), (250, 120, 80), (360, 80, 150),
             (430, 130, 100), (550, 100, 120), (640, 90, 85)]
    for i, (x, w, h) in enumerate(casas):
        y0 = 1185 - h
        d.rectangle((x, y0, x + w, 1420), fill=(58, 44, 82))
        if i in (1, 3):
            d.pieslice((x + w / 2 - 34, y0 - 34, x + w / 2 + 34, y0 + 34), 180, 360, fill=(58, 44, 82))
        for k in range(2):
            wx, wy = x + 18 + k * (w - 48), y0 + 25
            d.rectangle((wx, wy, wx + 14, wy + 20), fill=(255, 200, 90))
    im = brillo(im, [(x + w / 2, 1185 - h + 40, 40, (120, 80, 30)) for x, w, h in casas], 30, 0.8)
    d = ImageDraw.Draw(im)
    loma(d, 1290, 45, 0.005, 2.0, (36, 28, 60))
    palmera(d, 900, 1400, 16, (25, 20, 40))
    palmera(d, 1010, 1440, 12, (25, 20, 40))
    palmera(d, 70, 1420, 14, (25, 20, 40))
    loma(d, 1420, 30, 0.004, 4.0, (64, 44, 58))
    for y in range(1420, H):
        f = (y - 1420) / (H - 1420)
        d.line((0, y, W, y), fill=(int(96 - 40 * f), int(68 - 30 * f), int(70 - 30 * f)))
    return im.filter(ImageFilter.GaussianBlur(1.0))


def templo():
    im = grad([(0, (34, 22, 16)), (600, (84, 56, 34)), (1150, (128, 88, 50)), (1920, (60, 40, 24))])
    d = ImageDraw.Draw(im)
    vx = 540
    # puerta de luz al fondo
    d.rectangle((370, 500, 710, 1160), fill=(70, 46, 26))
    d.rectangle((410, 610, 670, 1160), fill=(255, 226, 150))
    d.pieslice((410, 480, 670, 740), 180, 360, fill=(255, 226, 150))
    # piso de piedra en perspectiva
    d.polygon([(0, 1160), (W, 1160), (W, H), (0, H)], fill=(150, 108, 64))
    for i in range(-14, 15):
        d.line((vx + i * 24, 1160, vx + i * 190, H), fill=(118, 84, 48), width=3)
    for k in range(1, 12):
        y = 1160 + (H - 1160) * (k / 11) ** 1.8
        d.line((0, y, W, y), fill=(118, 84, 48), width=3)
    im = rayos(im, (540, 760), [60, 75, 90, 105, 120], 1300, 70, (255, 210, 130), 40, 0.35)
    im = brillo(im, [(540, 860, 260, (255, 200, 110))], 120, 0.55)
    d = ImageDraw.Draw(im)
    # candelabro de siete brazos a contraluz
    cx, cy, oro = 540, 900, (96, 66, 26)
    d.rectangle((cx - 7, cy, cx + 7, 1150), fill=oro)
    d.polygon([(cx - 60, 1160), (cx + 60, 1160), (cx + 20, 1120), (cx - 20, 1120)], fill=oro)
    llamas = [(cx, cy - 12)]
    for k in (1, 2, 3):
        r = 38 * k
        d.arc((cx - r, cy - r, cx + r, cy + r), 0, 180, fill=oro, width=11)
        for s in (-1, 1):
            llamas.append((cx + s * r, cy - 12))
    for x, y in llamas:
        d.rectangle((x - 9, y + 4, x + 9, y + 14), fill=oro)
    im = brillo(im, [(x, y - 6, 14, (255, 160, 60)) for x, y in llamas], 8, 1.0)
    d = ImageDraw.Draw(im)
    for x, y in llamas:
        d.ellipse((x - 5, y - 14, x + 5, y + 2), fill=(255, 236, 160))
    # columnas: de atrás para adelante
    for off, top, base, w in [(215, 560, 1180, 44), (320, 460, 1250, 66), (445, 300, 1360, 96), (590, 60, 1560, 150)]:
        for side in (-1, 1):
            x = vx + side * off
            cap, pie = w * 0.38, w * 0.32
            d.rectangle((x - w / 2, top + cap, x + w / 2, base - pie), fill=(176, 132, 82))
            luz = (x - side * w / 2, top + cap, x - side * w / 6, base - pie)
            d.rectangle((min(luz[0], luz[2]), luz[1], max(luz[0], luz[2]), luz[3]), fill=(222, 180, 118))
            som = (x + side * w / 2, top + cap, x + side * w / 5, base - pie)
            d.rectangle((min(som[0], som[2]), som[1], max(som[0], som[2]), som[3]), fill=(120, 86, 50))
            d.rectangle((x - w * 0.72, top, x + w * 0.72, top + cap), fill=(196, 150, 94))
            d.rectangle((x - w * 0.7, base - pie, x + w * 0.7, base), fill=(160, 118, 72))
    # techo oscuro con vigas (deja leer la pregunta de arriba)
    d.rectangle((0, 0, W, 150), fill=(30, 20, 14))
    for y in (150, 230):
        d.rectangle((0, y, W, y + 26), fill=(52, 36, 22))
    return vineta(im.filter(ImageFilter.GaussianBlur(0.8)), 0.45)


def desierto():
    rnd = random.Random(53)
    im = grad([(0, (58, 40, 92)), (520, (190, 96, 98)), (950, (248, 166, 98)), (1120, (255, 212, 128))])
    sx, sy = 700, 1030
    im = brillo(im, [(sx, sy, 200, (255, 190, 110)), (sx, sy, 90, (255, 236, 190))], 70, 0.85)
    d = ImageDraw.Draw(im)
    d.ellipse((sx - 88, sy - 88, sx + 88, sy + 88), fill=(255, 238, 176))
    for k in range(6):  # pájaros
        bx, by, s = 300 + k * 70 + rnd.randint(-20, 20), 640 + rnd.randint(-80, 80), rnd.randint(10, 18)
        d.line([(bx - s, by - s * 0.5), (bx, by), (bx + s, by - s * 0.5)], fill=(70, 40, 60), width=4)
    loma(d, 1090, 38, 0.004, 1.0, (150, 82, 104))
    loma(d, 1160, 50, 0.003, 2.5, (200, 112, 84), (232, 150, 104))
    palmera(d, 900, 1240, 13, (70, 44, 50))
    palmera(d, 980, 1270, 10, (70, 44, 50))
    loma(d, 1270, 70, 0.0025, 0.3, (214, 130, 72), (246, 176, 110))
    loma(d, 1400, 60, 0.002, 4.0, (186, 104, 60), (230, 150, 92))
    for y in range(1430, H):
        f = (y - 1430) / (H - 1430)
        d.line((0, y, W, y), fill=(int(186 - 70 * f), int(104 - 45 * f), int(60 - 25 * f)))
    for k in range(9):  # ondas de arena
        y = 1480 + k * 48
        d.arc((-200 + (k % 3) * 120, y, 900 + (k % 3) * 120, y + 70), 200, 340, fill=(160, 88, 50), width=3)
    return vineta(im.filter(ImageFilter.GaussianBlur(0.8)), 0.4)


def calle_navidad():
    rnd = random.Random(54)
    im = grad([(0, (10, 16, 46)), (900, (36, 48, 100)), (1250, (64, 76, 128))])
    d = ImageDraw.Draw(im)
    estrellas(d, rnd, 90, 700)
    pal = [(150, 62, 56), (64, 96, 120), (176, 128, 70), (92, 70, 110), (140, 80, 60), (70, 110, 90)]
    luces, ventanas = [], []
    x = -30
    i = 0
    while x < W:
        w, h = rnd.randint(170, 230), rnd.randint(300, 430)
        y0 = 1260 - h
        d.rectangle((x, y0, x + w, 1260), fill=pal[i % len(pal)])
        techo = [(x - 18, y0), (x + w / 2, y0 - 130), (x + w + 18, y0)]
        d.polygon(techo, fill=(60, 40, 44))
        d.polygon([(x - 22, y0 + 4), (x + w / 2, y0 - 136), (x + w + 22, y0 + 4),
                   (x + w + 10, y0 + 16), (x + w / 2, y0 - 112), (x - 10, y0 + 16)], fill=(236, 242, 255))
        for fx in (x + 30, x + w - 80):
            for fy in (y0 + 40, y0 + 170):
                if fy + 80 < 1180:
                    d.rectangle((fx, fy, fx + 50, fy + 70), fill=(255, 206, 110))
                    d.line((fx + 25, fy, fx + 25, fy + 70), fill=(90, 60, 40), width=4)
                    d.line((fx, fy + 35, fx + 50, fy + 35), fill=(90, 60, 40), width=4)
                    ventanas.append((fx + 25, fy + 35))
        d.rectangle((x + w / 2 - 30, 1140, x + w / 2 + 30, 1260), fill=(70, 40, 30))
        for k in range(9):
            t = k / 8
            luces.append((x + t * w, y0 + 14 + 10 * math.sin(t * math.pi), [(255, 70, 70), (80, 230, 110), (255, 210, 70), (100, 160, 255)][k % 4]))
        x += w + rnd.randint(10, 30)
        i += 1
    im = brillo(im, [(vx, vy, 60, (110, 70, 20)) for vx, vy in ventanas], 40, 0.7)
    im = brillo(im, [(lx, ly, 18, c) for lx, ly, c in luces], 12, 0.9)
    d = ImageDraw.Draw(im)
    for lx, ly, c in luces:
        d.ellipse((lx - 6, ly - 6, lx + 6, ly + 6), fill=c)
    # suelo nevado
    d.polygon([(0, 1260), (W, 1260), (W, H), (0, H)], fill=(206, 220, 240))
    for y in range(1260, H, 2):
        f = (y - 1260) / (H - 1260)
        d.line((0, y, W, y), fill=(int(206 - 60 * f), int(220 - 56 * f), int(244 - 40 * f)))
    # faroles
    for fx in (120, 960):
        d.rectangle((fx - 8, 1000, fx + 8, 1330), fill=(30, 30, 40))
        d.rectangle((fx - 26, 960, fx + 26, 1010), fill=(40, 40, 52))
    im = brillo(im, [(120, 985, 70, (255, 200, 110)), (960, 985, 70, (255, 200, 110)),
                     (120, 1340, 110, (90, 70, 30)), (960, 1340, 110, (90, 70, 30))], 40, 0.9)
    d = ImageDraw.Draw(im)
    for fx in (120, 960):
        d.rectangle((fx - 18, 968, fx + 18, 1002), fill=(255, 226, 150))
    # arbolito en el centro
    ax = 540
    for k, (yb, ww) in enumerate([(1330, 210), (1210, 170), (1100, 130), (1000, 90)]):
        d.polygon([(ax - ww, yb), (ax + ww, yb), (ax, yb - 170)], fill=(30, 110, 62))
        d.polygon([(ax - ww + 30, yb - 8), (ax + ww - 30, yb - 8), (ax + ww - 50, yb - 22), (ax - ww + 50, yb - 22)], fill=(236, 242, 255))
    d.rectangle((ax - 22, 1330, ax + 22, 1380), fill=(90, 56, 30))
    bolas = [(ax + rnd.randint(-150, 150), rnd.randint(900, 1310)) for _ in range(40)]
    bolas = [(bx, by) for bx, by in bolas if abs(bx - ax) < (by - 830) * 0.42]
    for bx, by in bolas:
        d.ellipse((bx - 9, by - 9, bx + 9, by + 9), fill=rnd.choice([(230, 50, 50), (255, 210, 70), (90, 150, 255)]))
    im = brillo(im, [(ax, 830, 50, (255, 220, 120))], 25, 1.0)
    d = ImageDraw.Draw(im)
    d.regular_polygon((ax, 832, 26), 5, rotation=0, fill=(255, 226, 110))
    im = nieve(im, rnd, 320)
    return vineta(im.filter(ImageFilter.GaussianBlur(0.7)), 0.45)


# ---------- variantes de fondos que ya existen ----------
def navideno(n):
    def f():
        rnd = random.Random(n)
        a = arr(fondo(n)) * np.array([1.06, 1.0, 0.9])
        im = vineta(img(a), 0.5)
        pts = [(-20 + k * 52, 250 + 70 * math.sin(math.pi * (-20 + k * 52) / W) + 18 * math.sin(k * 1.7)) for k in range(23)]
        cols = [(255, 60, 60), (60, 220, 90), (255, 200, 60), (90, 150, 255)]
        im = brillo(im, [(x, y, 30, cols[k % 4]) for k, (x, y) in enumerate(pts)], 22, 0.55)
        im = brillo(im, [(rnd.randint(0, W), rnd.randint(300, 1500), rnd.randint(25, 70),
                          rnd.choice([(255, 180, 90), (255, 120, 80), (255, 230, 150)])) for _ in range(22)], 14, 0.22)
        d = ImageDraw.Draw(im)
        d.line(pts, fill=(30, 60, 30), width=5)
        for k, (x, y) in enumerate(pts):
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=cols[k % 4])
        return im
    return f


def de_noche(n):
    def f():
        a = arr(fondo(n))
        L = a.mean(2, keepdims=True)
        luz = np.clip((L - 0.86) / 0.1, 0, 1) ** 2
        a = a * np.array([0.25, 0.32, 0.6]) * (1 - luz) + a * np.array([1.1, 0.95, 0.7]) * luz
        return vineta(img(a), 0.6)
    return f


def dorado(n):
    def f():
        a = arr(fondo(n))
        L = (a @ np.array([0.3, 0.59, 0.11]))[..., None]
        sep = np.concatenate([L * 1.12 + 0.04, L * 0.92 + 0.02, L * 0.62], 2)
        a = 0.35 * a + 0.65 * sep + np.random.default_rng(n).normal(0, 0.018, (H, W, 1))
        return vineta(img(a), 0.55)
    return f


# ---------- escenarios de la tanda #110-#121 (58-71) ----------
def suelo(d, y0, c1, c2):
    for y in range(y0, H):
        f = (y - y0) / (H - y0)
        d.line((0, y, W, y), fill=tuple(int(a + (b - a) * f) for a, b in zip(c1, c2)))


def pino(d, x, y, s, col):
    d.rectangle((x - s * .05, y - s * .1, x + s * .05, y), fill=(40, 26, 24))
    for k in range(4):
        yb = y - s * (.08 + .2 * k)
        a = s * (.3 - .06 * k)
        d.polygon([(x - a, yb), (x + a, yb), (x, yb - s * .36)], fill=col)


def guirnalda(im, x0, y0, x1, y1, cae, n, col=(255, 190, 90)):
    pts = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n + cae * math.sin(math.pi * k / n)) for k in range(n + 1)]
    ImageDraw.Draw(im).line(pts, fill=(24, 20, 30), width=5)
    im = brillo(im, [(x, y + 14, 34, col) for x, y in pts], 22, .7)
    d = ImageDraw.Draw(im)
    for x, y in pts:
        d.ellipse((x - 11, y + 3, x + 11, y + 29), fill=(255, 240, 190))
    return im


def ampli(d, x, y, w, h, tela=(62, 56, 54), cuerpo=(28, 26, 30), oro=(196, 160, 90)):
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=cuerpo)
    d.rounded_rectangle((x + 12, y + 12, x + w - 12, y + h * .2), 6, fill=oro)
    for k in range(6):
        cx = x + w * (.15 + .14 * k)
        d.ellipse((cx - 11, y + h * .1 - 9, cx + 11, y + h * .1 + 13), fill=(30, 26, 26))
    d.rounded_rectangle((x + 14, y + h * .24, x + w - 14, y + h - 14), 8, fill=tela, outline=oro, width=4)
    for k in range(1, 26):
        xx = x + 14 + (w - 28) * k / 26
        d.line((xx, y + h * .24 + 5, xx, y + h - 19), fill=tuple(int(c * .86) for c in tela), width=2)


def terraza():
    rnd = random.Random(58)
    im = grad([(0, (18, 16, 58)), (600, (74, 44, 116)), (1000, (214, 104, 116)), (1200, (252, 170, 120))])
    d = ImageDraw.Draw(im)
    estrellas(d, rnd, 120, 520)
    for capa, col, luz in ((0, (92, 58, 118), .25), (1, (48, 34, 82), .45)):
        x = -20
        while x < W:
            w, h = rnd.randint(80, 160), rnd.randint(220, 520) - capa * 110
            d.rectangle((x, 1230 - h, x + w, 1300), fill=col)
            for wx in range(int(x) + 12, int(x + w) - 18, 28):
                for wy in range(1245 - h, 1220, 38):
                    if rnd.random() < luz:
                        d.rectangle((wx, wy, wx + 13, wy + 19), fill=(255, 206, 120))
            x += w + rnd.randint(0, 14)
    d.rectangle((0, 1130, W, 1152), fill=(36, 26, 44))
    for x in range(20, W, 62):
        d.rectangle((x, 1150, x + 10, 1300), fill=(36, 26, 44))
    suelo(d, 1290, (150, 92, 70), (70, 40, 46))
    for k in range(-12, 13):
        d.line((540 + k * 60, 1290, 540 + k * 190, H), fill=(96, 56, 50), width=4)
    for x, s in ((70, 1), (1000, -1)):
        d.polygon([(x - 62, 1230), (x + 62, 1230), (x + 44, 1370), (x - 44, 1370)], fill=(176, 84, 60))
        for a in range(-70, 71, 20):
            r = math.radians(a - 90)
            d.line((x, 1230, x + 175 * math.cos(r), 1230 + 175 * math.sin(r)), fill=(44, 110, 74), width=17)
    im = guirnalda(im, -20, 190, 560, 250, 120, 9)
    return vineta(guirnalda(im, 540, 250, 1100, 170, 130, 9), .35)


def fogon():
    rnd = random.Random(59)
    im = grad([(0, (8, 14, 44)), (700, (22, 48, 92)), (1200, (44, 86, 110))])
    d = ImageDraw.Draw(im)
    estrellas(d, rnd, 330, 1000)
    im = brillo(im, [(820, 330, 90, (170, 180, 200))], 60, .6)
    d = ImageDraw.Draw(im)
    d.ellipse((750, 260, 890, 400), fill=(244, 240, 214))
    d.ellipse((785, 300, 811, 326), fill=(222, 216, 190))
    d.ellipse((830, 345, 846, 361), fill=(222, 216, 190))
    loma(d, 1010, 90, .005, 1, (28, 58, 88))
    for k in range(17):
        pino(d, k * 68 - 10, 1210 + rnd.randint(-20, 20), rnd.randint(230, 340), (18, 52, 62))
    for x, s in ((30, 720), (160, 540), (930, 560), (1060, 760)):
        pino(d, x, 1330, s, (10, 34, 44))
    suelo(d, 1290, (62, 72, 52), (24, 26, 34))
    im = brillo(im, [(560, 1290, 330, (150, 74, 20))], 130, .8)
    d = ImageDraw.Draw(im)
    for a, b in ((450, 670), (670, 450)):
        d.line((a, 1330, b, 1290), fill=(86, 50, 34), width=30)
    for esc, c in ((1, (240, 92, 30)), (.7, (255, 160, 40)), (.4, (255, 236, 130))):
        d.polygon([(560 + x * esc, 1305 - y * esc) for x, y in ((-85, 0), (-70, 90), (-36, 60), (-20, 210), (22, 110), (50, 165), (66, 70), (85, 0))], fill=c)
    for k in range(9):
        x = 420 + k * 35
        d.ellipse((x - 24, 1318, x + 24, 1352), fill=(94, 96, 106))
    im = brillo(im, [(560 + rnd.randint(-150, 150), rnd.randint(780, 1180), 5, (255, 170, 60)) for _ in range(28)], 3, 1)
    return vineta(im, .4)


def playa():
    im = grad([(0, (42, 90, 170)), (450, (120, 130, 190)), (800, (255, 170, 130)), (1010, (255, 220, 150))])
    im = brillo(im, [(400, 900, 210, (255, 190, 110))], 80, .7)
    d = ImageDraw.Draw(im)
    d.ellipse((290, 790, 510, 1010), fill=(255, 240, 186))
    for x, y, s in ((760, 420, 1.2), (240, 560, .8), (900, 680, .7)):
        for dx, r in ((-90, 34), (-40, 54), (20, 62), (80, 40)):
            d.ellipse((x + (dx - r) * s, y - r * s, x + (dx + r) * s, y + r * .55 * s), fill=(255, 214, 200))
    for y in range(980, 1260):
        f = (y - 980) / 280
        d.line((0, y, W, y), fill=(int(70 - 34 * f), int(150 + 20 * f), int(180 + 6 * f)))
    for k in range(20):
        y = 990 + k * 13
        a = 100 + 30 * math.sin(k * 2.1)
        d.line((400 - a, y, 400 + a, y), fill=(255, 224, 160), width=5)
    suelo(d, 1250, (246, 212, 150), (176, 122, 84))
    d.line([(x, 1252 + 14 * math.sin(x / 70)) for x in range(-10, W + 20, 10)], fill=(255, 255, 250), width=16)
    for x, y, s in ((1000, 1390, 34), (905, 1350, 24)):
        palmera(d, x, y, s, (52, 58, 60))
    d.polygon([(70, 1290), (150, 1010), (205, 1290)], fill=(230, 80, 80))
    d.polygon([(120, 1290), (150, 1010), (160, 1290)], fill=(255, 240, 220))
    return vineta(im, .3)


def lago():
    im = grad([(0, (70, 130, 210)), (700, (170, 208, 236)), (1000, (255, 226, 200))])
    d = ImageDraw.Draw(im)
    for pts, c, nieve_c in (([(-60, 1050), (170, 560), (420, 1050)], (120, 134, 176), 1), ([(560, 1050), (880, 480), (1180, 1050)], (108, 122, 168), 1),
                            ([(180, 1050), (540, 640), (860, 1050)], (84, 100, 148), 1)):
        d.polygon(pts, fill=c)
        (a, b), (px, py), (e, f) = pts
        t = .3
        i, j = (px + (a - px) * t, py + (b - py) * t), (px + (e - px) * t, py + (f - py) * t)
        m = (px, py + (b - py) * .22)
        d.polygon([(px, py), i, ((i[0] + m[0]) / 2, i[1] + 34), m, ((j[0] + m[0]) / 2, j[1] + 30), j], fill=(250, 252, 255))
        d.polygon([(px, py + 10), (e, f), (px + (e - px) * .25, f)], fill=tuple(int(x * .86) for x in c))
    for y in range(1040, 1290):
        f = (y - 1040) / 250
        d.line((0, y, W, y), fill=(int(120 - 60 * f), int(176 - 40 * f), int(208 - 30 * f)))
    for k in range(15):
        x = (k * 283) % W
        d.line((x, 1070 + k * 14, x + 170, 1070 + k * 14), fill=(214, 234, 244), width=4)
    for k in range(9):
        pino(d, k * 40 - 10, 1070, 150 + (k * 37) % 60, (44, 96, 86))
        pino(d, 760 + k * 40, 1070, 150 + (k * 53) % 60, (44, 96, 86))
    pino(d, 1010, 1330, 620, (24, 74, 66))
    suelo(d, 1280, (120, 170, 90), (50, 90, 66))
    for k in range(60):
        x, y = (k * 197) % W, 1300 + (k * 71) % 160
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=((255, 220, 90), (255, 255, 255), (250, 130, 150))[k % 3])
    return vineta(im, .25)


def estudio():
    im = grad([(0, (26, 30, 52)), (1100, (52, 54, 86))])
    d = ImageDraw.Draw(im)
    for r in range(6):
        for c in range(7):
            x, y = c * 160 - 20, 120 + r * 160
            col = ((66, 58, 104), (44, 78, 108), (92, 56, 96))[(r + c) % 3]
            d.rectangle((x, y, x + 152, y + 152), fill=col)
            for k in range(4):
                d.polygon([(x + 6, y + 8 + k * 36), (x + 146, y + 8 + k * 36), (x + 146, y + 26 + k * 36)], fill=tuple(int(v * .78) for v in col))
    d.rounded_rectangle((250, 480, 830, 860), 16, fill=(18, 20, 32), outline=(130, 110, 90), width=14)
    d.rectangle((270, 500, 810, 840), fill=(62, 92, 118))
    d.line((540, 530, 540, 800), fill=(24, 24, 34), width=9)
    d.rounded_rectangle((512, 530, 568, 640), 27, fill=(196, 200, 210))
    d.rectangle((400, 260, 680, 350), fill=(120, 20, 26))
    im = brillo(im, [(540, 305, 110, (210, 40, 40))], 50, .8)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((420, 268, 660, 342), 14, fill=(255, 84, 74))
    for x in (90, 830):
        d.rounded_rectangle((x, 800, x + 160, 1060), 12, fill=(24, 24, 30))
        d.ellipse((x + 22, 920, x + 138, 1036), fill=(238, 206, 110))
        d.ellipse((x + 52, 950, x + 108, 1006), fill=(60, 54, 50))
        d.ellipse((x + 55, 826, x + 105, 876), fill=(150, 150, 160))
    d.polygon([(40, 1060), (1040, 1060), (1100, 1280), (-20, 1280)], fill=(70, 72, 88))
    for c in range(20):
        x = 90 + c * 47
        for r in range(2):
            d.ellipse((x - 9, 1080 + r * 28, x + 9, 1098 + r * 28), fill=((255, 180, 60), (90, 210, 240), (240, 90, 120))[(c + r) % 3])
        d.line((x, 1145, x, 1250), fill=(28, 28, 38), width=6)
        yy = 1160 + (c * 37) % 70
        d.rectangle((x - 12, yy, x + 12, yy + 20), fill=(226, 228, 236))
    d.rectangle((0, 1280, W, 1330), fill=(90, 56, 42))
    suelo(d, 1330, (112, 72, 58), (46, 30, 40))
    return vineta(im, .4)


def synthwave():
    rnd = random.Random(63)
    im = grad([(0, (16, 6, 50)), (600, (90, 16, 120)), (1000, (250, 70, 150)), (1100, (255, 150, 120))])
    d = ImageDraw.Draw(im)
    estrellas(d, rnd, 220, 650)
    im = brillo(im, [(540, 820, 330, (170, 40, 110))], 70, .6)
    d = ImageDraw.Draw(im)
    for y in range(520, 1110):
        r = math.sqrt(max(0, 300 ** 2 - (y - 820) ** 2))
        if y > 800 and (y - 800) % 46 < 6 + (y - 800) / 18:
            continue
        f = (y - 520) / 590
        d.line((540 - r, y, 540 + r, y), fill=(255, int(230 - 150 * f), int(90 + 80 * f)))
    for s in (-1, 1):
        pts = [(540 + s * x, y) for x, y in ((250, 1110), (320, 1010), (380, 1050), (450, 900), (520, 980), (620, 860), (620, 1110))]
        d.polygon(pts, fill=(40, 12, 80))
        d.line(pts[:-1], fill=(90, 230, 255), width=5)
    d.rectangle((0, 1105, W, H), fill=(24, 8, 60))
    capa = Image.new("RGB", (W, H))
    e = ImageDraw.Draw(capa)
    for k in range(-20, 21):
        e.line((540 + k * 45, 1105, 540 + k * 330, H), fill=(255, 60, 200), width=5)
    for k in range(14):
        y = 1105 + (H - 1105) * (k / 13) ** 2
        e.line((0, y, W, y), fill=(255, 60, 200), width=5)
    b = np.asarray(im).astype(np.float32) + np.asarray(capa).astype(np.float32) * .75 + np.asarray(capa.filter(ImageFilter.GaussianBlur(14))).astype(np.float32) * .8
    return vineta(Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)), .3)


def pared_amplis():
    im = grad([(0, (120, 44, 40)), (1300, (84, 30, 34))])
    d = ImageDraw.Draw(im)
    rnd = random.Random(64)
    for r in range(22):
        for c in range(-1, 9):
            x, y = c * 136 + (r % 2) * 68, r * 62
            v = rnd.randint(-12, 14)
            d.rounded_rectangle((x + 4, y + 4, x + 132, y + 58), 5, fill=(150 + v, 62 + v, 52 + v))
    for x, y, w, h, t in ((-30, 900, 340, 400, (92, 44, 48)), (330, 960, 340, 340, (54, 62, 78)), (690, 860, 420, 440, (110, 84, 52)),
                          (-20, 610, 300, 280, (54, 62, 78)), (740, 570, 330, 280, (92, 44, 48))):
        ampli(d, x, y, w, h, t)
    suelo(d, 1300, (74, 60, 70), (30, 24, 36))
    d.polygon([(140, 1360), (940, 1360), (1040, 1560), (40, 1560)], fill=(140, 40, 50))
    d.polygon([(180, 1380), (900, 1380), (980, 1540), (100, 1540)], outline=(236, 190, 110), width=8)
    im = rayos(im, (150, -40), [62, 78], 1500, 120, (255, 190, 120), 50, .3)
    im = rayos(im, (930, -40), [118, 102], 1500, 120, (255, 190, 120), 50, .3)
    return vineta(im, .45)


def dentro_guitarra():
    im = grad([(0, (120, 72, 40)), (900, (190, 124, 70)), (1920, (92, 54, 34))])
    d = ImageDraw.Draw(im)
    for k in range(60):
        y = k * 34
        d.line([(x, y + 9 * math.sin(x / 190 + k)) for x in range(0, W + 40, 40)], fill=(150, 94, 52), width=2)
    for a in (-2, -1, 0, 1, 2):
        d.line((540 + a * 90, 640, 540 + a * 280, 1300), fill=(224, 170, 108), width=34)
        d.line((556 + a * 90, 640, 556 + a * 280, 1300), fill=(126, 76, 44), width=8)
    im = brillo(im, [(540, 470, 290, (255, 220, 150))], 90, .6)
    d = ImageDraw.Draw(im)
    for r, c in ((262, (92, 50, 30)), (246, (232, 184, 112)), (226, (110, 60, 36)), (208, (255, 244, 208))):
        d.ellipse((540 - r, 470 - r, 540 + r, 470 + r), fill=c)
    for k in range(6):
        x = 415 + k * 50
        d.line((x, 262 + abs(k - 2.5) * 26, x, 678 - abs(k - 2.5) * 26), fill=(150, 110, 74), width=12 - k)
    im = rayos(im, (540, 520), [66, 80, 94, 108, 122], 1500, 90, (255, 214, 140), 44, .35)
    d = ImageDraw.Draw(im)
    for s in (-1, 1):
        x = 540 + s * 540
        d.polygon([(x, 0), (x - s * 110, 200), (x - s * 60, 760), (x - s * 150, 1290), (x, 1400)], fill=(98, 56, 34))
        for y in range(180, 1290, 64):
            d.rectangle((min(x, x - s * 66), y, max(x, x - s * 66), y + 40), fill=(136, 84, 50))
    suelo(d, 1300, (176, 112, 64), (80, 46, 32))
    for k in range(9):
        d.line((0, 1330 + k * 62, W, 1318 + k * 62), fill=(134, 82, 48), width=4)
    return vineta(im, .4)


def diapason():
    im = grad([(0, (20, 14, 50)), (900, (80, 30, 110)), (1100, (200, 80, 130))])
    im = rayos(im, (540, 1080), range(200, 341, 14), 1500, 60, (190, 110, 240), 26, .4)
    rnd = random.Random(66)
    d = ImageDraw.Draw(im)
    estrellas(d, rnd, 120, 900)
    hy, bw, tw = 1010, 900, 170
    q = lambda f: hy + (H - hy) * f
    an = lambda y: tw + (bw - tw) * (y - hy) / (H - hy)
    d.polygon([(540 - tw - 14, hy), (540 + tw + 14, hy), (540 + bw + 60, H), (540 - bw - 60, H)], fill=(222, 178, 120))
    d.polygon([(540 - tw, hy), (540 + tw, hy), (540 + bw, H), (540 - bw, H)], fill=(82, 46, 36))
    tr = [((k + 1) / 9) ** 1.7 for k in range(9)]
    for k, f in enumerate(tr):
        y = q(f)
        d.line((540 - an(y), y, 540 + an(y), y), fill=(226, 226, 236), width=int(5 + 13 * f))
        if k in (2, 4, 6):
            m = q((f + tr[k - 1]) / 2)
            r = 14 + 46 * f
            d.ellipse((540 - r * 1.5, m - r * .5, 540 + r * 1.5, m + r * .5), fill=(244, 240, 226))
    for k in range(6):
        u = (k - 2.5) / 3
        d.line((540 + u * tw, hy, 540 + u * bw, H), fill=(244, 220, 170), width=5 + (5 - k))
    d.polygon([(540 - 150, hy), (540 + 150, hy), (540 + 210, 720), (540 + 120, 560), (540 - 120, 560), (540 - 210, 720)], fill=(150, 86, 50), outline=(236, 180, 110), width=8)
    for s in (-1, 1):
        for k in range(3):
            y = 660 + k * 105
            d.rounded_rectangle((540 + s * 250 - 44, y - 26, 540 + s * 250 + 44, y + 26), 20, fill=(236, 224, 200))
            d.line((540 + s * 205, y, 540 + s * 120, y), fill=(210, 210, 220), width=12)
            d.ellipse((540 + s * 110 - 17, y - 17, 540 + s * 110 + 17, y + 17), fill=(222, 222, 232))
    return vineta(im, .3)


def plaza():
    im = grad([(0, (96, 178, 236)), (900, (196, 230, 244))])
    d = ImageDraw.Draw(im)
    for x, y, s in ((230, 330, 1.2), (820, 470, 1), (480, 640, .7)):
        for dx, r in ((-90, 40), (-35, 62), (30, 56), (85, 36)):
            d.ellipse((x + (dx - r) * s, y - r * s, x + (dx + r) * s, y + r * .7 * s), fill=(255, 255, 255))
    for k, (w, h) in enumerate(((150, 330), (190, 420), (130, 280), (210, 380), (160, 450), (180, 310), (150, 390))):
        x = k * 162 - 20
        d.rectangle((x, 1090 - h, x + w, 1100), fill=((236, 206, 180), (206, 216, 232), (244, 224, 190))[k % 3])
        for wy in range(1120 - h, 1040, 58):
            for wx in range(x + 18, x + w - 26, 42):
                d.rectangle((wx, wy, wx + 20, wy + 32), fill=(140, 176, 200))
    suelo(d, 1090, (124, 196, 96), (56, 130, 76))
    for x, y, r in ((110, 850, 190), (950, 800, 230), (640, 960, 100)):
        d.rectangle((x - r * .12, y, x + r * .12, 1100 + r * .7), fill=(122, 80, 54))
        for dx, dy, q in ((-.6, .2, .6), (.6, .2, .6), (0, -.4, .75), (0, .25, .7)):
            d.ellipse((x + (dx - q) * r, y + (dy - q) * r, x + (dx + q) * r, y + (dy + q) * r), fill=(56, 146, 84))
        for dx, dy, q in ((-.4, 0, .38), (.2, -.5, .42), (.5, .1, .3)):
            d.ellipse((x + (dx - q) * r, y + (dy - q) * r, x + (dx + q) * r, y + (dy + q) * r), fill=(94, 180, 100))
    d.polygon([(420, 1130), (640, 1130), (1050, H), (60, H)], fill=(236, 212, 168))
    for k in range(3):
        d.rounded_rectangle((640, 1140 + k * 34, 960, 1162 + k * 34), 8, fill=(170, 104, 62))
    for x in (670, 920):
        d.rectangle((x, 1130, x + 14, 1300), fill=(60, 60, 70))
    for k in range(50):
        x, y = (k * 211) % W, 1150 + (k * 67) % 300
        if not 60 < x < 1050 or y < 1130 or abs(x - 540) > 150 + (y - 1130) * .6:
            d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=((255, 90, 110), (255, 220, 80), (255, 255, 255))[k % 3])
    return vineta(im, .2)


def explosion():
    im = grad([(0, (250, 90, 80)), (H, (255, 150, 60))])
    d = ImageDraw.Draw(im)
    cx, cy = 540, 900
    for k in range(24):
        a, b = math.radians(k * 15), math.radians(k * 15 + 7.5)
        d.polygon([(cx, cy), (cx + 2000 * math.cos(a), cy + 2000 * math.sin(a)), (cx + 2000 * math.cos(b), cy + 2000 * math.sin(b))], fill=(255, 196, 70))
    for y in range(0, 1300, 44):
        for x in range(0, W + 44, 44):
            r = 15 * min(1, max(0, (math.hypot(x - cx, y - cy) - 420) / 620))
            if r > 1:
                xx = x + (y // 44 % 2) * 22
                d.ellipse((xx - r, y - r, xx + r, y + r), fill=(224, 58, 74))
    for x, y, s, c in ((130, 640, 60, (30, 30, 70)), (950, 700, 70, (30, 30, 70)), (900, 1130, 46, (255, 255, 255)), (170, 1080, 50, (255, 255, 255))):
        d.ellipse((x - s, y, x + s * .3, y + s), fill=c)
        d.rectangle((x + s * .12, y - s * 2, x + s * .3, y + s * .5), fill=c)
        d.polygon([(x + s * .12, y - s * 2), (x + s * 1.1, y - s * 1.3), (x + s * 1.1, y - s * .7), (x + s * .12, y - s * 1.35)], fill=c)
    d.ellipse((-260, 1290, W + 260, 2300), fill=(44, 40, 96))
    d.ellipse((-180, 1330, W + 180, 2300), fill=(60, 54, 126))
    return vineta(im, .2)


def pampa():
    rnd = random.Random(69)
    im = grad([(0, (60, 70, 140)), (500, (170, 110, 160)), (850, (255, 150, 100)), (1080, (255, 216, 130))])
    im = brillo(im, [(230, 1010, 150, (255, 210, 130))], 60, .8)
    d = ImageDraw.Draw(im)
    d.ellipse((130, 910, 330, 1110), fill=(255, 244, 196))
    for k in range(7):
        y = 420 + k * 70
        d.ellipse((rnd.randint(-200, 600), y, rnd.randint(700, 1300), y + 24), fill=(255, 170, 140))
    suelo(d, 1090, (196, 160, 70), (92, 74, 48))
    neg = (52, 36, 54)
    d.polygon([(780, 1130), (812, 620), (832, 620), (864, 1130)], outline=neg, width=9)
    for k in range(4):
        d.line((785 + k * 6, 1080 - k * 120, 859 - k * 6, 980 - k * 115), fill=neg, width=5)
    for k in range(14):
        a = math.radians(k * 360 / 14 + 6)
        b = math.radians(k * 360 / 14 + 22)
        d.polygon([(822 + 34 * math.cos(a), 600 + 34 * math.sin(a)), (822 + 128 * math.cos(a), 600 + 128 * math.sin(a)), (822 + 128 * math.cos(b), 600 + 128 * math.sin(b)), (822 + 34 * math.cos(b), 600 + 34 * math.sin(b))], fill=neg)
    d.polygon([(822, 594), (640, 570), (640, 640), (822, 606)], fill=neg)
    d.rectangle((455, 960, 485, 1120), fill=neg)
    for dx, dy, r in ((-90, -20, 80), (0, -70, 100), (90, -20, 86), (10, 0, 90)):
        d.ellipse((470 + dx - r, 930 + dy - r * .7, 470 + dx + r, 930 + dy + r * .7), fill=(62, 60, 60))
    for x in range(-20, W, 150):
        d.rectangle((x, 1150, x + 16, 1290), fill=neg)
    for y in (1175, 1215, 1255):
        d.line((0, y, W, y), fill=neg, width=4)
    for k in range(260):
        x, y = rnd.randint(0, W), rnd.randint(1290, 1480)
        d.line((x, y, x + rnd.randint(-9, 9), y - rnd.randint(18, 46)), fill=rnd.choice([(230, 190, 90), (150, 120, 58), (206, 164, 74)]), width=4)
    return vineta(im, .3)


def calle_colores():
    im = grad([(0, (90, 176, 232)), (700, (190, 226, 244))])
    d = ImageDraw.Draw(im)
    pal = [(232, 78, 70), (252, 196, 60), (46, 150, 196), (92, 178, 100), (240, 130, 60)]
    x = -40
    for k, w in enumerate((230, 260, 220, 250, 260)):
        c = pal[k]
        y0 = (470, 380, 520, 420, 490)[k]
        d.rectangle((x, y0, x + w, 1220), fill=c)
        for xx in range(x, x + w, 20):
            d.line((xx, y0, xx, 1220), fill=tuple(int(v * .9) for v in c), width=5)
        d.rectangle((x - 6, y0 - 26, x + w + 6, y0 + 14), fill=(250, 244, 230))
        v = pal[(k + 2) % 5]
        for wy in (y0 + 90, y0 + 330):
            d.rectangle((x + 66, wy, x + w - 66, wy + 150), fill=(56, 70, 96))
            d.rectangle((x + 30, wy - 6, x + 66, wy + 156), fill=v)
            d.rectangle((x + w - 66, wy - 6, x + w - 30, wy + 156), fill=v)
            d.rectangle((x + 24, wy + 156, x + w - 24, wy + 178), fill=(130, 80, 56))
            for q in range(6):
                xx = x + 40 + q * (w - 80) / 5
                d.ellipse((xx - 16, wy + 130, xx + 16, wy + 162), fill=((236, 60, 90), (70, 150, 80))[q % 2])
        d.rounded_rectangle((x + w / 2 - 44, 1010, x + w / 2 + 44, 1220), 8, fill=v, outline=(250, 244, 230), width=6)
        x += w
    d.rectangle((0, 1220, W, 1290), fill=(206, 196, 186))
    suelo(d, 1290, (150, 142, 146), (74, 70, 86))
    for r in range(10):
        y = 1290 + r * r * 7
        for c in range(-1, 14):
            xx = c * 90 + (r % 2) * 45
            d.arc((xx, y, xx + 90, y + 50 + r * 6), 180, 360, fill=(112, 106, 116), width=4)
    for (x0, y0, x1, y1, n) in ((-10, 330, 1090, 240, 14), (-10, 200, 1090, 330, 14)):
        pts = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n + 80 * math.sin(math.pi * k / n)) for k in range(n + 1)]
        d.line(pts, fill=(80, 70, 80), width=4)
        for k, (px, py) in enumerate(pts):
            d.polygon([(px - 24, py), (px + 24, py), (px, py + 52)], fill=pal[k % 5])
    return vineta(im, .25)


def aula():
    im = grad([(0, (244, 222, 176)), (1150, (232, 196, 140))])
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1010, W, 1230), fill=(176, 122, 80))
    for x in range(0, W, 90):
        d.line((x, 1010, x, 1230), fill=(146, 98, 62), width=5)
    d.rectangle((0, 1000, W, 1020), fill=(120, 78, 50))
    d.rectangle((110, 260, 970, 920), fill=(150, 98, 60))
    d.rectangle((138, 288, 942, 892), fill=(44, 92, 76))
    for b in (400, 700):
        for k in range(5):
            d.line((180, b + k * 26, 900, b + k * 26), fill=(196, 218, 206), width=4)
        for k in range(7):
            x, y = 260 + k * 94, b + ((k * 5 + b) % 8) * 13
            d.ellipse((x - 18, y - 13, x + 18, y + 13), fill=(240, 244, 236))
            d.line((x + 16, y, x + 16, y - 84), fill=(240, 244, 236), width=5)
    d.rectangle((180, 900, 900, 926), fill=(196, 140, 90))
    for x, c in ((40, (220, 70, 70)), (1040, (60, 130, 190))):
        d.rectangle((x - 60, 380, x + 40, 560), fill=c)
    for x, c in ((130, (196, 120, 60)), (950, (150, 70, 50))):
        d.ellipse((x - 82, 1130, x + 82, 1300), fill=c)
        d.ellipse((x - 60, 1010, x + 60, 1150), fill=c)
        d.ellipse((x - 26, 1110, x + 26, 1162), fill=(50, 30, 26))
        d.rectangle((x - 13, 760, x + 13, 1120), fill=(84, 52, 38))
        d.rounded_rectangle((x - 24, 700, x + 24, 780), 8, fill=(60, 38, 30))
    d.rectangle((0, 1230, W, 1262), fill=(130, 86, 56))
    suelo(d, 1262, (214, 160, 104), (120, 76, 56))
    for k in range(-10, 11):
        d.line((540 + k * 80, 1262, 540 + k * 210, H), fill=(176, 122, 78), width=4)
    im = rayos(im, (1150, 100), [118, 132, 146], 1700, 80, (255, 230, 160), 50, .22)
    return vineta(im, .25)


def chimenea():
    im = grad([(0, (120, 52, 48)), (1200, (86, 34, 38))])
    d = ImageDraw.Draw(im)
    for x in range(0, W, 90):
        d.rectangle((x, 0, x + 40, 1210), fill=(110, 46, 44))
    d.rectangle((0, 1180, W, 1290), fill=(64, 34, 28))
    d.rectangle((250, 640, 830, 1290), fill=(168, 150, 136))
    for f in range(9):
        for c in range(-1, 6):
            x = 250 + c * 116 + (f % 2) * 58
            if x + 40 > 830 or x + 80 < 250:
                continue
            d.rounded_rectangle((max(250, x + 4), 700 + f * 66, min(830, x + 112), 700 + f * 66 + 58), 8, fill=((150, 84, 64), (166, 98, 74), (138, 74, 58))[(f + c) % 3])
    d.rounded_rectangle((350, 900, 730, 1290), 60, fill=(26, 16, 18))
    d.rectangle((205, 620, 875, 690), fill=(96, 54, 34))
    d.rectangle((205, 620, 875, 636), fill=(130, 78, 48))
    im = brillo(im, [(540, 1200, 210, (200, 90, 24))], 90, .9)
    d = ImageDraw.Draw(im)
    for y in (1235, 1262):
        d.line((420, y, 660, y - 14), fill=(82, 48, 32), width=28)
    for esc, c in ((1, (240, 92, 30)), (.7, (255, 160, 40)), (.4, (255, 236, 130))):
        d.polygon([(540 + x * esc, 1240 - y * esc) for x, y in ((-120, 0), (-95, 110), (-50, 70), (-20, 250), (30, 130), (70, 190), (95, 80), (120, 0))], fill=c)
    d.rectangle((370, 270, 710, 560), fill=(188, 140, 70))
    d.rectangle((394, 294, 686, 536), fill=(120, 170, 190))
    d.polygon([(394, 536), (500, 380), (570, 470), (620, 410), (686, 536)], fill=(70, 110, 96))
    for x in (260, 800):
        d.rectangle((x - 9, 540, x + 9, 620), fill=(240, 232, 214))
        d.ellipse((x - 9, 506, x + 9, 544), fill=(255, 200, 80))
    im = brillo(im, [(260, 520, 40, (190, 120, 40)), (800, 520, 40, (190, 120, 40))], 40, .9)
    d = ImageDraw.Draw(im)
    suelo(d, 1290, (122, 74, 48), (56, 32, 30))
    d.ellipse((120, 1370, 960, 1640), fill=(150, 44, 50))
    d.ellipse((160, 1390, 920, 1620), outline=(236, 190, 110), width=10)
    return vineta(im, .4)


def salon_baile():
    im = grad([(0, (44, 26, 34)), (1250, (112, 62, 44))])
    d = ImageDraw.Draw(im)
    for x in range(0, W, 72):
        d.line((x, 0, x, 1250), fill=(66, 36, 34), width=5)
    for y in (170, 420):
        d.rectangle((0, y, W, y + 34), fill=(52, 28, 28))
    for x in (110, 970):
        d.rectangle((x - 100, 560, x + 100, 820), fill=(60, 34, 30))
        d.rectangle((x - 82, 578, x + 82, 802), fill=(26, 34, 74))
        d.line((x, 578, x, 802), fill=(60, 34, 30), width=10)
        d.line((x - 82, 690, x + 82, 690), fill=(60, 34, 30), width=10)
    d.rounded_rectangle((300, 520, 780, 690), 20, fill=(150, 40, 40), outline=(255, 214, 120), width=10)
    for k in range(13):
        d.ellipse((318 + k * 36, 500, 336 + k * 36, 518), fill=(255, 226, 140))
        d.ellipse((318 + k * 36, 696, 336 + k * 36, 714), fill=(255, 226, 140))
    for x, r in ((420, 46), (540, 46), (660, 46)):
        d.ellipse((x - 20, 610, x + 8, 634), fill=(255, 236, 190))
        d.line((x + 6, 622, x + 6, 556), fill=(255, 236, 190), width=7)
        d.line((x + 6, 556, x + 28, 574), fill=(255, 236, 190), width=7)
    d.rectangle((0, 1200, W, 1290), fill=(70, 38, 34))
    suelo(d, 1290, (164, 102, 62), (76, 42, 38))
    for k in range(-12, 13):
        d.line((540 + k * 70, 1290, 540 + k * 200, H), fill=(120, 70, 48), width=4)
    im = guirnalda(im, -20, 230, 560, 260, 110, 9)
    im = guirnalda(im, 540, 260, 1100, 220, 110, 9)
    return vineta(im, .45)


def galilea():
    rnd = random.Random(74)
    im = grad([(0, (54, 60, 130)), (420, (150, 96, 160)), (760, (250, 160, 120)), (930, (255, 220, 150))])
    im = brillo(im, [(700, 900, 130, (255, 210, 140))], 70, .8)
    d = ImageDraw.Draw(im)
    d.ellipse((610, 780, 790, 960), fill=(255, 246, 206))
    loma(d, 900, 70, .006, .6, (130, 88, 140))
    loma(d, 950, 40, .009, 2.4, (92, 66, 122))
    for y in range(970, H):
        f = (y - 970) / (H - 970)
        d.line((0, y, W, y), fill=(int(200 - 170 * f ** .5), int(140 - 80 * f ** .5), int(150 - 20 * f)))
    for _ in range(170):
        y = rnd.randint(985, H)
        a = 20 + (y - 970) * .14
        x = rnd.gauss(700, 90 + (y - 970) * .25)
        d.line((x - a, y, x + a, y), fill=rnd.choice([(255, 214, 150), (244, 172, 134), (130, 100, 170)]), width=3 + (y - 970) // 180)
    m = (62, 34, 40)
    d.polygon([(130, 1110), (520, 1110), (460, 1200), (190, 1200)], fill=(104, 58, 44))
    d.polygon([(130, 1110), (520, 1110), (512, 1130), (140, 1130)], fill=(150, 90, 58))
    d.rectangle((312, 720, 326, 1112), fill=m)
    d.polygon([(330, 740), (330, 1070), (530, 1070)], fill=(250, 232, 204))
    d.polygon([(306, 780), (306, 1070), (180, 1070)], fill=(232, 200, 176))
    # muelle
    for x in (90, 990):
        d.rectangle((x - 26, 1230, x + 26, 1400), fill=(84, 50, 44))
    suelo(d, 1330, (170, 108, 76), (96, 56, 56))
    for k in range(9):
        y = 1330 + k * k * 9
        d.line((0, y, W, y), fill=(92, 54, 48), width=5 + k)
    for x, y in ((210, 470), (290, 430), (850, 560)):
        d.arc((x - 40, y, x, y + 26), 180, 360, fill=m, width=6)
        d.arc((x, y, x + 40, y + 26), 180, 360, fill=m, width=6)
    return vineta(im, .3)


def fabrica():
    im = grad([(0, (50, 62, 74)), (1250, (96, 104, 106))])
    d = ImageDraw.Draw(im)
    for f in range(20):
        for c in range(-1, 10):
            x = c * 124 + (f % 2) * 62
            d.rectangle((x + 3, f * 62 + 3, x + 121, f * 62 + 59), fill=((84, 74, 74), (92, 80, 76), (76, 70, 74))[(f * 2 + c) % 3])
    for x in (60, 400, 740):
        d.rectangle((x, 270, x + 280, 640), fill=(40, 46, 54))
        for i in range(4):
            for j in range(4):
                d.rectangle((x + 12 + i * 66, 282 + j * 90, x + 66 + i * 66, 360 + j * 90), fill=((244, 206, 130), (226, 176, 106), (252, 226, 160))[(i + j + x) % 3])
    d.rectangle((0, 170, W, 206), fill=(188, 96, 44))
    d.rectangle((0, 206, W, 216), fill=(120, 60, 34))
    for x, r in ((150, 100), (930, 120), (800, 66)):
        for k in range(12):
            a = math.radians(k * 30)
            d.line((x, 930, x + (r + 22) * math.cos(a), 930 + (r + 22) * math.sin(a)), fill=(58, 64, 72), width=26)
        d.ellipse((x - r, 930 - r, x + r, 930 + r), fill=(58, 64, 72))
        d.ellipse((x - r * .55, 930 - r * .55, x + r * .55, 930 + r * .55), fill=(210, 140, 56))
        d.ellipse((x - 16, 914, x + 16, 946), fill=(40, 44, 52))
    d.rectangle((0, 1090, W, 1130), fill=(46, 50, 58))
    for x in range(0, W, 90):
        d.ellipse((x, 1120, x + 74, 1194), fill=(74, 80, 90))
        d.ellipse((x + 25, 1145, x + 49, 1169), fill=(40, 44, 52))
    d.rectangle((0, 1190, W, 1290), fill=(56, 58, 66))
    for x in range(-60, W, 80):
        d.polygon([(x, 1290), (x + 40, 1290), (x + 80, 1250), (x + 40, 1250)], fill=(244, 194, 50))
    suelo(d, 1290, (112, 108, 106), (52, 52, 60))
    im = rayos(im, (900, 200), [104, 116, 128], 1500, 90, (255, 214, 140), 50, .22)
    return vineta(im, .4)


def ciudad_amanecer():
    rnd = random.Random(76)
    im = grad([(0, (30, 130, 150)), (520, (120, 200, 180)), (900, (255, 214, 120)), (1120, (255, 160, 80))])
    im = brillo(im, [(540, 860, 170, (255, 230, 150))], 80, .7)
    d = ImageDraw.Draw(im)
    d.ellipse((400, 720, 680, 1000), fill=(255, 246, 200))
    for col, base, lo, hi in (((214, 130, 92), 1180, 160, 400), ((150, 76, 86), 1240, 90, 270)):
        x = -30
        while x < W:
            w, h = rnd.randint(70, 140), rnd.randint(lo, hi)
            d.rectangle((x, base - h, x + w, 1300), fill=col)
            for wx in range(int(x) + 14, int(x + w) - 16, 30):
                for wy in range(base - h + 18, base - 10, 40):
                    if rnd.random() < .5:
                        d.rectangle((wx, wy, wx + 14, wy + 20), fill=(255, 226, 150))
            x += w + rnd.randint(2, 20)
    palmera(d, 90, 1330, 24, (24, 92, 76))
    palmera(d, 985, 1330, 28, (20, 80, 70))
    suelo(d, 1290, (236, 150, 82), (150, 70, 62))
    pal = [(0, 135, 81), (255, 255, 255), (0, 135, 81), (252, 196, 60)]
    for k in range(-7, 8):
        x0, x1 = 540 + k * 90, 540 + (k + 1) * 90
        d.polygon([(x0, 1330), (x1, 1330), (540 + (k + 1) * 104, 1400), (540 + k * 104, 1400)], fill=pal[k % 4])
    for (x0, y0, x1, y1) in ((-10, 250, 1090, 200),):
        pts = [(x0 + (x1 - x0) * k / 16, y0 + (y1 - y0) * k / 16 + 70 * math.sin(math.pi * k / 16)) for k in range(17)]
        d.line(pts, fill=(60, 80, 80), width=4)
        for k, (px, py) in enumerate(pts):
            d.polygon([(px - 24, py), (px + 24, py), (px, py + 52)], fill=pal[k % 4])
    return vineta(im, .25)


def cochera():
    im = grad([(0, (206, 214, 214)), (1250, (168, 180, 184))])
    d = ImageDraw.Draw(im)
    for y in range(150, 1210, 190):
        for x in range(170, 910, 185):
            d.rounded_rectangle((x + 8, y + 8, x + 177, y + 178), 12, fill=(232, 236, 232), outline=(150, 162, 168), width=6)
    d.rectangle((0, 0, 160, 1250), fill=(120, 80, 60))
    d.rectangle((920, 0, W, 1250), fill=(120, 80, 60))
    for x in (40, 1000):
        for k, c in enumerate(((220, 50, 50), (50, 60, 70), (240, 190, 50), (50, 120, 190))):
            y = 330 + k * 170
            d.rectangle((x - 9, y, x + 9, y + 90), fill=(200, 204, 210))
            d.rounded_rectangle((x - 17, y + 70, x + 17, y + 140), 8, fill=c)
    d.rectangle((0, 1050, 330, 1080), fill=(92, 58, 40))
    for x, c in ((60, (210, 40, 44)), (130, (250, 250, 250)), (200, (30, 30, 36)), (270, (250, 200, 50))):
        d.rounded_rectangle((x - 24, 950, x + 24, 1050), 8, fill=c, outline=(90, 90, 96), width=4)
        d.rectangle((x - 10, 926, x + 10, 952), fill=(90, 90, 96))
    d.rectangle((20, 1080, 44, 1300), fill=(92, 58, 40))
    d.rectangle((290, 1080, 314, 1300), fill=(92, 58, 40))
    ampli(d, 770, 1040, 260, 250)
    suelo(d, 1290, (150, 148, 150), (92, 90, 100))
    d.ellipse((330, 1420, 640, 1490), fill=(112, 110, 118))
    im = rayos(im, (540, -60), [70, 90, 110], 1500, 130, (255, 240, 190), 60, .2)
    return vineta(im, .35)


def limpio(f):
    return lambda: f().filter(ImageFilter.GaussianBlur(0.8))


FONDOS = {
    51: ("belen", belen),
    52: ("templo", templo),
    53: ("desierto", desierto),
    54: ("calle_navidad", calle_navidad),
    55: ("living_navideno", navideno(14)),
    56: ("casa_musica_noche", de_noche(17)),
    57: ("teatro_dorado", dorado(26)),
    58: ("terraza", limpio(terraza)),
    59: ("fogon", limpio(fogon)),
    60: ("playa", limpio(playa)),
    61: ("lago", limpio(lago)),
    62: ("estudio", limpio(estudio)),
    63: ("synthwave", limpio(synthwave)),
    64: ("pared_amplis", limpio(pared_amplis)),
    65: ("dentro_guitarra", limpio(dentro_guitarra)),
    66: ("diapason", limpio(diapason)),
    67: ("plaza", limpio(plaza)),
    68: ("explosion", limpio(explosion)),
    69: ("pampa", limpio(pampa)),
    70: ("calle_colores", limpio(calle_colores)),
    71: ("aula", limpio(aula)),
    72: ("chimenea", limpio(chimenea)),
    73: ("salon_baile", limpio(salon_baile)),
    74: ("galilea", limpio(galilea)),
    75: ("fabrica", limpio(fabrica)),
    76: ("ciudad_amanecer", limpio(ciudad_amanecer)),
    77: ("cochera", limpio(cochera)),
}

if __name__ == "__main__":
    pedidos = [int(x) for x in sys.argv[1:]] or sorted(FONDOS)
    for n in pedidos:
        nombre, hacer = FONDOS[n]
        for viejo in glob.glob(FON + f"fondo_{n:02d}_*.jpg"):
            os.remove(viejo)
        hacer().save(FON + f"fondo_{n:02d}_{nombre}.jpg", quality=92)
        print(f"fondo_{n:02d}_{nombre}.jpg")
