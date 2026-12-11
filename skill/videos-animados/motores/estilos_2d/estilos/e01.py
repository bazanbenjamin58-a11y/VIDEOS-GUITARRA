"""01 Monito de palitos clásico: fondo claro liso, trazo negro limpio."""
import math, random
from palitos import *

CFG = dict(num=1, nombre="Monito de palitos clásico", voz="es-MX-JorgeNeural", rate="+4%",
           texto="¿Sabías que tu techo es una fábrica de agua? Cada metro cuadrado, con un milímetro de lluvia, "
                 "te regala un litro. Cien metros de techo, cien litros.",
           sub=dict(font="rounded", size=76, col=(35, 35, 35), hi=(255, 255, 255), hi_box=(255, 122, 0),
                    stroke=0, y=1580, maxw=880, pop=0.0))
BG = (246, 243, 236)
INK = (28, 28, 28)
ACC = (255, 122, 0)
BLUE = (40, 130, 230)
GROUND = 1340
fig = Figura(dict(col=INK, w=0.032, head_fill=(255, 255, 255), face=INK))


def setup(ctx):
    img = canvas(BG)
    p = Pen(img)
    # suelo y casa (estáticos)
    p.line([(-20, GROUND), (1100, GROUND)], 6, INK)
    for i in range(14):
        x = 40 + i * 80
        p.line([(x, GROUND + 22), (x + 30, GROUND + 22)], 4, (200, 196, 188))
    ctx.bg = img


def house(p, t, ctx):
    k = pop(t, ctx.wt("techo") - 0.1, 0.45)
    if k <= 0:
        return
    sx = 730

    def T(x, y):
        return (sx + (x - sx) * k, GROUND + (y - GROUND) * k)
    p.poly([T(540, GROUND), T(540, 860), T(920, 860), T(920, GROUND)], fill=(255, 255, 255), outline=INK, w=7)
    p.poly([T(495, 872), T(730, 620), T(965, 872)], fill=(255, 255, 255), outline=INK, w=8)
    p.rect(*T(690, 1120), *T(780, GROUND), fill=(255, 255, 255), outline=INK, w=6)
    p.circle(*T(765, 1210), 6 * k, fill=INK)
    p.rect(*T(580, 950), *T(660, 1030), fill=(220, 236, 255), outline=INK, w=6)
    p.line([T(620, 950), T(620, 1030)], 4, INK)
    p.line([T(580, 990), T(660, 990)], 4, INK)
    p.rect(*T(810, 950), *T(890, 1030), fill=(220, 236, 255), outline=INK, w=6)
    p.line([T(850, 950), T(850, 1030)], 4, INK)
    # canaleta + bajada al barril
    p.line([T(490, 878), T(985, 878)], 10, (120, 120, 120))
    p.line([T(980, 878), T(980, 1080)], 10, (120, 120, 120))


def barrel(p, t, ctx, level):
    k = pop(t, ctx.wt("regala") - 0.25, 0.4)
    if k <= 0:
        return
    x0, x1, y0, y1 = 930, 1050, GROUND - 230 * k, GROUND
    p.rect(x0, y0, x1, y1, fill=(255, 255, 255), r=12)
    if level > 0:
        yy = y1 - (y1 - y0 - 14) * level - 7
        p.rect(x0 + 7, yy, x1 - 7, y1 - 7, fill=BLUE, r=6)
        pts = [(x, yy + 5 * math.sin(x / 12 + t * 9)) for x in range(x0 + 8, x1 - 6, 6)]
        p.line(pts, 5, (130, 195, 255))
    p.rect(x0, y0, x1, y1, outline=INK, w=7, r=12)
    for yy in (y0 + 45, y1 - 45):
        p.line([(x0, yy), (x1, yy)], 4, INK)


def cloud(p, cx, cy, k):
    for (dx, dy, r) in ((-110, 20, 70), (-30, -30, 95), (70, -5, 80), (140, 30, 58), (20, 40, 70)):
        p.circle(cx + dx * k, cy + dy * k, r * k + 7, fill=INK)
    for (dx, dy, r) in ((-110, 20, 70), (-30, -30, 95), (70, -5, 80), (140, 30, 58), (20, 40, 70)):
        p.circle(cx + dx * k, cy + dy * k, r * k, fill=(255, 255, 255))


