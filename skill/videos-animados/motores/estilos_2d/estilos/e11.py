"""11 Palito supervivencia: monte, fogata, refugio, barras de estado tipo juego (agua, comida, energía)."""
import math, random
import numpy as np
from PIL import Image
from palitos import *

CFG = dict(num=11, nombre="Palito supervivencia", voz="es-MX-JorgeNeural", rate="+4%", pitch="-3Hz",
           texto="Regla de supervivencia: sin agua aguantas unos tres días; sin comida, unas tres semanas. "
                 "Por eso, lo primero no es la comida: es el agua.",
           sub=dict(font="futura", size=84, col=(255, 255, 255), hi=(255, 140, 30), stroke=9,
                    stroke_col=(20, 16, 12), y=1610, maxw=900, pop=0.1, maxwords=4, index=4, upper=True))
GROUND = 1330
ORG = (255, 140, 30)
HUD = (18, 22, 20)
fig = Figura(dict(col=(28, 26, 22), w=0.036, head_fill=(236, 212, 180), face=(28, 26, 22)))


def setup(ctx):
    ctx.T_dias = ctx.wt("días")
    ctx.T_sem = ctx.wt("semanas")
    ctx.T_sin = ctx.wt("sin", exact=True)
    ctx.T_eso = ctx.wt("eso")
    ctx.T_agua2 = ctx.wt("agua", 1, exact=True)
    img = canvas()
    p = Pen(img)
    top, bot = (54, 40, 84), (238, 128, 76)
    for i in range(60):
        y = i * 23
        p.rect(0, y, W, y + 24, fill=mix(top, bot, i / 59))
    p.circle(760, 980, 120, fill=(255, 196, 120))
    # montañas en capas
    for k, (col, base, amp, f) in enumerate((((96, 62, 100), 1020, 260, 0.004), ((66, 46, 80), 1120, 200, 0.007), ((44, 34, 58), 1200, 140, 0.011))):
        pts = [(x, base - amp * (0.5 + 0.5 * math.sin(x * f + k * 2)) * (0.7 + 0.3 * math.sin(x * f * 3.1))) for x in range(-20, 1101, 20)]
        p.poly(pts + [(1100, GROUND), (-20, GROUND)], fill=col)
    # pinos
    rnd = random.Random(5)
    for i in range(16):
        x = rnd.uniform(-20, 1100)
        h = rnd.uniform(160, 300)
        b = GROUND - rnd.uniform(0, 60)
        p.rect(x - 6, b - 30, x + 6, b, fill=(24, 20, 26))
        for j in range(3):
            w = (60 - j * 14) * h / 240
            yb = b - 20 - j * h * 0.28
            p.poly([(x - w, yb), (x, yb - h * 0.45), (x + w, yb)], fill=(24 + j * 4, 40 + j * 4, 38))
    # suelo
    p.rect(0, GROUND, W, H, fill=(40, 34, 30))
    p.rect(0, GROUND, W, GROUND + 14, fill=(62, 70, 44))
    # río a la izquierda
    p.poly([(-20, GROUND + 10), (330, GROUND + 10), (260, H), (-20, H)], fill=(52, 92, 120))
    # refugio (lean-to)
    for i in range(9):
        x = 820 + i * 26
        p.line([(x, GROUND), (x + 120, GROUND - 240)], 12, (88, 60, 36))
    p.line([(800, GROUND - 230), (1080, GROUND - 250)], 14, (70, 48, 30))
    for i in range(6):
        p.line([(830 + i * 40, GROUND - 40 - i * 30), (930 + i * 40, GROUND - 60 - i * 34)], 10, (50, 90, 50))
    ctx.bg = img


def fire(p, x, y, t):
    for j in range(4):
        a = j * math.pi / 4
        p.line([(x - 60 * math.cos(a), y + 8), (x + 60 * math.cos(a), y - 6)], 12, (70, 46, 28))
    for i in range(6):
        ph = t * 10 + i * 1.9
        h = 110 + 35 * math.sin(ph) + 15 * math.sin(ph * 2.2)
        w = 34 - i * 4
        ox = (i - 2.5) * 10 + 5 * math.sin(ph * 1.4)
        col = [(255, 90, 20), (255, 150, 30), (255, 220, 110)][i % 3]
        p.poly([(x + ox - w, y), (x + ox + 6 * math.sin(ph), y - h * (1 - i * 0.1)), (x + ox + w, y)], fill=col)
    for j in range(10):
        u = (t * 0.6 + j / 10) % 1
        p.circle(x + 30 * math.sin(j * 2.3 + u * 5), y - 80 - u * 360, 5 * (1 - u), fill=(255, 200, 90))
    for r, a in ((260, 26), (160, 34)):
        p.circle(x, y - 40, r, fill=(255, 150, 60, a))


