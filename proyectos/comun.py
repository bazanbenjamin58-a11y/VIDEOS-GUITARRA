"""Base común de la serie de guitarra: fondos de Higgsfield, personaje "vos", tarjetas y música.

Cada video define un SPEC con:
  fondos:  [(momento, n_fondo), ...]           momento = None (inicio) o palabra
  poses:   [(momento, gesto), ...]             gestos de GESTOS ("explica", "encoge", ...)
  toca:    [(desde, hasta, tipo_guitarra)]     el personaje sostiene y rasguea
  caras:   [(desde, hasta, expresión)]
  gira:    [(momento, facing)]                 1 = mira a la derecha, -1 = a la izquierda
  cards:   [dict(a=, b=, x=, y=, w=, h=, ang=, lines=[(texto, tamaño, color)], icon=(...), shadow=, sfx=)]
Un momento es una palabra del guion ("cejilla"), o (palabra, n) para su aparición n, o (palabra, n, "exact").
"""
import math, glob, os, sys
from PIL import Image
from palitos import *
from personajes import personaje, guitar, NAVY

FONDOS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fondos", "")
PINK = (255, 0, 110)
GREEN = (6, 190, 140)
RED = (230, 57, 70)
YEL = (255, 214, 10)
WHITE = (255, 255, 255)
GROUND = 1430
SUB = dict(font="arialblack", size=74, col=(255, 255, 255), hi=(255, 214, 10), stroke=9, stroke_col=NAVY, y=1610,
           maxw=900, upper=True, pop=0.08, shadow=NAVY, maxwords=4)


def fondo(n):
    im = Image.open(glob.glob(FONDOS + f"fondo_{n:02d}_*.jpg")[0]).convert("RGB").resize((W * SS, H * SS), Image.LANCZOS)
    sh = Image.new("L", (1, H * SS))
    for y in range(H * SS):
        k = clamp((y / (H * SS) - 0.62) / 0.3)
        sh.putpixel((0, y), int(150 * smooth(k)))
    sh = sh.resize((W * SS, H * SS))
    return Image.composite(Image.new("RGB", im.size, (12, 8, 30)), im, sh)


def T(ctx, spec):
    """momento (segundos) de una palabra del guion"""
    if spec is None:
        return 0.0
    if isinstance(spec, (int, float)):
        return float(spec)
    if isinstance(spec, str):
        return ctx.wt(spec)
    word, k = spec[0], spec[1]
    return ctx.wt(word, k, exact=("exact" in spec[2:]))


def setup(ctx, SPEC):
    ctx.SPEC = SPEC
    ctx.fondos = [(T(ctx, a), fondo(n)) for a, n in SPEC["fondos"]]
    ctx.poses = [(T(ctx, a), g) for a, g in SPEC.get("poses", [])]
    ctx.toca = [(T(ctx, a), T(ctx, b) if b else 1e9, kind) for a, b, kind in SPEC.get("toca", [])]
    ctx.caras = [(T(ctx, a), T(ctx, b) if b else 1e9, e) for a, b, e in SPEC.get("caras", [])]
    ctx.gira = [(T(ctx, a), f) for a, f in SPEC.get("gira", [])]
    ctx.cards = []
    for c in SPEC.get("cards", []):
        c = dict(c)
        c["ta"] = T(ctx, c["a"])
        c["tb"] = T(ctx, c["b"]) if c.get("b") else None
        c["ti"] = T(ctx, c["i"]) if c.get("i") else c["ta"] + 0.35
        ctx.cards.append(c)


# ---------------------------------------------------------------- íconos
def heart(p, x, y, r, col=PINK):
    p.circle(x - r * 0.5, y, r * 0.56, fill=col)
    p.circle(x + r * 0.5, y, r * 0.56, fill=col)
    p.poly([(x - r * 1.04, y + r * 0.16), (x + r * 1.04, y + r * 0.16), (x, y + r * 1.25)], fill=col)


def check(p, x, y, r, ok):
    p.circle(x, y, r, fill=GREEN if ok else RED)
    if ok:
        p.line([(x - r * 0.45, y + r * 0.02), (x - r * 0.1, y + r * 0.38), (x + r * 0.5, y - r * 0.38)], r * 0.22, WHITE)
    else:
        p.line([(x - r * 0.4, y - r * 0.4), (x + r * 0.4, y + r * 0.4)], r * 0.22, WHITE)
        p.line([(x - r * 0.4, y + r * 0.4), (x + r * 0.4, y - r * 0.4)], r * 0.22, WHITE)


