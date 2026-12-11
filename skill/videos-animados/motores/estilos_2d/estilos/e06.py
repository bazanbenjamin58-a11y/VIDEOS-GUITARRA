"""06 Palito histórico: grabado en pergamino, casa romana (compluvio, impluvio, cisterna)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from palitos import *

CFG = dict(num=6, nombre="Palito histórico", voz="es-MX-JorgeNeural", rate="+0%", pitch="-4Hz",
           texto="Los romanos ya cosechaban lluvia: el techo de sus casas caía hacia adentro, llenaba un estanque, "
                 "el impluvio, y de ahí pasaba a una cisterna.",
           sub=dict(font="copperplate", size=76, col=(70, 46, 26), hi=(150, 30, 18), stroke=0, y=1720,
                    maxw=900, upper=True, pop=0.0, maxwords=4, index=2))
INK = (62, 40, 22)
INK_A = INK + (255,)
FL = 1050          # piso
L_OUT, L_IN = (110, 560), (400, 690)
R_OUT, R_IN = (970, 560), (680, 690)
fig = Figura(dict(col=INK, w=0.03, head_fill=(240, 222, 182), face=INK))


def hatch_poly(img, pts, step=12, ang=45, w=2.2, col=INK_A):
    """rayado dentro de un polígono"""
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).polygon([(x * SS, y * SS) for x, y in pts], fill=255)
    lay = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(lay)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    a = math.radians(ang)
    L = (x1 - x0) + (y1 - y0)
    k = -L
    while k < L:
        cx, cy = (x0 + x1) / 2 + k * math.cos(a + math.pi / 2), (y0 + y1) / 2 + k * math.sin(a + math.pi / 2)
        d.line([((cx - L * math.cos(a)) * SS, (cy - L * math.sin(a)) * SS), ((cx + L * math.cos(a)) * SS, (cy + L * math.sin(a)) * SS)],
               fill=255, width=int(w * SS))
        k += step
    from PIL import ImageChops
    img.paste(col[:3], (0, 0), ImageChops.multiply(m, lay))


def setup(ctx):
    n = noise2d(W, H, 300, 11, 5)
    n2 = noise2d(W, H, 40, 12, 3)
    c1 = np.array([240, 224, 186], np.float32)
    c2 = np.array([206, 176, 128], np.float32)
    k = (n * 0.75 + n2 * 0.25)[..., None]
    par = c1 * k + c2 * (1 - k)
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (W * 0.55)) ** 2 + ((y - H / 2) / (H * 0.55)) ** 2)
    burn = np.clip((d - 0.7) * 2.2, 0, 1)[..., None] * (0.6 + 0.4 * n[..., None])
    par = par * (1 - burn * 0.55) + np.array([90, 55, 25], np.float32) * burn * 0.35
    img = Image.fromarray(par.clip(0, 255).astype(np.uint8)).resize((W * SS, H * SS), Image.BICUBIC)
    p = Pen(img)
    rnd = random.Random(2)
    for i in range(10):  # manchas
        cx, cy, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(30, 110)
        p.circle(cx, cy, r, fill=(150, 110, 60, 22))
    # marco con greca
    p.rect(55, 150, 1025, 1430, outline=INK, w=6)
    p.rect(72, 167, 1008, 1413, outline=INK, w=2)
    for yb in (110, 1450):
        for i in range(16):
            x = 70 + i * 60
            pts = [(x, yb + 30), (x, yb), (x + 45, yb), (x + 45, yb + 22), (x + 15, yb + 22), (x + 15, yb + 10), (x + 30, yb + 10)]
            p.line(pts, 4, INK)
    # cartela
    p.text(540, 215, "DOMVS ROMANA", "copperplate", 46, INK, index=1)
    p.line([(330, 245), (750, 245)], 2, INK)
    # cielo rayado horizontal
    for yy in range(270, 540, 14):
        p.line([(80, yy), (1000, yy)], 1.4, INK + (150,))
    # techos (tejas)
    for (o, i_, sgn) in ((L_OUT, L_IN, 1), (R_OUT, R_IN, -1)):
        top = [(o[0] - 20 * sgn, o[1] - 6), (i_[0] + 10 * sgn, i_[1] - 6), (i_[0] + 10 * sgn, i_[1] + 34), (o[0] - 20 * sgn, o[1] + 34)]
        p.poly(top, fill=(214, 170, 120), outline=INK, w=4)
        for j in range(12):
            u = j / 12
            xx, yy = lerp(o[0], i_[0], u), lerp(o[1], i_[1], u)
            p.arc(xx + 12 * sgn, yy - 6, 14, 180, 360, 3, INK)
        hatch_poly(img, top, step=10, ang=-25 * sgn)
    # muros y columnas
    for xw in (110, 970):
        p.rect(xw - 22, 560, xw + 22, FL, fill=(232, 212, 172), outline=INK, w=4)
        hatch_poly(img, [(xw - 22, 590), (xw + 22, 590), (xw + 22, FL), (xw - 22, FL)], step=9, ang=60)
    for xc in (400, 680):
        p.rect(xc - 30, 724, xc + 30, 744, fill=(240, 222, 182), outline=INK, w=4)
        p.rect(xc - 20, 744, xc + 20, FL - 20, fill=(240, 222, 182), outline=INK, w=4)
        for f in (-10, 0, 10):
            p.line([(xc + f, 750), (xc + f, FL - 26)], 2, INK)
        hatch_poly(img, [(xc + 8, 744), (xc + 20, 744), (xc + 20, FL - 20), (xc + 8, FL - 20)], step=6, ang=90)
        p.rect(xc - 32, FL - 20, xc + 32, FL, fill=(240, 222, 182), outline=INK, w=4)
    # pared del fondo con fresco
    p.rect(132, 700, 370, FL, outline=INK, w=2)
    p.rect(710, 700, 948, FL, outline=INK, w=2)
    for xx in (250, 830):
        p.arc(xx, 860, 60, 180, 360, 3, INK)
        p.line([(xx - 60, 860), (xx - 60, FL - 2)], 3, INK)
        p.line([(xx + 60, 860), (xx + 60, FL - 2)], 3, INK)
    # piso y subsuelo
    p.rect(80, FL, 1000, FL + 22, fill=(222, 196, 150), outline=INK, w=4)
    for xx in range(80, 1000, 46):
        p.line([(xx, FL), (xx, FL + 22)], 2, INK)
    hatch_poly(img, [(80, FL + 22), (1000, FL + 22), (1000, 1405), (80, 1405)], step=11, ang=35)
    # cisterna (bóveda) — se recorta encima del rayado
    vault = [(330, 1390)] + [(540 + 210 * math.cos(math.radians(a)), 1230 - 110 * math.sin(math.radians(a))) for a in range(180, -1, -10)] + [(750, 1390)]
    vault = [vault[0]] + vault[1:-1][::-1][::-1] + [vault[-1]]
    p.poly(vault, fill=(236, 218, 178), outline=INK, w=5)
    # impluvio
    p.rect(420, FL - 2, 660, FL + 40, fill=(236, 218, 178), outline=INK, w=4)
    # tubo
    p.rect(528, FL + 40, 552, 1130, fill=(236, 218, 178), outline=INK, w=3)
    ctx.bg = img


def ribbon(p, x, y, text, k):
    if k <= 0:
        return
    w = (len(text) * 26 + 70) * k
    h = 56 * k
    p.poly([(x - w / 2 - 34 * k, y - h / 2 + 10 * k), (x - w / 2, y - h / 2 + 10 * k), (x - w / 2, y + h / 2 + 10 * k),
            (x - w / 2 - 34 * k, y + h / 2 + 10 * k), (x - w / 2 - 20 * k, y + 10 * k)], fill=(214, 186, 140), outline=INK, w=3)
    p.poly([(x + w / 2 + 34 * k, y - h / 2 + 10 * k), (x + w / 2, y - h / 2 + 10 * k), (x + w / 2, y + h / 2 + 10 * k),
            (x + w / 2 + 34 * k, y + h / 2 + 10 * k), (x + w / 2 + 20 * k, y + 10 * k)], fill=(214, 186, 140), outline=INK, w=3)
    p.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill=(246, 232, 200), outline=INK, w=4)
    p.text(x, y + 2 * k, text, "copperplate", 38 * k, INK, index=1)


def frame(ctx, t):
    img = ctx.bg.copy()
    p = Pen(img)
    T_ll, T_techo, T_est, T_imp, T_cis = ctx.wt("lluvia"), ctx.wt("techo"), ctx.wt("estanque"), ctx.wt("impluvio"), ctx.wt("cisterna")
    rain = ramp(t, T_ll - 0.3, 0.4)
    # lluvia (trazos de grabado)
    if rain > 0:
        rnd = random.Random(7)
        for i in range(int(70 * rain)):
            x = rnd.uniform(90, 990)
            sp = rnd.uniform(900, 1200)
            yy = (rnd.uniform(0, 600) + t * sp) % 600 + 270
            # se detiene en el techo
            if x < 400:
                lim = lerp(L_OUT[1], L_IN[1], (x - 110) / 290) - 10
            elif x > 680:
                lim = lerp(R_OUT[1], R_IN[1], (970 - x) / 290) - 10
            else:
                lim = FL - 5
            if yy < lim:
                p.line([(x, yy), (x - 4, yy + 26)], 2.2, INK)
    # agua corriendo por los techos hacia adentro
    flow = ramp(t, T_techo - 0.2, 0.5)
    if flow > 0:
        for (o, i_) in ((L_OUT, L_IN), (R_OUT, R_IN)):
            for j in range(6):
                u = ((t * 0.9 + j / 6) % 1)
                xx, yy = lerp(o[0], i_[0], u), lerp(o[1], i_[1], u) - 10
                p.line([(xx, yy), (lerp(o[0], i_[0], u + 0.06), lerp(o[1], i_[1], u + 0.06) - 10)], 5, (60, 90, 120))
            # chorro desde el borde interior
            sx = i_[0] + (12 if i_[0] < 540 else -12)
            for j in range(5):
                u = (t * 2.2 + j / 5) % 1
                yy = lerp(i_[1] + 20, FL - 5, u)
                xx = sx + (60 if i_[0] < 540 else -60) * u ** 0.5
                p.circle(xx, yy, 5, fill=(60, 90, 120))
    # nivel del impluvio
    lv = 0.25 * ramp(t, T_techo, 1.0) + 0.6 * ramp(t, T_est - 0.2, 1.2)
    if lv > 0:
        top = FL + 38 - 36 * lv
        p.rect(424, top, 656, FL + 37, fill=(150, 175, 190))
        for xx in range(430, 650, 16):
            p.line([(xx, top + 3 + 2 * math.sin(xx / 10 + t * 6)), (xx + 8, top + 3 + 2 * math.sin(xx / 10 + t * 6 + 1))], 2, INK)
        # ondas de gotas
        for j in range(3):
            u = (t * 1.3 + j / 3) % 1
            cx = 470 + j * 70
            p.ellipse(cx - 40 * u, top - 6 * u, cx + 40 * u, top + 6 * u, outline=INK + (int(255 * (1 - u)),), w=2)
    # tubo + cisterna
    cf = ramp(t, T_cis - 0.6, 1.8)
    if t > T_imp:
        for j in range(5):
            u = (t * 1.8 + j / 5) % 1
            p.circle(540, lerp(FL + 45, 1128, u), 6, fill=(60, 90, 120))
    if cf > 0:
        top = 1385 - 215 * cf

        def arch(x):
            u = clamp(abs(x - 540) / 205)
            return 1230 - 108 * math.sqrt(max(0, 1 - u * u)) + 4

        def half(y):  # medio ancho interior a la altura y
            if y >= 1230:
                return 202
            v = clamp((1230 - y) / 108)
            return 202 * math.sqrt(max(0, 1 - v * v))
        pts = [(x, max(arch(x), top + 4 * math.sin(x / 18 + t * 4))) for x in range(338, 743, 12)]
        poly = [(338, 1386)] + pts + [(742, 1386)]
        p.poly(poly, fill=(150, 175, 190))
        p.line([q for q in pts if q[1] > arch(q[0]) + 1], 3, INK)
        for yy in range(int(top) + 18, 1380, 14):
            hw = half(yy) - 8
            p.line([(540 - hw, yy), (540 + hw, yy)], 1.5, INK + (140,))
    # etiquetas en cinta
    ribbon(p, 250, 470, "COMPLUVIUM", pop(t, T_techo, 0.4))
    ribbon(p, 540, 985, "IMPLUVIUM", pop(t, T_imp - 0.1, 0.4))
    ribbon(p, 540, 1280, "CISTERNA", pop(t, T_cis - 0.1, 0.4))
    # romano con toga
    s = 380
    x = 225
    ps = GESTOS["parado"]
    if t > 0.2:
        ps = blend(ps, pose(ra=120, re=-20, la=-20, le=-30, head=-6), ramp(t, 0.2, 0.4))  # orador
    if t > T_techo - 0.2:
        ps = blend(ps, GESTOS["señala_arriba"], ramp(t, T_techo - 0.2, 0.3))
    if t > T_est - 0.2:
        ps = blend(ps, GESTOS["señala"], ramp(t, T_est - 0.2, 0.3))
        ps = dict(ps, ra=ps["ra"] - 25)
    if t > T_cis - 0.2:
        ps = blend(ps, GESTOS["explica"], ramp(t, T_cis - 0.2, 0.3))
        ps = dict(ps, re=ps["re"] + 12 * math.sin(t * 5))
    ps = dict(ps, head=ps["head"] + 3 * math.sin(t * 2))
    hip = FL - 0.43 * s

    def toga(pen, J, s_, f):
        nx, ny = J["neck"]
        hx, hy = J["hip"]
        pts = [(nx - 22, ny + 5), (nx + 26, ny + 10), (hx + 48, hy + 70), (hx - 40, hy + 90), (hx - 34, hy + 10)]
        pen.poly(pts, fill=(246, 236, 210), outline=INK, w=4)
        for j in range(4):
            pen.line([(nx - 10 + j * 12, ny + 20), (hx - 25 + j * 20, hy + 75)], 2, INK)
        # corona de laurel
        cx, cy = J["head"]
        r = PROP["head"] * s_
        for a in range(200, 341, 22):
            ax, ay = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
            pen.ellipse(ax - 10, ay - 5, ax + 10, ay + 5, fill=(110, 120, 60))
    fig.draw(p, x, hip, s, ps, facing=1, mouth=ctx.mouth(t), blink=blink_at(t, 6), extra=toga)
    # cámara: Ken Burns
    z = lerp(1.07, 1.0, ramp(t, 0, 3.5))
    cy = lerp(880, 960, ramp(t, 0, 3.5))
    cx = 540
    if t > T_imp - 0.5:
        z = lerp(z, 1.14, ramp(t, T_imp - 0.5, 1.5))
        cy = lerp(cy, 1180, ramp(t, T_imp - 0.5, 1.5))
    return img, (z, cx, cy)


def audio(ctx):
    d = ctx.dur
    mus = pad([chord("D3", "F3", "A3"), chord("A#2", "D3", "F3"), chord("C3", "E3", "G3"), chord("A2", "C#3", "E3")], d, kind="saw", vol=0.07, cutoff=900)
    harp = seq([hz("D4"), hz("F4"), hz("A4"), hz("D5"), hz("A4"), hz("F4"), hz("E4"), hz("C#4")], d, 0.3,
               lambda f: pluck(f, 1.0, int(f)), vol=0.07)
    ev = [(ctx.wt("lluvia") - 0.3, sfx("rain", d)[:int((d - ctx.wt("lluvia") + 0.3) * SR)], 0.10),
          (ctx.wt("techo") - 0.1, sfx("paper"), 0.3), (ctx.wt("impluvio") - 0.1, sfx("paper", seed=2), 0.3),
          (ctx.wt("cisterna") - 0.1, sfx("paper", seed=3), 0.3), (ctx.wt("estanque"), sfx("splash"), 0.3),
          (ctx.wt("cisterna"), sfx("ding"), 0.12)]
    return mus + harp, ev
