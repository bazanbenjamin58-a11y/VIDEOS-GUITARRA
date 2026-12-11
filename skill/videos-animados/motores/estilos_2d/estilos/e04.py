"""04 Palito cavernas: pintura rupestre en roca ocre, antorcha, cavernícola de palitos."""
import math, random
import numpy as np
from PIL import Image, ImageChops, ImageFilter
from palitos import *

CFG = dict(num=4, nombre="Palito cavernas", voz="es-MX-JorgeNeural", rate="+2%", pitch="-8Hz",
           texto="Hace miles de años, sin fósforos, ¿cómo guardaban el fuego? Llevaban brasas envueltas en "
                 "hongo yesquero o musgo seco, y lo cargaban de cueva en cueva.",
           sub=dict(font="herculanum", size=82, col=(245, 228, 196), hi=(255, 140, 30), stroke=7,
                    stroke_col=(45, 22, 8), y=1600, maxw=900, upper=True, pop=0.06, maxwords=4,
                    shadow=(20, 8, 2)))
WW = 1840  # ancho del mundo (paneo)
GROUND = 1360
RED = (150, 48, 22)
CHAR = (38, 26, 20)
fig = Figura(dict(col=255, w=0.05, head_fill=255, face=0, nomouth=True, hand=0.022))


def setup(ctx):
    import cv2
    n1 = noise2d(WW, H, 420, 1, 5)
    n2 = noise2d(WW, H, 60, 2, 3)
    base = np.array([205, 150, 92], np.float32)
    dark = np.array([128, 78, 44], np.float32)
    k = (n1 * 0.7 + n2 * 0.3)[..., None]
    rock = base * k + dark * (1 - k)
    # estratos
    yy = np.arange(H)[:, None, None]
    rock *= (0.94 + 0.06 * np.sin(yy / 37 + n1[..., None] * 8))
    img = Image.fromarray(rock.clip(0, 255).astype(np.uint8)).resize((WW * SS, H * SS), Image.BICUBIC)
    p = Pen(img)
    rnd = random.Random(4)
    for i in range(26):  # grietas
        x, y = rnd.uniform(0, WW), rnd.uniform(0, H)
        pts = [(x, y)]
        for j in range(rnd.randint(4, 9)):
            x += rnd.uniform(-40, 40)
            y += rnd.uniform(15, 60)
            pts.append((x, y))
        p.line(pts, rnd.uniform(2, 5), (90, 55, 30, 170))
        p.line([(a + 3, b + 2) for a, b in pts], 2, (235, 190, 140, 90))
    ctx.rock = img
    dry = noise2d(WW, H, 6, 7, 2)
    dry = np.clip((dry - 0.25) * 1.9, 0, 1) * 0.55 + 0.45
    ctx.dry = Image.fromarray((dry * 255).astype(np.uint8)).resize((WW * SS, H * SS), Image.BILINEAR)
    # pinturas estáticas (animales, manos) -> máscaras del mundo
    mr = Image.new("L", (WW * SS, H * SS), 0)
    mb = Image.new("L", (WW * SS, H * SS), 0)
    pr, pb = Pen(mr, wob=2.5, seed=1), Pen(mb, wob=2.5, seed=2)
    bison(pr, pb, 640, 650, 0.85)
    bison(pr, pb, 1560, 470, -0.8)
    deer(pb, 1150, 380, 0.9)
    for (hx, hy, a) in ((1700, 760, 15), (980, 820, 5)):
        hand(pr, hx, hy, a)
    # cuevas (arcos en carbón)
    for cx in (330, 1550):
        pts = [(cx + 230 * math.cos(math.radians(a)), GROUND - 330 * math.sin(math.radians(a))) for a in range(0, 181, 10)]
        pb.line(pts, 16, 255)
        pb.line([(x * 0.9 + cx * 0.1, y * 0.92 + GROUND * 0.08) for x, y in pts], 6, 255)
    pr.line([(x, GROUND + 6 * math.sin(x / 50)) for x in range(-20, WW + 20, 30)], 10, 255)
    ctx.mr0, ctx.mb0 = mr, mb
    # luz: ruido de parpadeo
    ctx.flick = np.random.default_rng(3).random(400)


