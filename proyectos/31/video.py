"""31 Cómo elegir tu primera guitarra: palito pop sobre los fondos de la serie (Higgsfield)."""
import math, random, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from palitos import *
from personajes import personaje

FONDOS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "fondos", "")
CFG = dict(num=31, nombre="Cómo elegir tu primera guitarra", voz="Kore", rate="+10%",
           texto="Antes de comprar tu primera guitarra, preguntate: ¿qué música querés tocar? Folklore o música "
                 "clásica: una criolla, con cuerdas de nylon, blandas y baratas. Pop o fogón: una acústica, con "
                 "cuerdas de metal. Rock o blues: una eléctrica con un ampli chico. Y guardate plata para que un "
                 "luthier te la ajuste. Una barata bien ajustada se toca mejor que una cara mal ajustada. La mejor "
                 "primera guitarra es la que te dan ganas de agarrar todos los días.",
           max_voz=31.0, max_dur=33.0, tail=0.9,
           sub=dict(font="arialblack", size=74, col=(255, 255, 255), hi=(255, 214, 10), stroke=9,
                    stroke_col=(27, 20, 70), y=1610, maxw=900, upper=True, pop=0.08, shadow=(27, 20, 70), maxwords=4))
NAVY = (27, 20, 70)
PINK = (255, 0, 110)
GREEN = (6, 190, 140)
RED = (230, 57, 70)
YEL = (255, 214, 10)
WHITE = (255, 255, 255)
WOOD = (120, 72, 40)
GROUND = 1430
fig = Figura(dict(col=NAVY, w=0.042, head_fill=WHITE, face=NAVY, cheek=(255, 150, 180), eye="oval"))


# ---------------------------------------------------------------- fondos
def _fondo(n):
    im = Image.open(glob.glob(FONDOS + f"fondo_{n:02d}_*.jpg")[0]).convert("RGB").resize((W * SS, H * SS), Image.LANCZOS)
    # degradé oscuro abajo para que se lean los subtítulos
    sh = Image.new("L", (1, H * SS))
    for y in range(H * SS):
        k = clamp((y / (H * SS) - 0.62) / 0.3)
        sh.putpixel((0, y), int(150 * smooth(k)))
    sh = sh.resize((W * SS, H * SS))
    return Image.composite(Image.new("RGB", im.size, (12, 8, 30)), im, sh)


def setup(ctx):
    w = ctx.wt
    ctx.T = dict(pre=w("preguntate"), mus=w("musica"), folk=w("folklore"), cri=w("criolla"), nyl=w("nylon"),
                 pop=w("pop", exact=True), acu=w("acustica"), met=w("metal"), rock=w("rock"), ele=w("electrica"),
                 amp=w("ampli"), gua=w("guardate"), plata=w("plata"), lut=w("luthier"), bar=w("barata", exact=True),
                 cara=w("cara", exact=True), mej=w("mejor", 1), ganas=w("ganas"), dias=w("dias"))
    ctx.bg = [_fondo(38), _fondo(11), _fondo(14)]