def bar(p, x, y, w, val, col, label, icon, t, flash=False):
    p.rect(x, y, x + 110, y + 70, fill=col, r=14)
    p.text(x + 55, y + 36, icon, "/System/Library/Fonts/Supplemental/Arial Unicode.ttf", 44, (255, 255, 255))
    p.rect(x + 124, y + 8, x + w, y + 62, fill=(50, 54, 52), r=10)
    fc = col
    if flash and int(t * 6) % 2 == 0:
        fc = (255, 60, 50)
    if val > 0.005:
        p.rect(x + 130, y + 14, x + 130 + (w - 136) * val, y + 56, fill=fc, r=8)
    p.text(x + 140, y + 35, label, "futura", 34, (255, 255, 255), anchor="lm", index=4)
    p.text(x + w - 14, y + 35, f"{int(round(val * 100))}%", "futura", 34, (255, 255, 255), anchor="rm", index=4)


def frame(ctx, t):
    img = ctx.bg.copy()
    p = Pen(img)
    T_d, T_s, T_eso, T_a2 = ctx.T_dias, ctx.T_sem, ctx.T_eso, ctx.T_agua2
    T_sin = ctx.T_sin
    fire(p, 620, GROUND + 4, t)
    # niveles
    water = 1 - ramp(t, T_sin, T_d + 0.4 - T_sin) * 0.92
    if t > T_a2 - 0.3:
        water = lerp(water, 1.0, ramp(t, T_a2 - 0.3, 0.9))
    food = 1 - ramp(t, ctx.wt("comida") - 0.2, 2.0) * 0.35
    energy = 0.8 - 0.25 * ramp(t, T_sin, 2) + 0.3 * ramp(t, T_a2, 0.8)
    # monito
    s = 470
    x = 450
    face = 1
    ps = GESTOS["parado"]
    if t < T_sin:
        ps = blend(ps, pose(la=30, le=-60, ra=40, re=-70, lean=6), ramp(t, 0.2, 0.3))  # manos al fuego
        ps = dict(ps, re=ps["re"] + 8 * math.sin(t * 4))
    elif t < T_eso - 0.2:
        tired = ramp(t, T_sin, 1.5)
        ps = blend(GESTOS["explica"], pose(lean=14, la=10, ra=20, re=-20, head=16, lk=-10, rk=-12), tired * 0.7)
        ps = dict(ps, lean=ps["lean"] + 4 * math.sin(t * 3) * tired)
        face = 1
    elif t < T_a2 - 0.6:
        u = clamp((t - T_eso + 0.2) / (T_a2 - 0.6 - T_eso + 0.2))
        x = lerp(450, 250, smooth(u))
        ps = walk(t * 1.8)
        face = -1
    else:
        x, face = 250, -1
        ps = blend(walk(t * 1.8), pose(lean=-4, ra=125, re=-15, la=-30, le=-30, head=-8, lt=-10, rt=12), ramp(t, T_a2 - 0.6, 0.3))
    bob = walk_bob(t * 1.8) * s if T_eso - 0.2 < t < T_a2 - 0.6 else 0
    hip = GROUND - 0.43 * s + bob

    def pack(pen, J, s_, f):
        nx, ny = J["neck"]
        hx, hy = J["hip"]
        bx = (nx + hx) / 2 - 40 * f
        by = (ny + hy) / 2
        pen.rect(bx - 40, by - 70, bx + 40, by + 60, fill=(90, 100, 60), outline=(28, 26, 22), w=5, r=16)
        cx, cy = J["head"]
        r = PROP["head"] * s_
        pen.rect(cx - r * 1.02, cy - r * 0.95, cx + r * 1.02, cy - r * 0.55, fill=(200, 60, 40), r=6)
    J = fig.draw(p, x, hip, s, ps, facing=face, mouth=ctx.mouth(t), blink=blink_at(t, 11),
                 expr="feliz" if t > T_a2 + 0.2 else ("preocupa" if T_sin < t < T_eso else "neutral"), extra=pack)
    if t > T_a2 - 0.6:  # botella
        hx, hy = J["rha"]
        p.rect(hx - 18, hy - 60, hx + 18, hy + 10, fill=(80, 160, 220), outline=(28, 26, 22), w=4, r=8)
        p.rect(hx - 10, hy - 74, hx + 10, hy - 58, fill=(40, 40, 40), r=3)
    # ---- HUD
    kh = pop(t, 0.1, 0.4)
    if kh > 0:
        ox = -600 * (1 - kh)
        q = Pen(img, ox=ox)
        q.rect(40, 130, 700, 450, fill=HUD + (210,), r=24)
        q.rect(40, 130, 700, 140, fill=ORG, r=4)
        bar(q, 60, 160, 620, water, (60, 150, 230), "AGUA", "💧" if False else "●", t, flash=water < 0.3)
        bar(q, 60, 255, 620, food, (230, 150, 40), "COMIDA", "▲", t)
        bar(q, 60, 350, 620, energy, (110, 190, 80), "ENERGÍA", "◆", t)
    # contador de días
    kd = pop(t, 0.3, 0.4)
    if kd > 0:
        day = 1 + int(2 * ramp(t, T_sin, T_d + 0.3 - T_sin)) if t < T_s - 0.4 else 21
        if T_s - 0.4 <= t < T_s + 0.6:
            day = 3 + int(18 * ramp(t, T_s - 0.4, 0.9))
        p.rect(725, 130, 1040, 250, fill=HUD + (210,), r=24)
        p.text(882, 190, f"DÍA {day}", "futura", 70 * kd, ORG, index=4)
    # chips comparativos
    for k, (tw, lab, col) in enumerate(((T_d, "AGUA · 3 DÍAS", (60, 150, 230)), (T_s, "COMIDA · 3 SEMANAS", (230, 150, 40)))):
        kc = pop(t, tw - 0.1, 0.35) * (1 - ramp(t, T_eso - 0.1, 0.3))
        if kc > 0:
            y = 560 + k * 120
            w = 520 if k == 0 else 700
            p.rect(540 - w / 2 * kc, y - 45, 540 + w / 2 * kc, y + 45, fill=col, r=45)
            p.text(540, y, lab, "futura", 56 * kc, (255, 255, 255), index=4)
    # comida tachada / +100 agua
    if t > ctx.wt("comida", 1) - 0.1 and t < T_a2 + 0.2:
        kx = pop(t, ctx.wt("comida", 1) - 0.1, 0.3)
        p.rect(400, 560, 680, 680, fill=(230, 150, 40), r=20)
        p.text(540, 620, "COMIDA", "futura", 60 * kx, (255, 255, 255), index=4)
        p.line([(380, 690), (700, 550)], 14 * kx, (230, 40, 30))
    if t > T_a2 + 0.2:
        k = ramp(t, T_a2 + 0.2, 0.6)
        p.text(540, 800 - 70 * k, "+100 AGUA", "futura", 80, (90, 190, 255, int(255 * (1 - k * 0.3))), stroke=5, stroke_fill=(10, 30, 50), index=4)
        p.rect(270, 560, 810, 690, fill=(60, 150, 230), r=30)
        p.text(540, 625, "PRIMERO: AGUA", "futura", 62, (255, 255, 255), index=4)
    # viñeta roja de peligro cuando el agua está baja
    z = 1.0 + 0.05 * ramp(t, 0, ctx.dur)
    for tp in (T_d, T_s):
        z += 0.035 * math.exp(-max(0, t - tp) * 5) * (t > tp)
    cx = 540 - 60 * ramp(t, T_eso, 2.0)
    return img, (z, cx, 1000)


