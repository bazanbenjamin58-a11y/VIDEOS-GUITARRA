"""15 Presentador de papel: recortes de papel en capas con sombras, presentador articulado con broches, animación a 12 cuadros/s."""
import math, random
import numpy as np
from PIL import Image
from palitos import *

CFG = dict(num=15, nombre="Presentador de papel", voz="es-MX-JorgeNeural", rate="+2%", pitch="+0Hz",
           texto="¿Mucho viento en tu terreno? Planta una hilera de árboles: frenan el viento hasta unas diez "
                 "veces su altura. Árboles de cinco metros protegen unos cincuenta.",
           sub=dict(font="chalkboard", index=2, size=70, col=(70, 46, 30), hi=(214, 72, 40), stroke=0,
                    y=1765, maxw=900, pop=0.08, maxwords=4, box=(252, 246, 232), box_pad=26, box_r=6))

HZ = 1100  # línea del suelo del diorama
SKIN = (238, 196, 156)
SHIRT = (232, 168, 56)
HAIR = (92, 58, 40)
TRUNK = (128, 84, 52)
TREE_C = [(64, 140, 78), (52, 120, 70), (78, 156, 86)]
TREES = [(245, 380), (330, 430), (415, 370)]  # x, altura
BRAD = (214, 180, 90)


def step(t):
    return math.floor(t * 12) / 12


def setup(ctx):
    T = {}
    for k, w in (("mucho", "mucho"), ("viento", "viento"), ("planta", "planta"), ("hilera", "hilera"), ("arboles", "árboles"),
                 ("frenan", "frenan"), ("diez", "diez"), ("altura", "altura"), ("cinco", "cinco"), ("protegen", "protegen"),
                 ("cincuenta", "cincuenta")):
        T[k] = ctx.wt(w, exact=True)
    T["cincuenta_end"] = ctx.wt("cincuenta", end=True, exact=True)
    ctx.T = T
    img = canvas((150, 200, 226))
    p = Pen(img, wob=1.2, seed=3)
    # sol de papel
    shadow(img, lambda q, c: q.circle(800, 430, 110, fill=c), dx=8, dy=10, blur=8, alpha=0.3)
    rays = []
    for i in range(16):
        a = 2 * math.pi * i / 16
        r = 150 if i % 2 == 0 else 125
        rays.append((800 + r * math.cos(a), 430 + r * math.sin(a)))
    sp = []
    for i in range(16):
        a0 = 2 * math.pi * i / 16
        a1 = 2 * math.pi * (i + 0.5) / 16
        sp += [(800 + 112 * math.cos(a0), 430 + 112 * math.sin(a0)), (800 + 160 * math.cos(a1), 430 + 160 * math.sin(a1))]
    p.poly(sp, fill=(250, 196, 70))
    p.circle(800, 430, 112, fill=(252, 220, 90))
    # colinas en capas
    layers = [((126, 176, 120), 760, 120, 0.006, 1), ((98, 160, 100), 880, 90, 0.009, 2), ((150, 196, 104), 1000, 60, 0.012, 3)]
    for col, base, amp, f, sd in layers:
        pts = [(x, base - amp * (0.5 + 0.5 * math.sin(x * f + sd))) for x in range(-20, 1101, 30)] + [(1100, H), (-20, H)]
        shadow(img, lambda q, c, pts=pts: q.poly(pts, fill=c), dx=0, dy=-10, blur=10, alpha=0.25)
        p.poly(pts, fill=col)
    # suelo del diorama
    gpts = [(-20, HZ)] + [(x, HZ + 6 * math.sin(x * 0.03)) for x in range(0, 1101, 40)] + [(1100, H), (-20, H)]
    shadow(img, lambda q, c: q.poly(gpts, fill=c), dx=0, dy=-12, blur=12, alpha=0.3)
    p.poly(gpts, fill=(176, 206, 112))
    # casita de papel
    shadow(img, lambda q, c: (q.rect(840, 930, 1010, HZ, fill=c), q.poly([(820, 940), (925, 850), (1030, 940)], fill=c)),
           dx=8, dy=8, blur=6, alpha=0.3)
    p.rect(840, 930, 1010, HZ, fill=(246, 236, 214))
    p.poly([(820, 940), (925, 850), (1030, 940)], fill=(196, 84, 64))
    p.rect(900, 1010, 950, HZ, fill=(120, 80, 56))
    p.rect(960, 960, 995, 995, fill=(140, 196, 226))
    # postes del tendedero
    for x in (600, 790):
        p.rect(x - 7, 930, x + 7, HZ + 4, fill=(120, 84, 56))
    # franja de primer plano
    fpts = [(-20, 1480)] + [(x, 1470 + 10 * math.sin(x * 0.02)) for x in range(0, 1101, 40)] + [(1100, H), (-20, H)]
    shadow(img, lambda q, c: q.poly(fpts, fill=c), dx=0, dy=-14, blur=14, alpha=0.35)
    p.poly(fpts, fill=(122, 170, 92))
    ctx.bg = img
    # textura de papel (1x)
    n1 = noise2d(W, H, 3, seed=7, octaves=2)
    n2 = noise2d(W, H, 60, seed=8, octaves=3)
    tex = 0.94 + 0.06 * n1 + 0.05 * (n2 - 0.5)
    rng = np.random.default_rng(9)
    fib = np.zeros((H, W), np.float32)
    for _ in range(900):  # fibras
        x, y = rng.integers(0, W), rng.integers(0, H)
        L = rng.integers(6, 22)
        a = rng.uniform(0, math.pi)
        for k in range(L):
            xx, yy = int(x + k * math.cos(a)), int(y + k * math.sin(a))
            if 0 <= xx < W and 0 <= yy < H:
                fib[yy, xx] = 0.05
    ctx.tex = (tex - fib).astype(np.float32)[..., None]