def clock(p, x, y, r, t, col=NAVY):
    p.circle(x, y, r, fill=WHITE, outline=col, w=r * 0.14)
    a = t * 3
    p.line([(x, y), (x + r * 0.6 * math.sin(a), y - r * 0.6 * math.cos(a))], r * 0.12, col)
    p.line([(x, y), (x + r * 0.42 * math.sin(a / 12), y - r * 0.42 * math.cos(a / 12))], r * 0.14, col)


def moon(p, x, y, r, bg=WHITE):
    p.circle(x, y, r, fill=(70, 60, 160))
    p.circle(x, y, r * 0.62, fill=(255, 236, 170))
    p.circle(x + r * 0.32, y - r * 0.22, r * 0.55, fill=(70, 60, 160))


def tuner(p, x, y, r, val):
    """afinador: val -1 (bajo) .. 0 (afinado) .. 1 (alto)"""
    p.circle(x, y, r, fill=(40, 40, 50))
    col = GREEN if abs(val) < 0.15 else RED
    a = math.radians(-90 + 60 * clamp(val, -1, 1))
    p.line([(x, y + r * 0.35), (x + r * 0.8 * math.cos(a), y + r * 0.35 + r * 0.8 * math.sin(a))], r * 0.1, col)
    p.circle(x, y + r * 0.35, r * 0.12, fill=col)


def calendar(p, x, y, r, col=PINK):
    p.rect(x - r * 0.8, y - r * 0.7, x + r * 0.8, y + r * 0.8, fill=WHITE, outline=NAVY, w=r * 0.1, r=r * 0.15)
    p.rect(x - r * 0.8, y - r * 0.7, x + r * 0.8, y - r * 0.3, fill=col, r=r * 0.1)
    for i in range(3):
        for j in range(2):
            p.circle(x - r * 0.45 + i * r * 0.45, y + j * r * 0.4, r * 0.09, fill=NAVY)


def repeat(p, x, y, r, t):
    p.circle(x, y, r, fill=(90, 120, 255))
    a0 = math.degrees(t * 2.5)
    p.arc(x, y, r * 0.55, a0, a0 + 280, r * 0.14, WHITE)
    a = math.radians(a0 + 280)
    hx, hy = x + r * 0.55 * math.cos(a), y + r * 0.55 * math.sin(a)
    p.circle(hx, hy, r * 0.13, fill=WHITE)


def icon(tp, kind, x, y, r, t, k=1.0):
    if k <= 0:
        return
    r *= k
    name = kind[0]
    if name == "check":
        check(tp, x, y, r, kind[1])
    elif name == "txt":
        tp.circle(x, y, r, fill=kind[2] if len(kind) > 2 else PINK)
        tp.text(x, y, kind[1], "arialblack", r * (1.25 if len(kind[1]) == 1 else 0.8), WHITE)
    elif name == "guitar":
        tp.circle(x, y, r, fill=(255, 236, 200))
        guitar(tp, x, y + r * 0.35, r / 300, 30, kind[1])
    elif name == "clock":
        clock(tp, x, y, r, t)
    elif name == "moon":
        moon(tp, x, y, r)
    elif name == "tuner":
        tuner(tp, x, y, r, kind[1](t) if callable(kind[1]) else kind[1])
    elif name == "cal":
        calendar(tp, x, y, r)
    elif name == "repeat":
        repeat(tp, x, y, r, t)
    elif name == "heart":
        tp.circle(x, y, r, fill=(255, 220, 230))
        heart(tp, x, y - r * 0.15, r * 0.6)


def card_tile(img, cx, cy, w, h, ang, sc, draw_fn, shadow_col=NAVY):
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