def bison(pr, pb, x, y, s):
    d = 1 if s > 0 else -1
    s = abs(s)
    body = [(x - 160 * s * d, y + 20 * s), (x - 120 * s * d, y - 70 * s), (x + 10 * s * d, y - 110 * s), (x + 120 * s * d, y - 80 * s),
            (x + 170 * s * d, y - 20 * s), (x + 150 * s * d, y + 60 * s), (x - 140 * s * d, y + 70 * s)]
    pr.poly(body, fill=255)
    pb.line(body + [body[0]], 9, 255)
    for lx in (-110, -60, 80, 130):
        pb.line([(x + lx * s * d, y + 60 * s), (x + (lx + 8) * s * d, y + 150 * s)], 12, 255)
    pb.line([(x + 160 * s * d, y - 40 * s), (x + 200 * s * d, y - 80 * s)], 8, 255)


def deer(pb, x, y, s):
    pb.line([(x - 100 * s, y), (x + 80 * s, y - 10 * s)], 14, 255)
    pb.line([(x + 80 * s, y - 10 * s), (x + 120 * s, y - 60 * s)], 12, 255)
    for lx in (-90, -60, 50, 75):
        pb.line([(x + lx * s, y), (x + (lx - 10) * s, y + 110 * s)], 8, 255)
    for a in (-1, 1):
        pb.line([(x + 120 * s, y - 60 * s), (x + (120 + 30 * a) * s, y - 120 * s), (x + (120 + 55 * a) * s, y - 140 * s)], 6, 255)


def hand(p, x, y, a):
    for i, (dx, L) in enumerate(((-34, 60), (-12, 80), (10, 86), (32, 72), (52, 40))):
        ang = math.radians(a + (i - 2) * 9 + (25 if i == 4 else 0))
        bx, by = x + dx, y
        p.line([(bx, by), (bx + math.sin(ang) * L, by - math.cos(ang) * L - (0 if i < 4 else -20))], 20, 255)
    p.ellipse(x - 50, y - 20, x + 62, y + 70, fill=255)


def fire(p, x, y, t, s, glow_pen=None):
    for i in range(5):
        ph = t * 9 + i * 1.7
        h = (120 + 40 * math.sin(ph) + 20 * math.sin(ph * 2.3)) * s
        w = (40 - i * 4) * s
        ox = (i - 2) * 22 * s + 8 * math.sin(ph * 1.3) * s
        p.poly([(x + ox - w, y), (x + ox + 6 * math.sin(ph) * s, y - h), (x + ox + w, y)], fill=255)