def frame(ctx, t):
    img = ctx.bg.copy()
    p = Pen(img)
    T_techo, T_metro, T_mm, T_litro, T_cien = ctx.wt("techo"), ctx.wt("metro"), ctx.wt("milímetro"), ctx.wt("litro"), ctx.wt("cien")
    # lluvia (detrás de la casa)
    kcl = pop(t, T_mm - 0.25, 0.45)
    if t > T_mm - 0.05:
        rnd = random.Random(3)
        dens = 60 if t < T_cien else 110
        for i in range(dens):
            x = rnd.uniform(520, 1000)
            sp = rnd.uniform(1100, 1500)
            y = (rnd.uniform(0, 700) + (t - T_mm) * sp) % 700 + 330
            p.line([(x, y), (x - 5, y + 40)], 5, BLUE + (210,))
    house(p, t, ctx)
    if kcl > 0:
        cloud(p, 740 + 10 * math.sin(t * 1.5), 290, kcl)
    # cuadro 1 m2 en el techo
    k = pop(t, T_metro, 0.35)
    if k > 0 and t < T_cien + 0.4:
        cx, cy, r = 640, 780, 44 * k
        p.poly([(cx - r, cy + r * 0.2), (cx + r * 0.3, cy - r * 1.2), (cx + r * 1.5, cy - r * 0.4), (cx + r * 0.2, cy + r * 1.0)],
               fill=ACC + (110,), outline=ACC, w=6)
        p.rect(330, 560 - 20 * (1 - k), 520, 660, fill=(255, 255, 255), outline=ACC, w=6, r=20)
        p.text(425, 610 - 20 * (1 - k), "1 m²", "rounded", 60, ACC)
        p.line([(520, 640), (cx - 20, cy - 10)], 5, ACC)
    k2 = pop(t, T_mm, 0.35)
    if k2 > 0 and t < T_cien + 0.4:
        p.rect(330, 420 - 20 * (1 - k2), 520, 520, fill=(255, 255, 255), outline=BLUE, w=6, r=20)
        p.text(425, 470 - 20 * (1 - k2), "1 mm", "rounded", 60, BLUE)
    # barril + chorro + nivel
    lvl = 0.0
    if t > T_litro:
        lvl = 0.12 * ramp(t, T_litro, 0.4) + 0.78 * ramp(t, T_cien, 1.6)
    if t > T_litro - 0.15:
        p.line([(980, 1080), (980, GROUND - 230 * 0.6)], 8, BLUE)
        for j in range(3):
            yy = 1090 + ((t * 500 + j * 50) % 110)
            p.circle(980 + 6 * math.sin(j + t * 20), yy, 6, fill=BLUE)
    barrel(p, t, ctx, lvl)
    # contador de litros
    kc = pop(t, T_litro, 0.4)
    if kc > 0:
        n = 1 if t < T_cien else int(round(1 + 99 * ramp(t, T_cien, 1.6)))
        s = 1 + (0.18 * math.sin(math.pi * clamp((t - T_cien - 1.6) / 0.3)) if t > T_cien + 1.6 else 0)
        p.rect(110 - 30 * (s - 1), 150, 530 + 30 * (s - 1), 300, fill=ACC, r=34)
        p.text(320, 225, f"= {n} litro" + ("s" if n > 1 else ""), "rounded", 72 * kc * s, (255, 255, 255))
    # monito: entra caminando, señala, explica, festeja
    t_in = 1.0
    s = 560
    if t < t_in:
        ph = t * 1.7
        x = lerp(-150, 250, smooth(t / t_in) * 0.5 + (t / t_in) * 0.5)
        ps, bob, face = walk(ph), walk_bob(ph), 1
    else:
        x, face, bob = 250, 1, 0
        ps = GESTOS["parado"]
        if t > T_techo - 0.2:
            ps = blend(ps, GESTOS["señala_arriba"], ramp(t, T_techo - 0.2, 0.3))
        if t > T_metro - 0.3:
            ps = blend(ps, GESTOS["explica"], ramp(t, T_metro - 0.3, 0.3))
            ps = dict(ps, re=ps["re"] + 15 * math.sin(t * 5))
        if t > T_litro - 0.3:
            ps = blend(ps, GESTOS["señala"], ramp(t, T_litro - 0.3, 0.3))
        if t > T_cien - 0.2:
            k = ramp(t, T_cien - 0.2, 0.3)
            ps = blend(ps, GESTOS["festeja"], k)
            bob = -abs(math.sin((t - T_cien) * 7)) * 0.05 * k
        ps = dict(ps, head=ps["head"] + 3 * math.sin(t * 2.3))
    hip = GROUND - 0.43 * s + bob * s
    kq = pop(t, ctx.wt("agua", end=True) - 0.1, 0.3) * (1 - ramp(t, ctx.wt("cada") - 0.15, 0.2))
    if kq > 0:
        p.text(x + 120, hip - 0.62 * s - 30 * math.sin(t * 6) * 0.3, "?", "rounded", 150 * kq, ACC)
    p.ellipse(x - 80, GROUND - 7, x + 80, GROUND + 9, fill=(0, 0, 0, 28))
    expr = "feliz" if t > T_cien else "neutral"
    fig.draw(p, x, hip, s, ps, facing=face, mouth=ctx.mouth(t), blink=blink_at(t, 1), expr=expr)
    # cámara: arranca cerca del monito y se abre
    z = lerp(1.2, 1.0, ramp(t, 0.7, 1.3)) + 0.05 * ramp(t, T_cien, 2.0)
    cx = lerp(330, 540, ramp(t, 0.7, 1.3))
    cy = lerp(1000, 960, ramp(t, 0.7, 1.3))
    return img, (z, cx, cy)


def audio(ctx):
    d = ctx.dur
    mus = seq([hz("C5"), None, hz("E5"), hz("G5"), None, hz("E5"), hz("A4"), None], d, 0.25,
              lambda f: tone(f, 0.3, "tri", decay=0.12), vol=0.07)
    mus += pad([chord("C3", "E3", "G3"), chord("A2", "C3", "E3"), chord("F2", "A2", "C3"), chord("G2", "B2", "D3")], d, vol=0.06)
    ev = [(0.1, sfx("whoosh"), 0.25), (ctx.wt("techo") - 0.1, sfx("pop"), 0.5), (ctx.wt("metro"), sfx("pop"), 0.4),
          (ctx.wt("milímetro") - 0.15, sfx("rain", 10)[:int((ctx.dur - ctx.wt("milímetro")) * SR)], 0.12),
          (ctx.wt("litro"), sfx("splash"), 0.4), (ctx.wt("cien"), sfx("whoosh"), 0.2),
          (ctx.wt("cien") + 1.6, sfx("ding"), 0.3)]
    return mus, ev