def draw_cards(ctx, t, img):
    for j, c in enumerate(ctx.cards):
        k = pop(t, c["ta"] - 0.1, 0.35)
        if c["tb"] is not None:
            k *= 1 - ramp(t, c["tb"] - 0.25, 0.25)
        if k <= 0:
            continue
        ki = pop(t, c["ti"], 0.3)

        def fn(tp, w, h, c=c, ki=ki):
            if c.get("draw"):
                c["draw"](tp, w, h, t, ki)
                return
            ic = c.get("icon")
            right = c.get("icon_right", False)
            x0 = 40 if (not ic or right) else 140
            lines = c.get("lines", [])
            tot = sum(sz * 1.22 for _, sz, _ in lines)
            y = h / 2 - tot / 2
            for txt, sz, col in lines:
                y += sz * 0.61
                if ic or c.get("left"):
                    tp.text(x0, y, txt, "arialblack", sz, col, anchor="lm")
                else:
                    tp.text(w / 2, y, txt, "arialblack", sz, col)
                y += sz * 0.61
            if ic:
                icon(tp, ic, (w - 80) if right else 72, h / 2, c.get("r", 48), t, ki if c.get("i") or right else 1.0)
        card_tile(img, c["x"] + 8 * math.sin(t * 2 + j), c["y"] + 10 * math.sin(t * 2.4 + j), c["w"], c["h"],
                  c.get("ang", 0), k, fn, shadow_col=c.get("shadow", NAVY))


# ---------------------------------------------------------------- cuadro base
def base(ctx, t, entra=True):
    """fondo + personaje; devuelve (img, pen, joints)"""
    fs = ctx.fondos
    i = 0
    for n in range(len(fs)):
        if t >= fs[n][0] - 0.3:
            i = n
    img = fs[i][1].copy()
    if i > 0:
        k = ramp(t, fs[i][0] - 0.3, 0.4)
        if k < 1:
            img = Image.blend(fs[i - 1][1], fs[i][1], k)
    p = Pen(img)
    s = 560
    x = lerp(-200, 250, elastic(clamp(t / 0.7))) if entra else 250
    facing = 1
    for tf, f in ctx.gira:
        if t >= tf:
            facing = f
    ps = GESTOS["saluda"]
    first = ctx.poses[0][0] if ctx.poses else 1e9
    if t < first - 0.2:
        ps = dict(ps, re=25 + 30 * math.sin(t * 14))
    for tp_, g in ctx.poses:
        if t > tp_ - 0.2:
            ps = blend(ps, GESTOS[g], ramp(t, tp_ - 0.2, 0.25))
            if g == "explica":
                ps = dict(ps, re=ps["re"] + 18 * math.sin(t * 6))
    holding = None
    bob = 0
    for a, b, kind in ctx.toca:
        if a - 0.2 < t < b:
            k = ramp(t, a - 0.2, 0.3) * (1 - ramp(t, b - 0.3, 0.3))
            ps = blend(ps, GESTOS["carga"], k)
            ps = dict(ps, re=ps["re"] + 22 * math.sin(t * 16) * k)
            bob = -abs(math.sin((t - a) * 5)) * 12 * k
            if k > 0.5:
                holding = kind
    expr = "neutral"
    for a, b, e in ctx.caras:
        if a <= t < b:
            expr = e
    ps = dict(ps, head=ps["head"] + 4 * math.sin(t * 3))
    hip = GROUND - 0.43 * s + bob
    p.ellipse(x - 90, GROUND - 8, x + 90, GROUND + 14, fill=(0, 0, 0, 60))
    J = personaje(p, "vos", x, hip, s, ps, facing, ctx.mouth(t), blink_at(t, 3), expr, holding=holding, t=t)
    return img, p, J


def camera(t):
    return (1.0 + 0.03 * smooth(ramp(t, 0, 4)) + 0.01 * math.sin(t * 0.6), 540, 960)


def audio(ctx, extra=()):
    d = ctx.dur
    bpm = 96
    beat = 60 / bpm
    notas = []
    for ch in (("G3", "B3", "D4", "G4"), ("D3", "A3", "D4", "F#4"), ("E3", "B3", "E4", "G4"), ("C3", "G3", "C4", "E4")):
        notas += [hz(n) for n in ch] + [hz(ch[2]), hz(ch[1]), hz(ch[3]), hz(ch[2])]
    mus = seq(notas, d, beat / 2, lambda f: pluck(f, 0.9), vol=0.12)
    mus = mus + drums(d, bpm, "k...s...k.k.s...", vol=0.05)
    ev = [(0.0, sfx("whoosh"), 0.25)]
    for tf, _ in ctx.fondos[1:]:
        ev.append((tf - 0.3, sfx("whoosh", 0.6), 0.3))
    for c in ctx.cards:
        ev.append((c["ta"] - 0.1, sfx("pop"), 0.45))
        if c.get("sfx"):
            ev.append((c["ti"], sfx(c["sfx"]), 0.3))
    if ctx.cards:
        ev.append((ctx.cards[-1]["ta"], sfx("chime"), 0.3))
    ev += list(extra)
    return mus, ev