def frame(ctx, t):
    T_llev, T_carg = ctx.wt("llevaban"), ctx.wt("cargaban")
    # posición del cavernícola en el mundo
    walk_t0 = ctx.wt("seco", end=True)
    if t < walk_t0:
        x = 640
    else:
        x = 640 + 860 * smooth(clamp((t - walk_t0) / (ctx.dur - 0.6 - walk_t0)))
    pan = clamp(x - 520, 0, WW - W)
    sx = int(pan * SS)
    img = ctx.rock.crop((sx, 0, sx + W * SS, H * SS))
    mr = ctx.mr0.crop((sx, 0, sx + W * SS, H * SS))
    mb = ctx.mb0.crop((sx, 0, sx + W * SS, H * SS))
    pr = Pen(mr, ox=-pan, wob=2.0, seed=int(t * 8))
    pb = Pen(mb, ox=-pan, wob=2.0, seed=int(t * 8) + 50)
    # fuego 1 (pigmento) y fuego 2 al llegar
    fire(pr, 330, GROUND - 10, t, 1.0)
    pb.line([(260, GROUND - 5), (400, GROUND - 25)], 14, 255)
    pb.line([(260, GROUND - 25), (400, GROUND - 5)], 14, 255)
    arrive = ctx.dur - 0.6
    k2 = ramp(t, arrive - 0.15, 0.35)
    if k2 > 0:
        fire(pr, 1550, GROUND - 10, t + 1, k2)
    # "?" pintado
    kq = pop(t, ctx.wt("cómo"), 0.3) * (1 - ramp(t, T_llev - 0.2, 0.2))
    if kq > 0:
        pb.text(820, 900, "?", "herculanum", 260 * kq, 255)
    # ingredientes (ícono pintado): brasa + hongo + musgo
    icons = [("brasas", 330), ("hongo", 600), ("musgo", 870)]
    merge = ramp(t, T_carg - 0.5, 0.45)
    hand_pos = None
    s = 520
    # monito
    ps = GESTOS["parado"]
    face = -1
    bob = 0
    if t < T_llev - 0.2:
        ps = pose(lean=10, la=50, le=-40, ra=60, re=-50, lt=-12, lk=-10, rt=18, rk=-20)  # se calienta las manos
        ps = dict(ps, re=ps["re"] + 6 * math.sin(t * 4))
    elif t < walk_t0:
        face = 1
        ps = blend(GESTOS["parado"], GESTOS["explica"], ramp(t, T_llev - 0.2, 0.3))
        ps = dict(ps, re=ps["re"] + 15 * math.sin(t * 5))
    else:
        face = 1
        ph = (t - walk_t0) * 1.9
        ps = walk(ph)
        ps = dict(ps, ra=75, re=-60)  # carga el atado
        bob = walk_bob(ph) * s
    hip = GROUND - 0.43 * s + bob
    J = fig.draw(pr, x, hip, s, ps, facing=face, blink=blink_at(t, 4))
    # pelo
    hx, hy = J["head"]
    for i in range(5):
        a = math.radians(-70 + i * 35)
        pr.line([(hx + math.cos(a) * 55, hy - 50), (hx + math.cos(a) * 75 + 10 * math.sin(t * 3 + i), hy - 95)], 12, 255)
    # garrote/lanza en mano izquierda
    lx, ly = J["lha"]
    pb.line([(lx - 20 * face, ly + 80), (lx + 15 * face, ly - 200)], 12, 255)
    hand_pos = J["rha"]
    out_icons = []
    for name, ix in icons:
        k = pop(t, ctx.wt(name) - 0.1, 0.35)
        if k <= 0 or merge >= 1:
            continue
        cx = lerp(ix, hand_pos[0] - pan if False else hand_pos[0], merge) if merge > 0 else ix
        cy = lerp(400, hand_pos[1], merge)
        sc = 1.5 * k * (1 - 0.7 * merge)
        out_icons.append((name, cx, cy, sc))
        if name == "hongo":
            pr.poly([(cx - 90 * sc, cy + 20 * sc), (cx, cy - 60 * sc), (cx + 90 * sc, cy + 20 * sc)], fill=255)
            for j in range(4):
                pb.arc(cx, cy + 20 * sc, (25 + j * 20) * sc, 200, 340, 5, 255)
        elif name == "musgo":
            for j in range(9):
                a = math.radians(200 + j * 18)
                pb.line([(cx, cy + 40 * sc), (cx + math.cos(a) * 85 * sc, cy + 40 * sc + math.sin(a) * 85 * sc)], 9, 255)
    for (ax, ay) in ((465, 410), (740, 410)):
        if merge < 0.2 and pop(t, ctx.wt("hongo" if ax < 500 else "musgo") - 0.1, 0.3) > 0:
            pb.text(ax, ay, "+", "arialblack", 120, 255)
    # compone pintura sobre la roca con textura seca
    dry = ctx.dry.crop((sx, 0, sx + W * SS, H * SS))
    img.paste(RED, (0, 0), ImageChops.multiply(mr, dry))
    img.paste(CHAR, (0, 0), ImageChops.multiply(mb, dry))
    # brasas reales (brillan): en ícono y en el atado
    p = Pen(img, ox=-pan)
    glow_pts = []
    for name, cx, cy, sc in out_icons:
        if name == "brasas":
            for j in range(7):
                a = j * 0.9
                r = (18 + 6 * math.sin(t * 10 + j)) * sc
                bx, by = cx + math.cos(a) * 40 * sc * (j % 3), cy + math.sin(a) * 30 * sc * (j % 3)
                p.circle(bx, by, r + 10 * sc, fill=(255, 120, 20, 90))
                p.circle(bx, by, r, fill=(255, 190, 60))
            glow_pts.append((cx - pan, cy, 0.5 * sc))
    if t > T_carg - 0.1:
        bx, by = hand_pos
        p.ellipse(bx - 34, by - 22, bx + 34, by + 26, fill=(110, 80, 40), outline=CHAR, w=5)
        p.circle(bx + 5, by - 4, 12 + 3 * math.sin(t * 14), fill=(255, 160, 40))
        for j in range(6):  # humo
            u = ((t * 0.9 + j / 6) % 1)
            p.circle(bx - 20 * face * u * 3 + 15 * math.sin(u * 9 + j), by - 30 - u * 260, 10 + u * 34, fill=(220, 210, 190, int(110 * (1 - u))))
        glow_pts.append((bx - pan, by, 0.45))
    ctx.glow = [(330 - pan, GROUND - 60, 1.0)] + ([(1550 - pan, GROUND - 60, k2)] if k2 > 0 else []) + glow_pts
    # antorcha en primer plano (espacio de pantalla)
    q = Pen(img)
    tx, ty = 95, 600
    q.line([(tx - 40, ty + 330), (tx, ty)], 26, (70, 42, 22))
    q.line([(tx - 40, ty + 330), (tx, ty)], 8, (110, 70, 40))
    q.ellipse(tx - 28, ty - 20, tx + 28, ty + 30, fill=(60, 40, 25))
    for i in range(7):
        ph = t * 11 + i * 2.1
        h = 120 + 45 * math.sin(ph) + 20 * math.sin(ph * 1.7)
        w = 34 - i * 3
        ox = 6 * math.sin(ph * 1.3 + i)
        col = [(255, 90, 10, 200), (255, 150, 30, 220), (255, 220, 120, 230)][i % 3]
        q.poly([(tx - w + ox, ty), (tx + ox + 10 * math.sin(ph), ty - h * (1 - i * 0.08)), (tx + w + ox, ty)], fill=col)
    for j in range(8):  # chispas
        u = ((t * 0.7 + j / 8) % 1)
        q.circle(tx + 30 * math.sin(j * 3 + u * 6), ty - 100 - u * 400, 5 * (1 - u), fill=(255, 200, 80))
    ctx.glow.append((tx, ty - 60, 1.3))
    z = 1.0 + 0.05 * math.sin(t * 0.5) + 0.04 * ramp(t, 0, 2.5)
    return img, (z, 540, 960)


