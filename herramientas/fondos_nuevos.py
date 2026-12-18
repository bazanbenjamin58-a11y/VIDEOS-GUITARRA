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


FONDOS = {
    51: ("belen", belen),
    52: ("templo", templo),
    53: ("desierto", desierto),
    54: ("calle_navidad", calle_navidad),
    55: ("living_navideno", navideno(14)),
    56: ("casa_musica_noche", de_noche(17)),
    57: ("teatro_dorado", dorado(26)),
}

if __name__ == "__main__":
    pedidos = [int(x) for x in sys.argv[1:]] or sorted(FONDOS)
    for n in pedidos:
        nombre, hacer = FONDOS[n]
        for viejo in glob.glob(FON + f"fondo_{n:02d}_*.jpg"):
            os.remove(viejo)
        hacer().save(FON + f"fondo_{n:02d}_{nombre}.jpg", quality=92)
        print(f"fondo_{n:02d}_{nombre}.jpg")