# ------------------------------------------------------------------ piezas
def wind_strength(ctx, ta):
    return 1.0 - 0.75 * ramp(ta, ctx.T["frenan"] - 0.2, 0.8)


def draw_trees(p, ctx, ta, m=None):
    k_all = ctx.T["planta"] - 0.1
    for i, (x, h) in enumerate(TREES):
        k = back(clamp((ta - (k_all + i * 0.18)) / 0.4))
        if k <= 0:
            continue
        hh = h * k
        sway = 4 * math.sin(ta * 3 + i) * wind_strength(ctx, ta)
        p.rect(x - 12, HZ - hh * 0.3, x + 12, HZ + 4, fill=m or TRUNK)
        cx = x + sway
        p.ellipse(cx - h * 0.22, HZ - hh, cx + h * 0.22, HZ - hh * 0.22, fill=m or TREE_C[i])
        if m is None:
            p.ellipse(cx - h * 0.12, HZ - hh * 0.9, cx + h * 0.02, HZ - hh * 0.45, fill=mix(TREE_C[i], (255, 255, 255), 0.18))


def draw_clothes(p, ctx, ta, m=None):
    ws = wind_strength(ctx, ta)
    p.line([(600, 940), (790, 940)], 3, m or (60, 50, 40))
    items = [(630, (226, 80, 70), "camisa"), (695, (90, 140, 210), "toalla"), (755, (250, 250, 240), "media")]
    for i, (x, col, kind) in enumerate(items):
        ang = math.radians((55 * ws + 12) + 18 * ws * math.sin(ta * 9 + i * 2) + 5 * math.sin(ta * 2 + i))
        # pieza rotada alrededor del tendedero
        if kind == "camisa":
            shape = [(-28, 0), (28, 0), (40, 18), (28, 26), (26, 80), (-26, 80), (-28, 26), (-40, 18)]
        elif kind == "toalla":
            shape = [(-22, 0), (22, 0), (22, 90), (-22, 90)]
        else:
            shape = [(-8, 0), (8, 0), (8, 46), (24, 56), (20, 66), (-8, 60)]
        # simplificado: cizalla horizontal según el viento
        pts = [(x + sx + sy * math.tan(ang) * 0.9, 940 + sy * math.cos(ang) ** 0.5) for sx, sy in shape]
        p.poly(pts, fill=m or col)
        if m is None:
            p.rect(x - 4, 934, x + 4, 948, fill=(200, 170, 120))


