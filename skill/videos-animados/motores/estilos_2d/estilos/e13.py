"""13 Palito meme: formato meme (texto Impact arriba/abajo), reacciones exageradas, zooms de golpe, lentes al final."""
import math, random
import numpy as np
from PIL import Image, ImageEnhance
from palitos import *

CFG = dict(num=13, nombre="Palito meme", voz="es-MX-JorgeNeural", rate="+10%", pitch="+2Hz",
           texto="Instalas tu tanque, abres la llave… ¡y sale agua café! Error clásico: sin separador "
                 "de primeras aguas. La primera lluvia lava el techo; esa se tira.",
           sub=dict(font="arialblack", size=80, col=(255, 255, 255), hi=(255, 226, 0), stroke=8,
                    stroke_col=(0, 0, 0), y=1640, maxw=940, pop=0.14, maxwords=4))

PX, PY, PW, PH = 30, 250, 1020, 1120  # panel del meme (1x)
G = 960  # suelo dentro del panel
INK = (20, 20, 20)
BROWN = (138, 94, 52)
BLUE = (70, 150, 230)
fig = Figura(dict(col=INK, w=0.038, head_fill=(255, 255, 255), face=INK, hand=0.0, foot=0.04))


def W_(ctx, w, k=0, end=False):
    return ctx.wt(w, k, end=end, exact=True)


def setup(ctx):
    ctx.T = dict(abres=W_(ctx, "abres"), sale=W_(ctx, "sale"), agua=W_(ctx, "agua"), cafe=W_(ctx, "café"),
                 error=W_(ctx, "error"), sep=W_(ctx, "separador"), primera=W_(ctx, "primera"),
                 lava=W_(ctx, "lava"), techo=W_(ctx, "techo"), tira=W_(ctx, "tira"), tira_end=W_(ctx, "tira", end=True))
    ctx.black = canvas((12, 12, 12))
    p = Pen(ctx.black)
    p.rect(PX - 6, PY - 6, PX + PW + 6, PY + PH + 6, fill=(240, 240, 240))
    # fondos del panel
    ctx.sky = {}
    for name, top, bot in (("sol", (120, 196, 245), (210, 236, 252)), ("nub", (120, 132, 150), (180, 190, 204))):
        im = Image.new("RGB", (PW * SS, PH * SS))
        q = Pen(im)
        for i in range(48):
            y = i * 20
            q.rect(0, y, PW, y + 21, fill=mix(top, bot, i / 47))
        if name == "sol":
            q.circle(860, 160, 80, fill=(255, 220, 90))
            for cx, cy in ((180, 180), (560, 120)):
                for dx, r in ((-60, 46), (0, 64), (60, 50)):
                    q.circle(cx + dx, cy, r, fill=(255, 255, 255))
        else:
            for cx, cy in ((150, 140), (440, 110), (760, 150)):
                for dx, r in ((-80, 60), (0, 84), (80, 64)):
                    q.circle(cx + dx, cy, r, fill=(96, 104, 118))
        q.rect(0, G, PW, PH, fill=(120, 170, 80))
        q.rect(0, G, PW, G + 12, fill=(96, 146, 62))
        # casa
        q.rect(60, 640, 420, G, fill=(236, 214, 170), outline=INK, w=6)
        q.rect(140, 760, 230, G, fill=(150, 90, 50), outline=INK, w=5)
        q.rect(290, 720, 380, 810, fill=(170, 220, 250), outline=INK, w=5)
        q.poly([(20, 650), (240, 470), (460, 650)], fill=(196, 70, 50), outline=INK, w=6)
        # canaleta
        q.rect(420, 648, 470, 668, fill=(170, 170, 176), outline=INK, w=4)
        ctx.sky[name] = im


def meme_text(p, txt, cx, cy, k, maxw=960, size=104):
    if k <= 0 or not txt:
        return
    s = size
    while s > 40 and p.textsize(txt, "impact", s)[0] > maxw:
        s -= 4
    p.text(cx, cy, txt, "impact", s * (0.6 + 0.4 * k), (255, 255, 255), stroke=7, stroke_fill=(0, 0, 0))


