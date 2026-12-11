"""03 Palito pop moderno: colores planos brillantes, formas grandes, tarjetas tipo app flotando."""
import math, random
from PIL import Image
from palitos import *

CFG = dict(num=3, nombre="Palito pop moderno", voz="es-MX-DaliaNeural", rate="+8%", pitch="+2Hz",
           texto="Truco rápido: una luz solar de jardín carga de día y se enciende sola de noche. "
                 "Sin cables, sin recibo de luz. Ideal para tu terreno.",
           sub=dict(font="arialblack", size=74, col=(255, 255, 255), hi=(255, 214, 10), stroke=9,
                    stroke_col=(27, 20, 70), y=1600, maxw=880, upper=True, pop=0.08, shadow=(27, 20, 70), maxwords=5))
NAVY = (27, 20, 70)
DAY = (92, 200, 245)
NIGHT = (58, 12, 163)
SUN = (255, 190, 11)
PINK = (255, 0, 110)
GREEN = (6, 214, 160)
GREEN2 = (4, 170, 128)
YEL = (255, 214, 10)
WHITE = (255, 255, 255)
GROUND = 1340
fig = Figura(dict(col=NAVY, w=0.042, head_fill=WHITE, face=NAVY, cheek=(255, 150, 180), eye="oval"))


def setup(ctx):
    ctx.tn = ctx.wt("noche") - 0.35


def lamp(p, x, base, h, glow, sc=1.0):
    top = base - h * sc
    if glow > 0:
        for i, r in enumerate((150, 110, 75)):
            p.circle(x, top + 55 * sc, r * sc * (0.6 + 0.4 * glow), fill=YEL + (int(45 * glow * (i + 1)),))
    p.rect(x - 9 * sc, top + 70 * sc, x + 9 * sc, base, fill=NAVY)
    p.rect(x - 34 * sc, top + 30 * sc, x + 34 * sc, top + 80 * sc, fill=mix((230, 230, 240), YEL, glow), outline=NAVY, w=7 * sc, r=10 * sc)
    p.poly([(x - 52 * sc, top + 30 * sc), (x + 52 * sc, top + 30 * sc), (x + 36 * sc, top), (x - 36 * sc, top)], fill=NAVY)
    for i in range(1, 4):
        p.line([(x - 40 * sc + i * 20 * sc, top + 3 * sc), (x - 46 * sc + i * 23 * sc, top + 28 * sc)], 2.5 * sc, (90, 120, 255))


def card(img, cx, cy, w, h, ang, sc, draw_fn, shadow_col=NAVY):
    """tarjeta blanca redondeada con sombra plana, rotada"""
    if sc <= 0.01:
        return
    sc *= 1.25
    pad = 30
    tile = Image.new("RGBA", (int((w + pad * 2) * SS), int((h + pad * 2) * SS)), (0, 0, 0, 0))
    tp = Pen(tile, SS, ox=pad, oy=pad)
    tp.rect(10, 14, w + 10, h + 14, fill=shadow_col + (255,), r=34)
    tp.rect(0, 0, w, h, fill=WHITE + (255,), outline=NAVY, w=6, r=34)
    draw_fn(tp, w, h)
    if sc != 1:
        tile = tile.resize((max(1, int(tile.width * sc)), max(1, int(tile.height * sc))), Image.BICUBIC)
    tile = tile.rotate(ang, Image.BICUBIC, expand=True)
    img.paste(tile, (int(cx * SS - tile.width / 2), int(cy * SS - tile.height / 2)), tile)