def draw_wind(p, ctx, ta, m=None):
    kt = ramp(ta, ctx.T["frenan"] - 0.2, 0.8)
    for i in range(8):
        u = (ta * 0.75 + i / 8) % 1
        y = 760 + (i * 47) % 300
        xr = -260 + u * 1500
        L = 200
        a = 1.0
        if xr > 420 and kt > 0:
            xr = 420 + (xr - 420) * lerp(1, 0.35, kt)
            L = lerp(200, 70, kt)
            a = lerp(1, 0.45, kt)
        if xr > 1100:
            continue
        col = m if m is not None else (255, 255, 255, int(235 * a))
        p.rect(xr - L, y - 9, xr, y + 9, fill=col, r=9)
        if m is None:
            p.arc(xr, y - 20, 20, -90, 90, 9, (255, 255, 255, int(235 * a)))


def draw_ruler(p, ctx, ta, m=None):
    T = ctx.T
    k = smooth(clamp((ta - T["diez"] + 0.2) / 0.6))
    if k <= 0:
        return
    x0, x1 = 440, 440 + 600 * k
    y = HZ + 40
    if m is None and ta > T["protegen"] - 0.2:
        kg = ramp(ta, T["protegen"] - 0.2, 0.4)
        p.rect(440, HZ - 200, 1040, HZ + 8, fill=(120, 220, 140, int(90 * kg)))
    p.rect(x0, y - 22, x1, y + 22, fill=m or (250, 222, 90))
    if m is None:
        for i in range(11):
            xx = x0 + 60 * i
            if xx <= x1:
                p.line([(xx, y - 22), (xx, y + (2 if i % 5 else 10))], 4, (90, 70, 30))
        if k > 0.95:
            lab = "50 m" if ta > T["cinco"] + 0.1 else "10 VECES SU ALTURA"
            p.text((x0 + x1) / 2 + 30, y + 2, lab, "chalkboard", 40, (90, 60, 20), index=2)


def draw_tag(p, x, y, txt, k, m=None, col=(252, 246, 232), size=44):
    if k <= 0:
        return
    w = p.textsize(txt, "chalkboard", size, 2)[0] / 2 + 24
    p.rect(x - w * k, y - 34 * k, x + w * k, y + 34 * k, fill=m or col)
    if m is None:
        p.text(x, y, txt, "chalkboard", size * k, (70, 46, 30), index=2)
        p.circle(x, y - 34 * k + 8, 7, fill=(214, 72, 40))