def post(ctx, t, img):
    import cv2
    h, w = H // 4, W // 4
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    L = np.full((h, w), 0.42, np.float32)
    fl = ctx.flick
    for i, (gx, gy, a) in enumerate(ctx.glow):
        f = 0.85 + 0.15 * fl[(int(t * 20) + i * 37) % 400]
        r = 230 if i else 420
        r = 520 if gx < 150 else r
        d2 = ((xx - gx / 4) ** 2 + (yy - gy / 4) ** 2) / (r / 4) ** 2
        L += a * f * 0.75 * np.exp(-d2)
    L = cv2.resize(np.clip(L, 0, 1.25), (W, H), interpolation=cv2.INTER_LINEAR)
    arr = np.asarray(img).astype(np.float32)
    tint = np.array([1.08, 0.93, 0.78], np.float32)
    arr = arr * (L[..., None] * tint)
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


def audio(ctx):
    d = ctx.dur
    # tambores tribales + flauta grave
    out = np.zeros(int(d * SR), np.float32)
    beat = 0.55
    tt = 0.0
    i = 0
    while tt < d:
        x = tone(np.linspace(110, 55, int(0.35 * SR)), 0.35, "sine", decay=0.12) * (1.0 if i % 4 == 0 else 0.55)
        s = int(tt * SR)
        x = x[:len(out) - s]
        out[s:s + len(x)] += x
        tt += beat if i % 2 == 0 else beat * 0.5
        i += 1
    flute = pad([chord("D3", "A3"), chord("C3", "G3")], d, kind="sine", vol=0.05, cutoff=1200)
    mus = out / np.abs(out).max() * 0.16 + flute
    ev = [(0.0, sfx("fire", d), 0.22), (ctx.wt("cómo"), sfx("whoosh"), 0.2),
          (ctx.wt("brasas") - 0.1, sfx("pop"), 0.3), (ctx.wt("hongo") - 0.1, sfx("pop"), 0.3),
          (ctx.wt("musgo") - 0.1, sfx("pop"), 0.3), (ctx.wt("cargaban") - 0.4, sfx("whoosh", 0.6), 0.3),
          (ctx.dur - 0.75, sfx("whoosh", 0.5, 3), 0.3)]
    return mus, ev
