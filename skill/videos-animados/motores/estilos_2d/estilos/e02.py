"""02 Palito blanco y negro: tinta de alto contraste, noche, dramático."""
import math, random
import numpy as np
from PIL import Image, ImageOps
from palitos import *

CFG = dict(num=2, nombre="Palito blanco y negro", voz="es-MX-JorgeNeural", rate="-2%", pitch="-6Hz",
           texto="Error que cuesta caro: construir sin cerco. En el campo, primero va el cerco; "
                 "cuida materiales y herramientas, y marca tu terreno antes que nada.",
           sub=dict(font="arialblack", size=72, col=(255, 255, 255), hi=(0, 0, 0), hi_box=(255, 255, 255),
                    stroke=0, y=1590, maxw=900, upper=True, pop=0.0))
K = (8, 8, 8)
Wc = (245, 245, 240)
GROUND = 1330
fig = Figura(dict(col=Wc, w=0.036, head_fill=K, face=Wc, brows=True))


def brush(p, pts, w, col, seed=0):
    """trazo de pincel: varias pasadas con grosor variable"""
    rnd = random.Random(seed)
    for k in range(3):
        q = [(x + rnd.uniform(-2, 2), y + rnd.uniform(-w * 0.15, w * 0.15)) for x, y in pts]
        p.line(q, w * (1 - k * 0.25), col)