def post(ctx, t, img):
    w = 1 - ramp(ctx.T_agua2 - 0.3, 0, 1)  # placeholder
    if ctx.T_sin < t < ctx.T_agua2 - 0.2:
        a = (0.5 + 0.5 * math.sin(t * 8)) * 0.25 * ramp(t, ctx.T_sin + 0.5, 0.5)
        arr = np.asarray(img).astype(np.float32)
        yy, xx = np.mgrid[0:H:8, 0:W:8]
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        m = np.clip(d - 0.6, 0, 1)
        import cv2
        m = cv2.resize(m.astype(np.float32), (W, H))[..., None] * a
        arr = arr * (1 - m) + np.array([200, 20, 20], np.float32) * m
        img = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    return img


def audio(ctx):
    d = ctx.dur
    pulse = drums(d, 96, "k...k...", vol=0.10)
    drone = pad([chord("E2", "B2", "E3"), chord("C2", "G2", "E3")], d, kind="saw", vol=0.06, cutoff=800)
    ev = [(0.0, sfx("fire", d), 0.18), (0.0, sfx("wind", d, 3), 0.10), (0.1, sfx("whoosh"), 0.3),
          (ctx.T_dias - 0.1, sfx("pop"), 0.4), (ctx.T_sem - 0.1, sfx("pop"), 0.4)]
    for i in range(6):
        ev.append((ctx.T_sin + 0.5 + i * 0.25, sfx("buzz"), 0.12))
    ev += [(ctx.wt("comida", 1), sfx("buzz"), 0.3), (ctx.T_agua2, sfx("splash"), 0.35), (ctx.T_agua2 + 0.2, sfx("chime"), 0.3)]
    return pulse + drone, ev