# ---------------------------------------------------------------- dibujos
def _circ(cx, cy, r, n=30):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def guitar(p, x, y, sc, ang, kind="criolla"):
    """guitarra con el cuerpo en (x, y), mástil hacia arriba girado 'ang' grados"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))

    def T(pts):
        return [(x + (px * ca - py * sa) * sc, y + (px * sa + py * ca) * sc) for px, py in pts]

    def R(x0, y0, x1, y1):
        return T([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

    ow = 7
    if kind == "electrica":
        body = [(-10, 40, 88), (30, 35, 80), (0, -25, 66), (-52, -85, 30), (42, -72, 26)]
        col = (214, 40, 57)
        nw = 24
        head = [(-12, -380), (12, -380), (30, -470), (8, -480), (-12, -440)]
    else:
        body = [(0, 45, 100), (0, -65, 76)]
        col = (232, 170, 92) if kind == "criolla" else (190, 112, 52)
        nw = 32 if kind == "criolla" else 26
        head = [(-26, -378), (26, -378), (30, -455), (-30, -455)]
    # contorno
    for cx_, cy_, r in body:
        p.poly(T(_circ(cx_, cy_, r + ow)), fill=NAVY)
    p.poly(R(-nw / 2 - ow, -385, nw / 2 + ow, -100), fill=NAVY)
    hx = sum(a for a, _ in head) / len(head)
    hy = sum(b for _, b in head) / len(head)
    p.poly(T([(hx + (a - hx) * 1.25, hy + (b - hy) * 1.18) for a, b in head]), fill=NAVY)
    # relleno
    for cx_, cy_, r in body:
        p.poly(T(_circ(cx_, cy_, r)), fill=col)
    p.poly(R(-nw / 2, -385, nw / 2, -100), fill=WOOD)
    p.poly(T(head), fill=(70, 40, 25) if kind != "electrica" else (235, 225, 205))
    for i in range(1, 9):
        yy = -385 + i * 32
        p.line(T([(-nw / 2, yy), (nw / 2, yy)]), 2.2 * sc, (225, 225, 230))
    if kind == "electrica":
        p.poly(T([(-42, -72), (28, -72), (52, 18), (30, 88), (-44, 88), (-60, 18)]), fill=(248, 246, 240))
        for yy in (-40, 0, 40):
            p.poly(R(-24, yy - 7, 24, yy + 7), fill=(30, 30, 35))
        for kx, ky in ((42, 60), (52, 84)):
            p.poly(T(_circ(kx, ky, 8, 12)), fill=(30, 30, 35))
        p.poly(R(-30, 62, 30, 72), fill=(160, 165, 175))
        b_y, s_col = 67, (205, 210, 220)
    else:
        if kind == "acustica":
            p.poly(T(_circ(26, -12, 28, 20)), fill=(60, 34, 22))
        p.poly(T(_circ(0, -45, 34)), fill=(245, 225, 180))
        p.poly(T(_circ(0, -45, 27)), fill=(40, 24, 18))
        p.poly(R(-42, 68, 42, 86), fill=(70, 40, 25))
        b_y, s_col = 77, ((250, 244, 225) if kind == "criolla" else (205, 210, 220))
    for i in range(6):
        u = (i - 2.5) / 2.5
        p.line(T([(u * (nw / 2 - 4), -385), (u * 22, b_y)]), 1.6 * sc, s_col, cap=False)
    for i in range(3):
        for sgn in (-1, 1):
            p.poly(T(_circ(hx + sgn * 34, -395 - i * 24, 7, 10)), fill=(200, 200, 205))


def amp(p, x, y, sc):
    p.rect(x - 52 * sc, y - 50 * sc, x + 52 * sc, y + 50 * sc, fill=(35, 32, 40), outline=NAVY, w=5 * sc, r=8 * sc)
    p.rect(x - 42 * sc, y - 22 * sc, x + 42 * sc, y + 40 * sc, fill=(90, 80, 70), r=4 * sc)
    for i in range(5):
        yy = y - 16 * sc + i * 12 * sc
        p.line([(x - 38 * sc, yy), (x + 38 * sc, yy)], 2 * sc, (60, 52, 45), cap=False)
    for i in range(3):
        p.circle(x - 30 * sc + i * 16 * sc, y - 37 * sc, 5 * sc, fill=(220, 200, 120))


def heart(p, x, y, r, col=PINK):
    p.circle(x - r * 0.5, y, r * 0.56, fill=col)
    p.circle(x + r * 0.5, y, r * 0.56, fill=col)
    p.poly([(x - r * 1.04, y + r * 0.16), (x + r * 1.04, y + r * 0.16), (x, y + r * 1.25)], fill=col)


def note(p, x, y, s, col):
    p.ellipse(x - 15 * s, y - 11 * s, x + 15 * s, y + 11 * s, fill=col)
    p.line([(x + 13 * s, y), (x + 13 * s, y - 62 * s)], 7 * s, col)
    p.line([(x + 13 * s, y - 62 * s), (x + 36 * s, y - 44 * s)], 7 * s, col)


def wrench(p, x, y, s, ang, col=NAVY):
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    p.line([(x - dx * 40 * s, y - dy * 40 * s), (x + dx * 40 * s, y + dy * 40 * s)], 16 * s, col)
    hx, hy = x + dx * 48 * s, y + dy * 48 * s
    p.circle(hx, hy, 22 * s, fill=col)
    p.circle(hx + dx * 12 * s, hy + dy * 12 * s, 11 * s, fill=WHITE)


def check(p, x, y, r, ok):
    p.circle(x, y, r, fill=GREEN if ok else RED)
    if ok:
        p.line([(x - r * 0.45, y + r * 0.02), (x - r * 0.1, y + r * 0.38), (x + r * 0.5, y - r * 0.38)], r * 0.22, WHITE)
    else:
        p.line([(x - r * 0.4, y - r * 0.4), (x + r * 0.4, y + r * 0.4)], r * 0.22, WHITE)
        p.line([(x - r * 0.4, y + r * 0.4), (x + r * 0.4, y - r * 0.4)], r * 0.22, WHITE)


def card(img, cx, cy, w, h, ang, sc, draw_fn, shadow_col=NAVY):
    """tarjeta blanca redondeada con sombra plana, rotada (igual que el estilo 03)"""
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


# ---------------------------------------------------------------- cuadro
def frame(ctx, t):
    T = ctx.T
    k1 = ramp(t, T["gua"] - 0.3, 0.4)
    k2 = ramp(t, T["mej"] - 0.3, 0.4)
    if k2 >= 1:
        img = ctx.bg[2].copy()
    elif k2 > 0:
        img = Image.blend(ctx.bg[1], ctx.bg[2], k2)
    elif k1 >= 1:
        img = ctx.bg[1].copy()
    elif k1 > 0:
        img = Image.blend(ctx.bg[0], ctx.bg[1], k1)
    else:
        img = ctx.bg[0].copy()
    p = Pen(img)

    # ---- monito
    s = 560
    x = lerp(-200, 250, elastic(clamp(t / 0.7)))
    final = t > T["mej"] - 0.2
    ps = GESTOS["saluda"]
    if t < T["pre"] - 0.2:
        ps = dict(ps, re=25 + 30 * math.sin(t * 14))
    else:
        ps = blend(ps, GESTOS["piensa"], ramp(t, T["pre"] - 0.2, 0.25))
    if t > T["folk"] - 0.2:
        ps = blend(ps, GESTOS["explica"], ramp(t, T["folk"] - 0.2, 0.25))
        ps = dict(ps, re=ps["re"] + 18 * math.sin(t * 6))
        for key in ("folk", "pop", "rock"):
            kk = ramp(t, T[key] - 0.15, 0.2) * (1 - ramp(t, T[key] + 0.9, 0.3))
            if kk > 0:
                ps = blend(ps, GESTOS["señala_arriba"], kk)
    if t > T["plata"] - 0.2:
        ps = blend(ps, GESTOS["manos_cadera"], ramp(t, T["plata"] - 0.2, 0.25))
    if t > T["lut"] - 0.2:
        ps = blend(ps, GESTOS["señala"], ramp(t, T["lut"] - 0.2, 0.25))
    if t > T["bar"] - 0.2:
        ps = blend(ps, GESTOS["explica"], ramp(t, T["bar"] - 0.2, 0.25))
        ps = dict(ps, re=ps["re"] + 18 * math.sin(t * 6))
    if t > T["cara"] - 0.2:
        ps = blend(ps, GESTOS["encoge"], ramp(t, T["cara"] - 0.2, 0.25))
    bob = 0
    if final:
        k = ramp(t, T["mej"] - 0.2, 0.3)
        ps = blend(ps, GESTOS["carga"], k)
        ps = dict(ps, re=ps["re"] + 22 * math.sin(t * 16) * k)   # rasguea
        bob = -abs(math.sin((t - T["mej"]) * 5)) * 14 * k
    ps = dict(ps, head=ps["head"] + 4 * math.sin(t * 3))
    hip = GROUND - 0.43 * s + bob
    p.ellipse(x - 90, GROUND - 8, x + 90, GROUND + 14, fill=(0, 0, 0, 60))
    expr = "feliz" if (final or (T["bar"] < t < T["cara"])) else ("preocupa" if T["cara"] < t < T["mej"] else "neutral")
    J = personaje(p, "vos", x, hip, s, ps, 1, ctx.mouth(t), blink_at(t, 3), expr,
                  holding=("crema" if t > T["mej"] - 0.1 else None), t=t)

    # ---- notas musicales sobre la cabeza
    if T["mus"] - 0.2 < t < T["folk"] + 0.4:
        fade = 1 - ramp(t, T["folk"], 0.4)
        hx, hy = J["head"]
        for i in range(4):
            u = ((t - T["mus"]) * 0.7 + i / 4) % 1
            col = (YEL, PINK, WHITE, GREEN)[i]
            note(p, hx + 60 + 140 * u + 25 * math.sin(t * 4 + i), hy - 60 - 260 * u, (0.8 + 0.3 * (i % 2)) * fade * (1 - u * 0.3), col)

    # ---- tarjetas
    kq = pop(t, T["pre"] - 0.1, 0.35) * (1 - ramp(t, T["folk"] - 0.25, 0.25))
    if kq > 0:
        def q(tp, w, h):
            tp.circle(70, h / 2, 42, fill=PINK)
            tp.text(70, h / 2, "?", "arialblack", 56, WHITE)
            tp.text(130, h / 2 - 26, "¿Qué música", "arialblack", 44, NAVY, anchor="lm")
            tp.text(130, h / 2 + 28, "querés tocar?", "arialblack", 44, NAVY, anchor="lm")
        card(img, 560, 560 + 10 * math.sin(t * 2), 560, 170, -3 + 2 * math.sin(t * 2.5), kq, q)

    tipos = (("folk", "Folklore", "clásica", "CRIOLLA", "nylon", "criolla", "nyl"),
             ("pop", "Pop", "fogón", "ACÚSTICA", "metal", "acustica", "met"),
             ("rock", "Rock", "blues", "ELÉCTRICA", "+ ampli", "electrica", "amp"))
    out = 1 - ramp(t, T["gua"] - 0.25, 0.25)
    for j, (key, g1, g2, name, sub, kind, kw) in enumerate(tipos):
        k = pop(t, T[key] - 0.1, 0.4) * out
        if k <= 0:
            continue
        act = ramp(t, T[key], 0.2) * (1 - ramp(t, T[tipos[j + 1][0]] - 0.1, 0.25)) if j < 2 else ramp(t, T[key], 0.2)
        ks = ramp(t, T[kw] - 0.1, 0.25)

        def tc(tp, w, h, g1=g1, g2=g2, name=name, sub=sub, kind=kind, ks=ks, j=j):
            tp.text(w / 2, 34, g1, "arialblack", 30, NAVY)
            tp.text(w / 2, 70, g2, "arialblack", 30, NAVY)
            if kind == "electrica":
                guitar(tp, w / 2 - 20, 262, 0.32, 8 + 4 * math.sin(t * 3), kind)
                amp(tp, w / 2 + 62, 280, 0.55)
            else:
                guitar(tp, w / 2, 262, 0.33, 4 * math.sin(t * 3 + j), kind)
            tp.text(w / 2, 338, name, "arialblack", 34, PINK)
            if ks > 0:
                tp.text(w / 2, 372, sub, "arialblack", 26 * (0.6 + 0.4 * ks), NAVY)
        card(img, 188 + 352 * j, 560 + 10 * math.sin(t * 2 + j), 230, 400, (-3, 2, -2)[j], k * (1 + 0.08 * act), tc,
             shadow_col=PINK if act > 0.5 else NAVY)

    kp = pop(t, T["plata"] - 0.1, 0.35) * (1 - ramp(t, T["bar"] - 0.25, 0.25))
    if kp > 0:
        def pl(tp, w, h):
            tp.circle(72, h / 2, 46, fill=GREEN)
            tp.text(72, h / 2, "$", "arialblack", 60, WHITE)
            tp.text(140, h / 2, "Guardá plata", "arialblack", 46, NAVY, anchor="lm")
        card(img, 430, 470 + 10 * math.sin(t * 2.2), 480, 140, -4, kp, pl)
    kl = pop(t, T["lut"] - 0.1, 0.35) * (1 - ramp(t, T["bar"] - 0.25, 0.25))
    if kl > 0:
        def lu(tp, w, h):
            tp.circle(78, h / 2, 50, fill=YEL)
            wrench(tp, 78, h / 2, 0.75, -40 + 25 * math.sin(t * 7), NAVY)
            tp.text(150, h / 2 - 26, "Ajuste de", "arialblack", 40, NAVY, anchor="lm")
            tp.text(150, h / 2 + 26, "un luthier", "arialblack", 46, PINK, anchor="lm")
        card(img, 650, 720 + 10 * math.sin(t * 2.6), 480, 170, 4, kl, lu)

    outc = 1 - ramp(t, T["mej"] - 0.3, 0.25)
    for j, (key, l1, l2, ok) in enumerate((("bar", "Barata", "bien ajustada", True), ("cara", "Cara", "mal ajustada", False))):
        k = pop(t, T[key] - 0.1, 0.35) * outc
        if k <= 0:
            continue
        kc = pop(t, T[key] + 0.35, 0.3)

        def cmp_(tp, w, h, l1=l1, l2=l2, ok=ok, kc=kc):
            tp.text(40, h / 2 - 28, l1, "arialblack", 46, NAVY, anchor="lm")
            tp.text(40, h / 2 + 28, l2, "arialblack", 40, GREEN if ok else RED, anchor="lm")
            if kc > 0:
                check(tp, w - 85, h / 2, 50 * kc, ok)
        card(img, 560, 470 + 260 * j + 8 * math.sin(t * 2 + j), 600, 170, (-3, 3)[j], k, cmp_,
             shadow_col=GREEN if ok else RED)

    kf = pop(t, T["mej"] - 0.05, 0.4)
    if kf > 0:
        def fin(tp, w, h):
            tp.text(w / 2, 50, "LA MEJOR PRIMERA GUITARRA", "arialblack", 34, NAVY)
            tp.text(w / 2, 118, "la que te dan ganas", "arialblack", 44, PINK)
            tp.text(w / 2, 176, "de agarrar todos los días", "arialblack", 38, NAVY)
        card(img, 545, 500 + 8 * math.sin(t * 3), 640, 225, -2, kf, fin, shadow_col=PINK)
        for i in range(5):
            kh = pop(t, T["ganas"] + i * 0.15, 0.35)
            if kh > 0:
                u = ((t - T["ganas"]) * 0.35 + i / 5) % 1
                heart(p, (900, 990, 820, 1010, 760)[i], 1250 - 520 * u, 34 * kh * (1 - 0.4 * u),
                      (PINK, RED, YEL, PINK, WHITE)[i])

    z = 1.0 + 0.03 * smooth(ramp(t, 0, 4)) + 0.01 * math.sin(t * 0.6)
    return img, (z, 540, 960)


def audio(ctx):
    T = ctx.T
    d = ctx.dur
    bpm = 96
    beat = 60 / bpm
    # arpegio de guitarra punteada (sol, re, mi menor, do)
    notas = []
    for ch in (("G3", "B3", "D4", "G4"), ("D3", "A3", "D4", "F#4"), ("E3", "B3", "E4", "G4"), ("C3", "G3", "C4", "E4")):
        notas += [hz(n) for n in ch] + [hz(ch[2]), hz(ch[1]), hz(ch[3]), hz(ch[2])]
    mus = seq(notas, d, beat / 2, lambda f: pluck(f, 0.9), vol=0.12)
    mus = mus + drums(d, bpm, "k...s...k.k.s...", vol=0.05)
    ev = [(0.0, sfx("whoosh"), 0.25), (T["pre"] - 0.1, sfx("pop"), 0.45)]
    for key in ("folk", "pop", "rock"):
        ev.append((T[key] - 0.1, sfx("pop"), 0.5))
    ev += [(T["gua"] - 0.3, sfx("whoosh", 0.6), 0.3), (T["plata"], sfx("ding"), 0.35), (T["lut"] - 0.1, sfx("pop"), 0.45),
           (T["bar"] + 0.35, sfx("ding"), 0.35), (T["cara"] + 0.35, sfx("buzz"), 0.25),
           (T["mej"] - 0.3, sfx("whoosh", 0.6), 0.3), (T["mej"], sfx("chime"), 0.35)]
    for i in range(5):
        ev.append((T["ganas"] + i * 0.15, sfx("pop"), 0.2))
    return mus, ev