def tank(q, fill_lvl, col, t):
    x0, x1, y0, y1 = 540, 800, 720, G
    q.rect(x0, y0, x1, y1, fill=(52, 64, 78), outline=INK, w=6, r=10)
    if fill_lvl > 0:
        yy = y1 - (y1 - y0 - 12) * fill_lvl
        q.rect(x0 + 8, yy, x1 - 8, y1 - 6, fill=col, r=6)
        for i in range(6):
            q.line([(x0 + 10 + i * 42, yy + 3 * math.sin(t * 6 + i)), (x0 + 40 + i * 42, yy + 3 * math.sin(t * 6 + i + 1))], 4, (255, 255, 255, 90))
    for k in range(4):
        y = y0 + 40 + k * 60
        q.line([(x0 + 4, y), (x1 - 4, y)], 4, (30, 40, 50, 120))
    q.ellipse(x0 - 6, y0 - 26, x1 + 6, y0 + 22, fill=(40, 50, 62), outline=INK, w=6)
    # llave
    q.rect(x1, 900, x1 + 50, 920, fill=(180, 180, 186), outline=INK, w=4)
    q.rect(x1 + 30, 880, x1 + 42, 902, fill=(200, 50, 40))


def pipes(q, t, ctx, k_sep, brown_lvl, flow):
    pc = (170, 170, 176)
    # bajante -> derivación -> tanque
    q.line([(445, 668), (445, 700)], 26, INK)
    q.line([(445, 700), (650, 700), (650, 735)], 26, INK)
    q.line([(445, 668), (445, 700)], 16, pc)
    q.line([(445, 700), (650, 700), (650, 735)], 16, pc)
    if k_sep > 0:
        h = 230 * k_sep
        q.rect(418, 700, 472, 700 + h, fill=(225, 240, 250), outline=INK, w=6, r=8)
        if brown_lvl > 0:
            yy = 700 + h - (h - 10) * brown_lvl
            q.rect(424, yy, 466, 700 + h - 6, fill=BROWN, r=6)
            q.circle(445, yy - 12, 16, fill=(250, 250, 250), outline=INK, w=4)  # bola flotante
        q.rect(412, 700 + h - 4, 478, 700 + h + 14, fill=(200, 50, 40), outline=INK, w=4, r=4)
        if k_sep >= 1:
            # etiqueta flecha
            o = 12 * math.sin(t * 12)
            q.line([(300 + o, 878), (395 + o, 852)], 10, (255, 230, 0))
            q.poly([(392 + o, 836), (420 + o, 848), (398 + o, 870)], fill=(255, 230, 0))
    if flow:
        col, kind = flow
        for i in range(5):
            u = (t * 2.2 + i / 5) % 1
            if kind == "down":
                q.circle(445, lerp(670, 940, u), 7, fill=col)
            else:
                q.circle(lerp(450, 650, u), 700, 7, fill=col)


def rain(q, t, a=1.0):
    rnd = random.Random(3)
    for i in range(70):
        x = rnd.uniform(0, PW)
        sp = rnd.uniform(900, 1300)
        y = (rnd.uniform(0, 1200) + t * sp) % 1100 - 60
        q.line([(x, y), (x - 8, y + 34)], 3, (210, 225, 245, int(200 * a)))