def setup(ctx):
    img = canvas(K)
    p = Pen(img)
    # luna con rayado
    p.circle(820, 330, 150, fill=Wc)
    for i in range(18):
        y = 220 + i * 14
        p.line([(700 + i * 3, y), (860 + i * 4, y + 30)], 3, K + (120,))
    p.circle(770, 300, 26, fill=(200, 200, 195))
    p.circle(860, 400, 18, fill=(200, 200, 195))
    # colinas lejanas en silueta con borde blanco
    pts = [(x, 1150 - 60 * math.sin(x / 170) - 30 * math.sin(x / 61 + 2)) for x in range(-20, 1101, 20)]
    p.poly(pts + [(1100, GROUND), (-20, GROUND)], fill=(22, 22, 22))
    p.line(pts, 4, (120, 120, 115))
    # suelo: pincelada blanca
    brush(p, [(x, GROUND + 4 * math.sin(x / 40)) for x in range(-30, 1111, 30)], 16, Wc, 3)
    rnd = random.Random(5)
    for i in range(60):
        x = rnd.uniform(0, 1080)
        y = rnd.uniform(GROUND + 30, GROUND + 160)
        p.line([(x, y), (x + rnd.uniform(20, 70), y)], 3, (90, 90, 88))
    ctx.bg = img
    # grano de película
    rng = np.random.default_rng(1)
    ctx.grain = [Image.fromarray((rng.normal(0, 14, (H // 2, W // 2))).clip(-40, 40).astype(np.int16).astype(np.uint8))
                 for _ in range(6)]
    ctx.vig = vignette()


def vignette():
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H * 0.45) / (H * 0.55)) ** 2)
    v = np.clip(1 - (d - 0.55) * 0.9, 0.25, 1)
    return Image.fromarray((v * 255).astype(np.uint8))


def materials(p, t, ctx, gone, back):
    """ladrillos, sacos, carretilla; gone[i] 0..1 = robado; back = reaparece"""
    items = [(600, "bricks"), (820, "sacks"), (1000, "wheel")]
    for i, (x, kind) in enumerate(items):
        g = gone[i]
        if g >= 1 and back <= 0:
            continue
        dx = 900 * g ** 2 if back <= 0 else 0
        sc = (1 if back <= 0 else back) * 1.55
        if g > 0 and g < 1 and back <= 0:
            for j in range(6):
                yy = GROUND - 20 - j * 34
                p.line([(x + dx - 420 + j * 25, yy), (x + dx - 80, yy)], 6 - j * 0.5, Wc + (170,))
        X = x + dx

        def S(px, py):
            return (X + (px - X) * sc, GROUND + (py - GROUND) * sc)
        if kind == "bricks":
            for r in range(4):
                for c in range(3 - (r % 2)):
                    bx = X - 70 + c * 50 + (r % 2) * 25
                    by = GROUND - 30 - r * 30
                    p.rect(*S(bx, by), *S(bx + 48, by + 28), fill=K, outline=Wc, w=4)
        elif kind == "sacks":
            for (ox, oy) in ((-50, 0), (40, 0), (-5, -70)):
                a, b = S(X + ox - 50, GROUND - 70 + oy), S(X + ox + 50, GROUND + oy)
                p.rect(*a, *b, fill=Wc, outline=Wc, w=4, r=18 * sc)
                p.line([S(X + ox - 30, GROUND - 40 + oy), S(X + ox + 30, GROUND - 40 + oy)], 4, K)
        else:
            p.poly([S(X - 70, GROUND - 90), S(X + 40, GROUND - 90), S(X + 20, GROUND - 40), S(X - 50, GROUND - 40)],
                   fill=K, outline=Wc, w=5)
            p.circle(*S(X + 30, GROUND - 25), 24 * sc, fill=K, outline=Wc, w=5)
            p.line([S(X - 70, GROUND - 90), S(X - 120, GROUND - 120)], 6, Wc)
            p.line([S(X - 50, GROUND - 40), S(X - 60, GROUND)], 5, Wc)


def fence(p, t, ctx):
    t0 = ctx.wt("primero") - 0.1
    t1 = ctx.wt("cerco", 1) + 0.25
    n = 9
    tops = []
    for i in range(n):
        ti = lerp(t0, t1, i / (n - 1))
        k = clamp((t - ti) / 0.14)
        if k <= 0:
            tops.append(None)
            continue
        x = 50 + i * 122
        y_top = lerp(-200, GROUND - 330, k * k)
        y_bot = y_top + 360
        if k >= 1:
            y_top, y_bot = GROUND - 330, GROUND + 30
            # polvo del golpe
            age = t - ti - 0.14
            if age < 0.5:
                for j in range(6):
                    a = math.pi * (j / 5)
                    r = 30 + age * 220
                    p.circle(x - math.cos(a) * r, GROUND + 10 - math.sin(a) * r * 0.4, 9 * (1 - age * 2), fill=Wc)
        p.poly([(x - 18, y_top + 16), (x, y_top), (x + 18, y_top + 16), (x + 18, y_bot), (x - 18, y_bot)], fill=K, outline=Wc, w=6)
        p.line([(x - 6, y_top + 40), (x - 6, y_bot - 30)], 3, (150, 150, 145))
        tops.append((x, y_top))
    # alambres
    for row in (0.22, 0.5, 0.78):
        segs = [tp for tp in tops if tp is not None and tp[1] >= GROUND - 331]
        for a, b in zip(segs, segs[1:]):
            if b[0] - a[0] < 130:
                ya = GROUND - 330 + 330 * row
                p.line([(a[0] + 18, ya), (b[0] - 18, ya + 4)], 4, Wc)
                for xx in range(int(a[0] + 40), int(b[0] - 20), 40):
                    p.line([(xx - 5, ya - 5), (xx + 5, ya + 7)], 3, Wc)


def frame(ctx, t):
    img = ctx.bg.copy()
    p = Pen(img)
    T_sin, T_campo, T_cuida, T_marca = ctx.wt("sin"), ctx.wt("campo"), ctx.wt("cuida"), ctx.wt("marca")
    gone = [clamp((t - (T_sin + i * 0.22)) / 0.35) for i in range(3)]
    back = pop(t, T_cuida - 0.05, 0.4)
    # foco de luz desde arriba
    lk = 0.5 + 0.5 * ramp(t, T_campo, 0.8)
    p.poly([(330, -50), (430, -50), (640, GROUND + 40), (60, GROUND + 40)], fill=Wc + (int(16 * lk),))
    fence(p, t, ctx)
    materials(p, t, ctx, gone, back)
    # monito
    s = 580
    x = 290
    ps = GESTOS["parado"]
    expr = "neutral"
    bob = 0
    if t < T_sin:
        ps = blend(ps, GESTOS["manos_cadera"], ramp(t, 0.1, 0.4))
    else:
        ps = GESTOS["susto"]
        expr = "susto"
        ps = dict(ps, head=ps["head"] + 6 * math.sin(t * 30) * (1 - ramp(t, T_sin + 0.2, 0.6)))
    if t > T_campo - 0.3:
        ps = blend(GESTOS["susto"], GESTOS["señala"], ramp(t, T_campo - 0.3, 0.3))
        expr = "enojo"
    if t > T_cuida - 0.2:
        ps = blend(ps, GESTOS["explica"], ramp(t, T_cuida - 0.2, 0.3))
        ps = dict(ps, re=ps["re"] + 18 * math.sin(t * 6))
        expr = "neutral"
    if t > T_marca - 0.2:
        ps = blend(ps, GESTOS["manos_cadera"], ramp(t, T_marca - 0.2, 0.3))
        expr = "feliz"
    hip = GROUND - 0.43 * s + bob
    kq = pop(t, T_sin + 0.1, 0.25) * (1 - ramp(t, T_campo - 0.2, 0.2))
    if kq > 0:
        p.text(x + 150, hip - 0.66 * s, "?!", "arialblack", 170 * kq, Wc)
    # sombra larga en tinta
    p.poly([(x - 30, GROUND + 6), (x + 30, GROUND + 6), (x + 260, GROUND + 60), (x + 150, GROUND + 70)], fill=(40, 40, 40))
    fig.draw(p, x, hip, s, ps, facing=1, mouth=ctx.mouth(t), blink=blink_at(t, 2), expr=expr)
    # líneas de velocidad / viento
    rnd = random.Random(int(t * 12))
    for i in range(5):
        y = rnd.uniform(500, 1250)
        xx = rnd.uniform(-200, 1000)
        p.line([(xx, y), (xx + rnd.uniform(80, 220), y)], 2, (110, 110, 105))
    # cámara
    z = lerp(1.32, 1.08, ramp(t, 0.0, ctx.wt("sin") + 0.3))
    cx, cy = lerp(340, 540, ramp(t, 0, T_sin + 0.4)), lerp(1020, 960, ramp(t, 0, T_sin + 0.4))
    if t > T_campo - 0.3:
        z = lerp(z, 1.0, ramp(t, T_campo - 0.3, 0.8))
    # temblor en cada poste
    t0, t1 = ctx.wt("primero") - 0.1, ctx.wt("cerco", 1) + 0.25
    for i in range(9):
        ti = lerp(t0, t1, i / 8) + 0.14
        if 0 <= t - ti < 0.15:
            cy += 10 * math.sin((t - ti) * 120)
    if T_marca < t:
        z = lerp(1.0, 1.08, ramp(t, T_marca, 1.6))
        cx, cy = lerp(540, 420, ramp(t, T_marca, 1.6)), lerp(960, 1000, ramp(t, T_marca, 1.6))
    return img, (max(1.0, z), cx, cy)


def post(ctx, t, img):
    img = Image.composite(img, Image.new("RGB", img.size, K), ctx.vig)
    g = ctx.grain[int(t * 24) % 6].resize(img.size)
    arr = np.asarray(img).astype(np.int16) + (np.asarray(g).astype(np.int8)[..., None]).astype(np.int16)
    img = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    # destello invertido en "caro"
    tc = ctx.wt("caro")
    if 0 <= t - tc < 0.1:
        img = ImageOps.invert(img)
    return img


def audio(ctx):
    d = ctx.dur
    drone = pad([chord("D2", "A2", "D3"), chord("A#1", "F2", "D3")], d, kind="saw", vol=0.12, cutoff=700)
    t = np.arange(len(drone)) / SR
    drone *= (0.7 + 0.3 * np.sin(2 * np.pi * 0.5 * t)).astype(np.float32)
    ev = [(0.0, sfx("wind", d), 0.18), (ctx.wt("caro"), sfx("boom"), 0.7)]
    for i in range(3):
        ev.append((ctx.wt("sin") + i * 0.22, sfx("whoosh", 0.35, seed=i), 0.35))
    t0, t1 = ctx.wt("primero") - 0.1, ctx.wt("cerco", 1) + 0.25
    for i in range(9):
        ev.append((lerp(t0, t1, i / 8) + 0.12, sfx("thud"), 0.55))
    ev.append((ctx.wt("cuida"), sfx("whoosh"), 0.25))
    ev.append((ctx.wt("marca"), sfx("boom", 1.5), 0.45))
    return drone, ev