def frame(ctx, t):
    tn = ctx.tn
    night = ramp(t, tn, 0.55)
    img = canvas(DAY)
    p = Pen(img)
    # cielo: barrido circular a noche desde la luna
    if night > 0:
        p.circle(880, 330, 2400 * night ** 1.5, fill=NIGHT)
    # formas grandes de fondo (girando lento)
    for i, (ox, oy, r, col) in enumerate(((140, 520, 210, (255, 255, 255, 40)), (950, 900, 260, (255, 255, 255, 30)))):
        a = t * 0.4 + i * 2
        p.circle(ox + 30 * math.cos(a), oy + 30 * math.sin(a), r, fill=col)
    # sol / luna
    ks = 1 - night
    if ks > 0:
        sy = 330 + 500 * night
        rays = 12
        for i in range(rays):
            a = 2 * math.pi * i / rays + t * 0.8
            r0, r1 = 150, 200 + 20 * math.sin(t * 6 + i)
            p.line([(880 + r0 * math.cos(a), sy + r0 * math.sin(a)), (880 + r1 * math.cos(a), sy + r1 * math.sin(a))], 16, SUN)
        p.circle(880, sy, 125, fill=SUN)
    if night > 0:
        my = 330 + 300 * (1 - night)
        p.circle(880, my, 110, fill=(255, 244, 214))
        p.circle(925, my - 30, 100, fill=NIGHT)
        rnd = random.Random(2)
        for i in range(30):
            x, y = rnd.uniform(40, 1040), rnd.uniform(80, 1100)
            tw = 0.5 + 0.5 * math.sin(t * 5 + i)
            p.circle(x, y, (3 + 4 * tw) * night, fill=WHITE)
    # colinas planas
    p.ellipse(-400, GROUND - 160, 700, GROUND + 600, fill=mix(GREEN2, (20, 90, 110), night))
    p.ellipse(300, GROUND - 110, 1500, GROUND + 600, fill=mix(GREEN, (30, 120, 130), night))
    p.rect(-10, GROUND, 1090, 1930, fill=mix(GREEN, (30, 120, 130), night))
    # camino de lámparas al final
    T_ideal = ctx.wt("ideal")
    for i, (lx, ly, ls) in enumerate(((760, GROUND - 40, 0.55), (880, GROUND - 70, 0.42), (980, GROUND - 95, 0.33), (150, GROUND - 60, 0.5))):
        k = pop(t, T_ideal + i * 0.18, 0.35)
        if k > 0:
            lamp(p, lx, ly, 260, glow=night * ramp(t, T_ideal + i * 0.18 + 0.1, 0.2), sc=ls * k)
    # lámpara principal: cae y se clava
    T_luz = ctx.wt("luz")
    kl = clamp((t - (T_luz - 0.3)) / 0.35)
    lx, base = 600, GROUND + 10
    if kl > 0:
        yoff = -900 * (1 - kl) ** 2
        sq = 1 + 0.12 * math.sin(math.pi * clamp((t - T_luz + 0.3 - 0.35) / 0.2)) if kl >= 1 else 1
        glow = night * ramp(t, tn + 0.35, 0.25)
        lamp(p, lx, base + yoff, 290 / sq, glow, sc=1.0)
        # carga: rayos del sol hacia el panel
        T_carga = ctx.wt("carga")
        if T_carga - 0.1 < t < tn:
            for j in range(3):
                u = ((t - T_carga) * 1.6 + j / 3) % 1
                x0, y0 = 880, 330
                x1, y1 = lx, base - 290
                xx, yy = lerp(x0, x1, u), lerp(y0, y1, u)
                p.circle(xx, yy, 14, fill=YEL)
                p.circle(xx, yy, 7, fill=WHITE)
    # monito: entra con rebote, señala, festeja
    s = 560
    kin = elastic(clamp(t / 0.7))
    x = lerp(-200, 290, kin)
    ps = GESTOS["saluda"] if t < T_luz - 0.3 else GESTOS["señala"]
    if t < T_luz - 0.3:
        ps = dict(ps, re=25 + 30 * math.sin(t * 14))
    if t > ctx.wt("carga") - 0.2:
        ps = blend(ps, GESTOS["señala_arriba"], ramp(t, ctx.wt("carga") - 0.2, 0.25))
    if t > tn:
        ps = blend(ps, GESTOS["explica"], ramp(t, tn, 0.3))
        ps = dict(ps, re=ps["re"] + 20 * math.sin(t * 7))
    if t > ctx.wt("cables") - 0.2:
        ps = blend(ps, GESTOS["cruzado"], ramp(t, ctx.wt("cables") - 0.2, 0.25))
    if t > ctx.wt("recibo") - 0.2:
        ps = blend(ps, GESTOS["encoge"], ramp(t, ctx.wt("recibo") - 0.2, 0.25))
    bob = 0
    if t > T_ideal - 0.2:
        k = ramp(t, T_ideal - 0.2, 0.25)
        ps = blend(ps, GESTOS["festeja"], k)
        bob = -abs(math.sin((t - T_ideal) * 8)) * 30 * k
    ps = dict(ps, head=ps["head"] + 4 * math.sin(t * 3))
    hip = GROUND - 0.43 * s + bob
    p.ellipse(x - 90, GROUND - 8, x + 90, GROUND + 14, fill=(0, 0, 0, 40))
    fig.draw(p, x, hip, s, ps, facing=1, mouth=ctx.mouth(t), blink=blink_at(t, 3), expr="feliz" if t > T_ideal else "neutral")

    # ---- tarjetas
    # badge del gancho
    kb = pop(t, 0.05, 0.35) * (1 - ramp(t, ctx.wt("luz") + 0.3, 0.25))
    if kb > 0:
        def badge(tp, w, h):
            tp.circle(62, h / 2, 34, fill=PINK)
            tp.text(62, h / 2, "!", "arialblack", 48, WHITE)
            tp.text(115, h / 2, "TRUCO RÁPIDO", "arialblack", 48, NAVY, anchor="lm")
        card(img, 540, 560, 560, 120, -4 + 2 * math.sin(t * 3), kb, badge)
    T_carga = ctx.wt("carga")
    kc = pop(t, T_carga - 0.1, 0.35) * (1 - ramp(t, ctx.wt("cables") - 0.2, 0.25))
    if kc > 0:
        lvl = ramp(t, T_carga, tn - T_carga)

        def bat(tp, w, h):
            tp.circle(70, 70, 34, fill=SUN)
            tp.text(125, 70, "Cargando", "arialblack", 40, NAVY, anchor="lm")
            tp.rect(40, 120, w - 70, 185, outline=NAVY, w=6, r=14)
            tp.rect(w - 66, 138, w - 50, 168, fill=NAVY, r=4)
            tp.rect(50, 130, 50 + (w - 130) * lvl, 175, fill=GREEN, r=10)
            tp.text(w / 2 - 10, 152, f"{int(lvl * 100)}%", "arialblack", 36, NAVY)
        card(img, 350 + 10 * math.sin(t * 2), 470 + 12 * math.sin(t * 2.4), 440, 220, 3, kc, bat)
    kt = pop(t, tn + 0.1, 0.35) * (1 - ramp(t, ctx.wt("cables") - 0.2, 0.25))
    if kt > 0:
        on = ramp(t, tn + 0.35, 0.2)

        def tog(tp, w, h):
            tp.text(40, h / 2, "Auto", "arialblack", 44, NAVY, anchor="lm")
            tp.rect(w - 170, h / 2 - 38, w - 40, h / 2 + 38, fill=mix((200, 200, 210), GREEN, on), r=38)
            tp.circle(lerp(w - 132, w - 78, on), h / 2, 30, fill=WHITE)
        card(img, 740, 700 + 10 * math.sin(t * 2.2), 380, 140, -5, kt, tog)
    for j, (word, label, icon_col, cx, cy, ang) in enumerate((("cables", "Sin cables", PINK, 300, 470, -4),
                                                              ("recibo", "$0 de luz", GREEN2, 700, 700, 5))):
        tw = ctx.wt(word)
        k = pop(t, tw - 0.15, 0.35) * (1 - ramp(t, T_ideal - 0.1, 0.25))
        if k <= 0:
            continue

        def cc(tp, w, h, label=label, icon_col=icon_col, j=j):
            tp.circle(75, h / 2, 48, fill=icon_col)
            if j == 0:  # enchufe tachado
                tp.rect(55, h / 2 - 20, 95, h / 2 + 22, fill=WHITE, r=8)
                tp.line([(65, h / 2 - 36), (65, h / 2 - 20)], 7, WHITE)
                tp.line([(85, h / 2 - 36), (85, h / 2 - 20)], 7, WHITE)
                tp.line([(40, h / 2 + 35), (110, h / 2 - 35)], 9, NAVY)
            else:
                tp.text(75, h / 2, "$", "arialblack", 60, WHITE)
            tp.text(145, h / 2, label, "arialblack", 50, NAVY, anchor="lm")
        card(img, cx + 8 * math.sin(t * 2 + j), cy + 10 * math.sin(t * 2.6 + j), 470, 150, ang, k, cc)
    kp = pop(t, T_ideal + 0.1, 0.4)
    if kp > 0:
        def pin(tp, w, h):
            tp.text(w / 2, h / 2, "Ideal para tu terreno", "arialblack", 44, NAVY)
        card(img, 540, 520 + 8 * math.sin(t * 3), 620, 120, -3, kp, pin, shadow_col=PINK)
    z = lerp(1.0, 1.06, ramp(t, 0, 3)) if t < T_ideal else lerp(1.06, 1.0, ramp(t, T_ideal, 0.8))
    return img, (z, 540, 1000)