def frame(ctx, t):
    T = ctx.T
    phase = "A" if t < T["sale"] - 0.05 else "B" if t < T["error"] - 0.05 else "C" if t < T["primera"] - 0.1 else "D"
    pim = ctx.sky["nub" if phase == "D" else "sol"].copy()
    q = Pen(pim)
    if phase == "D":
        rain(q, t)
    # agua del tanque
    lvl = 0.0 if phase in ("A", "B") else 0.8
    tcol = BROWN if phase in ("A", "B") else mix(BROWN, BLUE, ramp(t, T["primera"] + 0.2, 1.5))
    tank(q, lvl, tcol, t)
    k_sep = 0 if phase in ("A", "B") else pop(t, T["sep"] - 0.1, 0.4)
    brown = 1.0 if phase == "D" else (ramp(t, T["sep"] + 0.3, 1.3) if phase == "C" else 0.0)
    flow = None
    if phase == "C" and t > T["sep"] + 0.2:
        flow = (BROWN, "down") if brown < 1 else (BLUE, "side")
    elif phase == "D":
        flow = (BLUE, "side")
    pipes(q, t, ctx, k_sep, brown, flow)
    # personaje
    s = 440
    fx = 900
    face = -1
    expr = "feliz"
    ps = GESTOS["manos_cadera"]
    if phase == "A":
        if t < T["abres"] - 0.25:
            ps = dict(GESTOS["manos_cadera"], head=6 * math.sin(t * 4), lean=-3)
            expr = "feliz"
        else:
            k = ramp(t, T["abres"] - 0.25, 0.35)
            reach = pose(lean=22, ra=70, re=-20 + 30 * math.sin(t * 16) * ramp(t, T["abres"] + 0.1, 0.2), la=-30, le=20, lt=10, lk=-30, rt=-12, rk=-10)
            ps = blend(GESTOS["manos_cadera"], reach, k)
    elif phase == "B":
        ps = GESTOS["susto"]
        expr = "susto"
        ps = dict(ps, la=ps["la"] + 6 * math.sin(t * 30), ra=ps["ra"] - 6 * math.sin(t * 30))
    elif phase == "C":
        ps = blend(GESTOS["susto"], dict(GESTOS["señala"], ra=95 + 5 * math.sin(t * 6)), ramp(t, T["error"] - 0.05, 0.25))
        expr = "neutral"
    else:
        ps = dict(GESTOS["cruzado"])
        ps["head"] = 4 * math.sin(t * 3)
        expr = "feliz"
    hip = G - 0.43 * s
    if phase == "B":
        hip -= 30 * abs(math.sin((t - T["sale"]) * 10)) * math.exp(-(t - T["sale"]) * 3)

    def glasses(pen, J, s_, f):
        if phase != "D":
            return
        kg = clamp((t - (T["tira"] - 0.55)) / 0.45)
        if kg <= 0:
            return
        hx, hy = J["head"]
        r = PROP["head"] * s_
        yy = lerp(hy - 380, hy - 0.12 * r, smooth(kg))
        cx = hx + 0.32 * r * f
        pen.rect(cx - r * 1.05, yy - r * 0.08, cx + r * 0.95, yy + r * 0.06, fill=INK)
        for dx in (-0.62, 0.38):
            pen.rect(cx + dx * r - r * 0.32, yy - r * 0.08, cx + dx * r + r * 0.32, yy + r * 0.34, fill=INK)
            pen.rect(cx + dx * r - r * 0.24, yy - r * 0.02, cx + dx * r - r * 0.12, yy + r * 0.06, fill=(255, 255, 255))

    J = fig.draw(q, fx, hip, s, ps, facing=face, mouth=ctx.mouth(t), blink=blink_at(t, 13) if phase != "B" else 0,
                 expr=expr, extra=glasses)
    # chorro de agua café
    if t > T["abres"] + 0.25 and phase in ("A", "B"):
        k = ramp(t, T["abres"] + 0.25, 0.2)
        for i in range(10):
            u = (t * 3 + i / 10) % 1
            x = 850 + 40 * u
            y = 914 + 90 * u * u
            q.circle(x, y, 10 * k, fill=BROWN)
        q.ellipse(830, G - 10, 960, G + 14, fill=BROWN + (int(200 * k),))
    if phase == "B":
        gx, gy = J["rha"]
        q.poly([(gx - 30, gy - 70), (gx + 30, gy - 70), (gx + 22, gy + 10), (gx - 22, gy + 10)], fill=(230, 245, 255), outline=INK, w=5)
        q.poly([(gx - 27, gy - 45), (gx + 27, gy - 45), (gx + 22, gy + 6), (gx - 22, gy + 6)], fill=BROWN)
        # gotas de susto y líneas de impacto
        hx, hy = J["head"]
        for i in range(10):
            a = i * 36 + t * 40
            r0, r1 = 120, 170 + 20 * math.sin(t * 20 + i)
            q.line([(hx + r0 * math.cos(math.radians(a)), hy + r0 * math.sin(math.radians(a))),
                    (hx + r1 * math.cos(math.radians(a)), hy + r1 * math.sin(math.radians(a)))], 6, INK)
    # zoom de golpe (punch) dentro del panel
    z, cx, cy = 1.28, 575, 700
    if phase == "B":
        hx, hy = J["head"]
        steps = [T["sale"], T["agua"], T["cafe"]]
        n = sum(1 for s_ in steps if t >= s_ - 0.03)
        z = [1.25, 1.7, 2.0, 2.6][n]
        last = max([s_ for s_ in steps if t >= s_ - 0.03] or [T["sale"]])
        z *= 1 + 0.12 * math.exp(-(t - last) * 14)
        cx, cy = (860, 840) if n <= 1 else (hx - 40, hy + 30)
        cx += 14 * math.sin(t * 90) * math.exp(-(t - last) * 6)
        cy += 14 * math.cos(t * 77) * math.exp(-(t - last) * 6)
    elif phase == "C":
        z = 1.28 + 0.6 * (1 - ramp(t, T["error"] - 0.05, 0.25))
        z = max(z, 1.28 + 0.14 * ramp(t, T["sep"], 0.4))
        cx, cy = lerp(575, 560, ramp(t, T["sep"], 0.4)), lerp(700, 760, ramp(t, T["sep"], 0.4))
    elif phase == "D":
        z = 1.28 + 0.04 * math.sin(t * 2)
        if t > T["tira"] - 0.1:
            kz = ramp(t, T["tira"] - 0.1, 0.12)
            z += 0.4 * kz
            cx, cy = lerp(540, J["head"][0] - 60, kz), lerp(700, J["head"][1] + 120, kz)
    hw, hh = PW / 2 / z, PH / 2 / z
    cx, cy = clamp(cx, hw, PW - hw), clamp(cy, hh, PH - hh)
    box = ((cx - hw) * SS, (cy - hh) * SS, (cx + hw) * SS, (cy + hh) * SS)
    panel = pim.resize((PW * SS, PH * SS), Image.BILINEAR, box=box) if z > 1.001 else pim
    if phase == "B":  # "deep fried": más saturación y contraste
        k = 0.4 + 0.25 * min(2, sum(1 for s_ in (T["agua"], T["cafe"]) if t >= s_))
        panel = ImageEnhance.Color(panel).enhance(1 + k * 1.6)
        panel = ImageEnhance.Contrast(panel).enhance(1 + k * 0.5)
    img = ctx.black.copy()
    img.paste(panel, (PX * SS, PY * SS))
    p = Pen(img)
    # textos meme arriba / abajo (dentro del panel)
    TOP, BOT = PY + 90, PY + PH - 90
    if phase == "A":
        meme_text(p, "CUANDO ESTRENAS", PW / 2 + PX, TOP, pop(t, 0.05, 0.25))
        meme_text(p, "TU TANQUE DE LLUVIA", PW / 2 + PX, TOP + 104, pop(t, 0.2, 0.25))
    elif phase == "B":
        meme_text(p, "Y SALE ESTO", PW / 2 + PX, BOT, pop(t, T["sale"] - 0.03, 0.2), size=130)
    elif phase == "C":
        meme_text(p, "ERROR CLÁSICO:", PW / 2 + PX, TOP, pop(t, T["error"] - 0.05, 0.25), size=120)
        meme_text(p, "SIN SEPARADOR DE", PW / 2 + PX, BOT - 104, pop(t, T["sep"] - 0.1, 0.25))
        meme_text(p, "PRIMERAS AGUAS", PW / 2 + PX, BOT, pop(t, T["sep"] + 0.1, 0.25))
    else:
        meme_text(p, "LA PRIMERA LLUVIA", PW / 2 + PX, TOP, pop(t, T["primera"] - 0.1, 0.25))
        meme_text(p, "LAVA EL TECHO", PW / 2 + PX, TOP + 104, pop(t, T["lava"] - 0.05, 0.25))
        if t > T["tira"] - 0.1:
            meme_text(p, "ESA SE TIRA", PW / 2 + PX, BOT, pop(t, T["tira"] - 0.1, 0.2), size=140)
    return img, None