def presenter(p, ctx, ta, m=None):
    T = ctx.T
    rise = back(clamp(ta / 0.5))
    oy = (1 - rise) * 700
    cx, cy = 290, 1330 + oy
    tilt = 4 * math.sin(ta * 2.2)
    # brazos: ángulos (0 = abajo, + hacia la derecha de pantalla)
    if ta < T["planta"] - 0.2:
        ra1, ra2 = 150 + 12 * math.sin(ta * 12), 30  # saluda
    elif ta < T["frenan"] - 0.2:
        ra1, ra2 = 105, 10  # señala árboles
    elif ta < T["cinco"] - 0.2:
        u = clamp((ta - T["frenan"] + 0.2) / 1.2)
        ra1, ra2 = lerp(115, 70, u), lerp(20, -5, u)  # barre hacia la derecha
    else:
        ra1, ra2 = 130 + 6 * math.sin(ta * 6), 40
    la1, la2 = -25 - 6 * math.sin(ta * 3), -30
    shirt = m or SHIRT
    # torso
    p.poly([(cx - 150, cy + 150), (cx + 150, cy + 150), (cx + 190, H + 40), (cx - 190, H + 40)], fill=shirt)
    p.rect(cx - 30, cy + 70, cx + 30, cy + 160, fill=m or mix(SKIN, (0, 0, 0), 0.08))  # cuello
    if m is None:
        p.poly([(cx - 46, cy + 150), (cx, cy + 210), (cx - 70, cy + 196)], fill=(250, 250, 244))
        p.poly([(cx + 46, cy + 150), (cx, cy + 210), (cx + 70, cy + 196)], fill=(250, 250, 244))
        for j in range(3):
            p.circle(cx, cy + 250 + j * 70, 9, fill=(170, 110, 30))

    def limb(sx, sy, a1, a2, L1, L2, w):
        r1, r2 = math.radians(a1), math.radians(a1 + a2)
        ex, ey = sx + math.sin(r1) * L1, sy + math.cos(r1) * L1
        hx, hy = ex + math.sin(r2) * L2, ey + math.cos(r2) * L2

        def seg(ax, ay, bx, by, col):
            nx, ny = (by - ay), -(bx - ax)
            n = math.hypot(nx, ny) or 1
            nx, ny = nx / n * w / 2, ny / n * w / 2
            p.poly([(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], fill=col)
            p.circle(ax, ay, w / 2, fill=col)
            p.circle(bx, by, w / 2, fill=col)
        seg(sx, sy, ex, ey, m or SHIRT)
        seg(ex, ey, hx, hy, m or mix(SHIRT, (0, 0, 0), 0.1))
        p.circle(hx, hy, w * 0.62, fill=m or SKIN)
        if m is None:
            p.circle(sx, sy, 8, fill=BRAD)
            p.circle(ex, ey, 7, fill=BRAD)
        return hx, hy
    limb(cx - 130, cy + 175, la1, la2, 150, 140, 58)
    limb(cx + 130, cy + 175, ra1, ra2, 150, 140, 58)
    # cabeza (rotación leve alrededor del cuello)
    a = math.radians(tilt)

    def R(x, y):
        ox, oy_ = x - cx, y - (cy + 90)
        return (cx + ox * math.cos(a) - oy_ * math.sin(a), cy + 90 + ox * math.sin(a) + oy_ * math.cos(a))
    hx, hy = R(cx, cy)
    p.circle(*R(cx - 108, cy + 6), 24, fill=m or SKIN)
    p.circle(*R(cx + 108, cy + 6), 24, fill=m or SKIN)
    p.circle(hx, hy, 112, fill=m or SKIN)
    # pelo
    hp = []
    for i in range(13):
        ang = math.pi + math.pi * i / 12
        rr = 122 + (10 if i % 2 else 0)
        hp.append(R(cx + rr * math.cos(ang), cy - 8 + rr * 0.95 * math.sin(ang)))
    hp += [R(cx + 100, cy - 30), R(cx + 30, cy - 62), R(cx - 60, cy - 40), R(cx - 104, cy - 20)]
    p.poly(hp, fill=m or HAIR)
    if m is not None:
        return
    # cara
    bl = blink_at(ta, 15) > 0.5
    for dx in (-40, 40):
        ex, ey = R(cx + dx, cy + 5)
        if bl:
            p.line([(ex - 14, ey), (ex + 14, ey)], 6, (50, 34, 26))
        else:
            p.circle(ex, ey, 17, fill=(255, 255, 255))
            p.circle(ex + 4, ey + 2, 9, fill=(50, 34, 26))
    for dx in (-40, 40):
        p.circle(*R(cx + dx * 1.45, cy + 45), 15, fill=(240, 150, 130))
    nx_, ny_ = R(cx + 4, cy + 30)
    p.ellipse(nx_ - 10, ny_ - 8, nx_ + 14, ny_ + 12, fill=mix(SKIN, (160, 80, 50), 0.3))
    mo = ctx.mouth(ta)
    mx, my = R(cx, cy + 66)
    if mo < 0.15:
        p.arc(mx, my - 18, 30, 30, 150, 7, (120, 40, 40))
    elif mo < 0.55:
        p.ellipse(mx - 26, my - 10, mx + 26, my + 14, fill=(120, 40, 40))
    else:
        p.ellipse(mx - 30, my - 16, mx + 30, my + 26, fill=(120, 40, 40))
        p.ellipse(mx - 16, my + 6, mx + 16, my + 22, fill=(230, 110, 110))


def frame(ctx, t):
    T = ctx.T
    ta = step(t)
    img = ctx.bg.copy()
    p = Pen(img, wob=1.0, seed=int(ta * 12) % 3)
    # nubes que derivan
    for i, (x0, y0, s) in enumerate(((150, 400, 1.0), (560, 560, 0.75))):
        x = (x0 + ta * 30 * (1 + i)) % 1300 - 150

        def cl(q, c, x=x, y0=y0, s=s):
            for dx, dy, r in ((-70, 10, 50), (0, -10, 70), (70, 10, 52), (0, 25, 50)):
                q.circle(x + dx * s, y0 + dy * s, r * s, fill=c)
        shadow(img, cl, dx=10, dy=12, blur=6, alpha=0.22)
        cl(p, (252, 250, 244))
    shadow(img, lambda q, c: (draw_clothes(q, ctx, ta, c), draw_trees(q, ctx, ta, c), draw_ruler(q, ctx, ta, c)),
           dx=7, dy=9, blur=5, alpha=0.3)
    draw_clothes(p, ctx, ta)
    draw_ruler(p, ctx, ta)
    draw_trees(p, ctx, ta)
    draw_wind(p, ctx, ta)
    # etiquetas
    kt = pop(ta, T["cinco"] - 0.1, 0.3)
    shadow(img, lambda q, c: draw_tag(q, 330, HZ - 480, "5 m", kt, c), dx=6, dy=8, blur=5, alpha=0.3)
    draw_tag(p, 330, HZ - 480, "5 m", kt)
    kv = pop(ta, 0.1, 0.3) * (1 - ramp(ta, T["planta"] - 0.1, 0.3))
    shadow(img, lambda q, c: draw_tag(q, 640, 690, "¡VIENTO!", kv, c, size=60), dx=6, dy=8, blur=5, alpha=0.3)
    draw_tag(p, 640, 690, "¡VIENTO!", kv, size=60)
    kp = pop(ta, T["protegen"] - 0.1, 0.3)
    shadow(img, lambda q, c: draw_tag(q, 720, 700, "ZONA PROTEGIDA", kp, c, size=50), dx=6, dy=8, blur=5, alpha=0.3)
    draw_tag(p, 720, 700, "ZONA PROTEGIDA", kp, col=(214, 240, 200), size=50)
    # presentador (primer plano, sombra más grande)
    shadow(img, lambda q, c: presenter(q, ctx, ta, c), dx=14, dy=16, blur=12, alpha=0.38)
    presenter(p, ctx, ta)
    z = 1.18 + 0.05 * ramp(t, 0, ctx.dur)
    cx = 560 + 25 * ramp(t, T["diez"], 1.5)
    return img, (z, cx, 1080)


def post(ctx, t, img):
    arr = np.asarray(img).astype(np.float32) * ctx.tex
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


def draw_subs(ctx, t, img, subs):
    # sombra de recorte bajo la caja de subtítulos
    from PIL import ImageDraw
    subs.draw(img, t)


def audio(ctx):
    d = ctx.dur
    T = ctx.T
    notes = [hz("G3"), hz("D4"), hz("G4"), hz("B4"), hz("C4"), hz("E4"), hz("G4"), hz("C5"),
             hz("D3"), hz("A3"), hz("D4"), hz("F#4"), hz("G3"), hz("B3"), hz("D4"), hz("G4")]
    gtr = seq(notes, d, 0.22, lambda f: pluck(f, 0.9, int(f)), vol=0.12)
    wind = sfx("wind", d, 11)
    tt = np.arange(len(wind)) / SR
    wenv = 1.0 - 0.7 * np.clip((tt - T["frenan"] + 0.2) / 0.8, 0, 1)
    wind = wind * wenv * 0.35
    ev = [(0.0, sfx("paper", 0.4, 1), 0.5), (0.05, sfx("whoosh", 0.6), 0.25)]
    for i in range(3):
        ev.append((T["planta"] - 0.1 + i * 0.18, sfx("paper", 0.25, 2 + i), 0.55))
        ev.append((T["planta"] - 0.05 + i * 0.18, sfx("pop"), 0.18))
    ev += [(T["diez"] - 0.2, sfx("paper", 0.6, 7), 0.45), (T["cinco"] - 0.1, sfx("pop"), 0.3),
           (T["protegen"] - 0.1, sfx("paper", 0.3, 8), 0.45), (T["protegen"], sfx("chime"), 0.25)]
    mus = np.zeros(int(d * SR), np.float32)
    mus[:len(gtr)] += gtr[:len(mus)]
    mus[:len(wind)] += wind[:len(mus)]
    return mus, ev