def audio(ctx):
    d = ctx.dur
    bpm = 112
    beat = 60 / bpm
    mus = drums(d, bpm, "k.h.s.hkk.h.s.h.", vol=0.10)
    bass = seq([hz("C2"), None, hz("C2"), hz("G2"), hz("A2"), None, hz("A2"), hz("F2")], d, beat / 2,
               lambda f: tone(f, 0.22, "square", decay=0.1), vol=0.06)
    lead = seq([hz("E5"), hz("G5"), None, hz("C6"), None, hz("G5"), hz("A5"), None], d, beat / 2,
               lambda f: tone(f, 0.18, "tri", decay=0.08), vol=0.04)
    mus = mus + bass + lead
    ev = [(0.05, sfx("pop"), 0.5), (0.0, sfx("whoosh"), 0.3), (ctx.wt("luz") + 0.05, sfx("thud"), 0.6),
          (ctx.wt("carga"), sfx("pop"), 0.4), (ctx.tn, sfx("whoosh", 0.6), 0.35), (ctx.tn + 0.35, sfx("click"), 0.8),
          (ctx.wt("cables") - 0.15, sfx("pop"), 0.45), (ctx.wt("recibo") - 0.15, sfx("pop"), 0.45),
          (ctx.wt("ideal"), sfx("chime"), 0.35)]
    for i in range(4):
        ev.append((ctx.wt("ideal") + i * 0.18, sfx("pop"), 0.25))
    return mus, ev