def audio(ctx):
    d = ctx.dur
    T = ctx.T
    # música tonta de meme: bajo saltarín + pizzicato
    notes = [hz("C3"), hz("G3"), hz("E3"), hz("G3"), hz("F3"), hz("A3"), hz("G3"), hz("B2")]
    bass = seq(notes, d, 0.25, lambda f: tone(f, 0.2, "tri", decay=0.08), vol=0.10)
    mel = seq([hz("E5"), None, hz("G5"), None, hz("C6"), None, hz("G5"), None], d, 0.25,
              lambda f: tone(f, 0.15, "square", decay=0.04), vol=0.035)
    mus = bass + mel
    # la música se corta durante el susto (silencio dramático)
    t_ = np.arange(len(mus)) / SR
    cut = (t_ > T["sale"] - 0.03) & (t_ < T["error"] - 0.05)
    mus[cut] *= 0.0
    ev = [(0.0, sfx("pop"), 0.3), (T["abres"] + 0.05, sfx("click"), 0.6), (T["abres"] + 0.25, sfx("splash", 0.9), 0.4)]
    for k, s_ in enumerate((T["sale"], T["agua"], T["cafe"])):
        ev.append((s_ - 0.03, sfx("boom", 1.0), 0.45 + 0.1 * k))
    ev += [(T["error"] - 0.05, sfx("buzz"), 0.5), (T["error"] - 0.05, sfx("scratch"), 0.35),
           (T["sep"] - 0.1, sfx("pop"), 0.4), (T["sep"] + 0.1, sfx("pop"), 0.4),
           (T["primera"] - 0.1, sfx("rain", d - T["primera"] + 0.2, 5), 0.12),
           (T["tira"] - 0.55, sfx("whoosh", 0.4), 0.4), (T["tira"] - 0.1, sfx("thud"), 0.7),
           (T["tira"] - 0.05, sfx("chime"), 0.3)]
    return mus, ev
