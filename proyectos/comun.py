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
# estética por video (SPEC["tema"]): colores de tarjeta, tinta y estilo (blanca, cuaderno, pizarra, neon)
TEMA = dict(card=WHITE, borde=NAVY, tinta=NAVY, estilo="blanca", acento=PINK)
SUB = dict(font="arialblack", size=74, col=(255, 255, 255), hi=(255, 214, 10), stroke=9, stroke_col=NAVY, y=1610,
           maxw=900, upper=True, pop=0.08, shadow=NAVY, maxwords=4)


F3D = range(78, 1000)  # fondos 3D (herramientas/fondos3d.py): se muestran nítidos


def fondo(n):
    im = Image.open(glob.glob(FONDOS + f"fondo_{n:02d}_*.jpg")[0]).convert("RGB").resize((W * SS, H * SS), Image.LANCZOS)
    sh = Image.new("L", (1, H * SS))
    for y in range(H * SS):
        k = clamp((y / (H * SS) - 0.62) / 0.3)
        sh.putpixel((0, y), int((95 if n in F3D else 150) * smooth(k)))
    sh = sh.resize((W * SS, H * SS))
    return Image.composite(Image.new("RGB", im.size, (12, 8, 30)), im, sh)


# ---------------------------------------------------------------- acabado (más definición y volumen)
def fondo_profundo(im, n=0):
    """fondo apenas desenfocado y con más contraste, para que el personaje y las tarjetas resalten"""
    from PIL import ImageFilter, ImageEnhance
    im = im.filter(ImageFilter.GaussianBlur(0.9 if n in F3D else 3.2))
    im = ImageEnhance.Contrast(im).enhance(1.08)
    return ImageEnhance.Color(im).enhance(1.1)


def volumen(capa, luz=(-1, -1)):
    """sombreado de volumen sobre una capa RGBA (personaje): borde iluminado arriba-izquierda,
    sombra suave abajo-derecha y oclusión en los contornos"""
    from PIL import ImageFilter, ImageChops
    bb = capa.getbbox()
    if not bb:
        return capa
    pad = 40
    bb = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(capa.width, bb[2] + pad), min(capa.height, bb[3] + pad))
    c = capa.crop(bb)
    a = np.asarray(c.split()[-1], np.float32) / 255
    def corrida(dx, dy, r):
        m = Image.fromarray((a * 255).astype(np.uint8)).transform(c.size, Image.AFFINE, (1, 0, -dx, 0, 1, -dy))
        return np.asarray(m.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    d = 14
    sombra = np.clip(a - corrida(-luz[0] * d, -luz[1] * d, 7), 0, 1)       # lado opuesto a la luz
    brillo = np.clip(a - corrida(luz[0] * d * 0.6, luz[1] * d * 0.6, 5), 0, 1)
    ocl = np.clip(a - np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7)),
                                 np.float32) / 255, 0, 1)
    rgb = np.asarray(c.convert("RGB"), np.float32)
    k = 1 - 0.5 * sombra[..., None] - 0.22 * ocl[..., None]
    rgb = rgb * k + (255 - rgb) * 0.45 * brillo[..., None]
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    out.putalpha(c.split()[-1])
    capa.paste(out, bb)
    return capa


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
    TEMA.update(SPEC.get("tema", {}))
    TEMA["acabado"] = SPEC.get("acabado", False)
    ya = dict(getattr(ctx, "guardados", {}))  # fondos 3D que rapido.py ya tiene separados en capas
    for _, n in SPEC["fondos"]:
        if n not in ya:
            ya[n] = fondo(n)
            if SPEC.get("acabado"):
                ya[n] = fondo_profundo(ya[n], n)
            if SPEC.get("vivo"):  # fondo un 7 % más grande, para que se pueda mover
                ya[n] = ya[n].resize((int(W * SS * 1.07), int(H * SS * 1.07)), Image.BICUBIC)
    ctx.fondos = [(T(ctx, a), ya[n]) for a, n in SPEC["fondos"]]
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


def fondo_tarjeta(tp, w, h):
    est, fill, bor = TEMA["estilo"], TEMA["card"] + (255,), TEMA["borde"]
    if est == "neon":
        tp.rect(-8, -8, w + 8, h + 8, outline=bor + (90,), w=12, r=40)
        tp.rect(0, 0, w, h, fill=fill, outline=bor, w=6, r=34)
        tp.rect(10, 10, w - 10, h - 10, outline=mix(fill, bor, 0.47), w=2, r=26)
    elif est == "cuaderno":
        tp.rect(0, 0, w, h, fill=fill, outline=bor, w=6, r=20)
        y = 52
        while y < h - 14:
            tp.line([(8, y), (w - 8, y)], 2, (150, 185, 230))
            y += 46
        tp.line([(30, 6), (30, h - 6)], 3, (225, 90, 90))
        for yy in (h * 0.25, h * 0.5, h * 0.75):
            tp.circle(15, yy, 6, fill=(205, 190, 160))
    elif est == "pizarra":
        tp.rect(0, 0, w, h, fill=bor + (255,), r=20)
        tp.rect(14, 14, w - 14, h - 14, fill=fill, r=10)
        tp.rect(14, 14, w - 14, h - 14, outline=mix(fill, (0, 0, 0), 0.28), w=4, r=10)  # colores llenos: uno transparente deja ver el fondo
    elif est == "pergamino":
        tp.rect(0, 0, w, h, fill=fill, outline=bor, w=5, r=12)
        tp.rect(12, 12, w - 12, h - 12, outline=mix(fill, bor, 0.55), w=2, r=6)
    else:
        tp.rect(0, 0, w, h, fill=fill, outline=bor, w=6, r=34)


def card_tile(img, cx, cy, w, h, ang, sc, draw_fn, shadow_col=NAVY, hechas=None, clave=None):
    """hechas: diccionario del video donde quedan la tarjeta vacía y, si trae clave, la tarjeta terminada (las de texto no cambian)"""
    if sc <= 0.01:
        return
    sc *= 1.25
    pad = 30
    hechas = {} if hechas is None else hechas
    tile = hechas.get(clave) if clave else None
    if tile is None:
        base = hechas.get((w, h, shadow_col))
        if base is None:
            base = hechas[(w, h, shadow_col)] = Image.new("RGBA", (int((w + pad * 2) * SS), int((h + pad * 2) * SS)), (0, 0, 0, 0))
            tp = Pen(base, SS, ox=pad, oy=pad)
            tp.rect(10, 14, w + 10, h + 14, fill=shadow_col + (255,), r=34)
            fondo_tarjeta(tp, w, h)
        tile = base.copy()
        draw_fn(Pen(tile, SS, ox=pad, oy=pad), w, h)
    if isinstance(img, tuple):  # cuadro rápido (rapido.py): se pega ya ubicada por la cámara
        import rapido
        im, (z, vx, vy), kr = img
        if clave and clave not in hechas:
            tile = hechas[clave] = rapido.sombreado(np.asarray(tile.convert("RGBa")), SS)
        rapido.pega(im, tile, (cx - vx) * z, (cy - vy) * z, sc * z, ang, kr)
        return
    if TEMA.get("acabado"):
        tile = volumen(tile)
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
        fija = not c.get("draw") and (c.get("icon") or ("txt",))[0] in ("txt", "check") and isinstance(img, tuple)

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
                col = TEMA["tinta"] if col == NAVY else col
                y += sz * 0.61
                if ic or c.get("left"):
                    tp.text(x0, y, txt, "arialblack", sz, col, anchor="lm")
                else:
                    tp.text(w / 2, y, txt, "arialblack", sz, col)
                y += sz * 0.61
            if ic:
                icon(tp, ic, (w - 80) if right else 72, h / 2, c.get("r", 48), t, ki if c.get("i") or right else 1.0)
        card_tile(img, c["x"] + 8 * math.sin(t * 2 + j), c["y"] + 10 * math.sin(t * 2.4 + j), c["w"], c["h"],
                  c.get("ang", 0), k, fn, shadow_col=TEMA["acento"] if c.get("shadow") == "acento" else c.get("shadow", NAVY),
                  hechas=ctx.__dict__.setdefault("hechas", {}), clave=("fija", j, round(ki, 4)) if fija else None)


# ---------------------------------------------------------------- fondo vivo (desde el #110)
def encuadre(ctx, im, t):
    """recorte que se desplaza despacio; da una vuelta entera en el video, así el loop empalma"""
    w, h = W * SS, H * SS
    if im.width == w:
        return im.copy()
    a = 2 * math.pi * t / ctx.dur
    mx, my = im.width - w, im.height - h
    x, y = int(mx * (0.5 + 0.48 * math.sin(a))), int(my * (0.5 + 0.3 * math.sin(a * 2)))
    return im.crop((x, y, x + w, y + h))


def transicion(tipo, a, b, k):
    k = smooth(k)
    if tipo == "fundido":
        return Image.blend(a, b, k)
    m = Image.new("L", a.size, 0)
    d = ImageDraw.Draw(m)
    w, h = a.size
    if tipo == "circulo":
        r = k * math.hypot(w, h) * 0.62
        d.ellipse((w / 2 - r, h * 0.5 - r, w / 2 + r, h * 0.5 + r), fill=255)
    elif tipo == "persiana":
        for i in range(9):
            y = i * h / 9
            d.rectangle((0, y, w, y + k * h / 9 + 1), fill=255)
    else:  # barrido en diagonal
        x = -h * 0.25 + k * (w + h * 0.25)
        d.polygon([(0, 0), (x + h * 0.25, 0), (x, h), (0, h)], fill=255)
    a.paste(b, (0, 0), m)
    return a


def ambiente(p, tipo, t):
    """partículas suaves detrás del personaje"""
    for i in range(16):
        r1, r2, r3 = (i * 0.618) % 1, (i * 0.377 + 0.2) % 1, (i * 0.739 + 0.5) % 1
        u = (r2 + t * (0.05 + 0.05 * r3)) % 1
        x = 1080 * r1 + 40 * math.sin(t * (0.8 + r3) + i)
        a = int(190 * math.sin(math.pi * u))
        if tipo == "hojas":
            y, s, q = 1500 * u, 9 + 8 * r3, t * 2 + i
            c = ((250, 190, 80), (240, 130, 70), (150, 200, 90))[i % 3]
            p.poly([(x + s * 1.6 * math.cos(q), y + s * 1.6 * math.sin(q)), (x - s * 0.6 * math.sin(q), y + s * 0.6 * math.cos(q)),
                    (x - s * 1.6 * math.cos(q), y - s * 1.6 * math.sin(q)), (x + s * 0.6 * math.sin(q), y - s * 0.6 * math.cos(q))], fill=c + (a,))
        elif tipo == "notas":
            if i % 2:
                continue
            y, s = 1400 * (1 - u), 13 + 7 * r3
            c = (255, 255, 255, a)
            p.circle(x, y, s, fill=c)
            p.line([(x + s * 0.8, y), (x + s * 0.8, y - s * 3.6), (x + s * 2.3, y - s * 2.6)], s * 0.45, c)
        else:  # luces
            y, s = 1450 * (1 - u), 4 + 7 * r3
            p.circle(x, y, s * 2.2, fill=(255, 210, 130, a // 4))
            p.circle(x, y, s, fill=(255, 232, 170, a))


# ---------------------------------------------------------------- cuadro base
def base(ctx, t, entra=True):
    """fondo + personaje; devuelve (img, pen, joints)"""
    fs = ctx.fondos
    i = 0
    for n in range(len(fs)):
        if t >= fs[n][0] - 0.3:
            i = n
    img = encuadre(ctx, fs[i][1], t)
    if i > 0:
        k = ramp(t, fs[i][0] - 0.3, 0.4)
        if k < 1:
            img = transicion(ctx.SPEC.get("transicion", "fundido"), encuadre(ctx, fs[i - 1][1], t), img, k)
    p = Pen(img)
    if ctx.SPEC.get("ambiente"):
        ambiente(p, ctx.SPEC["ambiente"], t)
    s = 560
    x = lerp(-200, 250, elastic(clamp(t / 0.7))) if entra else ctx.SPEC.get("pos_x", 250)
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
    if ctx.SPEC.get("acabado"):
        from PIL import ImageFilter
        som = Image.new("L", img.size, 0)
        Pen(som).ellipse(x - 120, GROUND - 14, x + 120, GROUND + 22, fill=140)
        som = som.filter(ImageFilter.GaussianBlur(18))
        img.paste(Image.new("RGB", img.size, (10, 6, 20)), (0, 0), som)
        capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
        esp = ctx.SPEC.get("espejo")  # personaje a la derecha: se dibuja igual y se espeja entero
        J = personaje(Pen(capa), "vos", W - x if esp else x, hip, s, ps, facing, ctx.mouth(t), blink_at(t, 3), expr, holding=holding, t=t)
        if esp:
            capa = capa.transpose(Image.FLIP_LEFT_RIGHT)
        capa = volumen(capa)
        img.paste(capa, (0, 0), capa)
        return img, p, J
    p.ellipse(x - 90, GROUND - 8, x + 90, GROUND + 14, fill=(0, 0, 0, 60))
    J = personaje(p, "vos", x, hip, s, ps, facing, ctx.mouth(t), blink_at(t, 3), expr, holding=holding, t=t)
    return img, p, J


def camera(t):
    return (1.0 + 0.03 * smooth(ramp(t, 0, 4)) + 0.01 * math.sin(t * 0.6), 540, 960)


# ---------------------------------------------------------------- música (SPEC["musica"])
def musica_pop(d):
    bpm = 96
    beat = 60 / bpm
    notas = []
    for ch in (("G3", "B3", "D4", "G4"), ("D3", "A3", "D4", "F#4"), ("E3", "B3", "E4", "G4"), ("C3", "G3", "C4", "E4")):
        notas += [hz(n) for n in ch] + [hz(ch[2]), hz(ch[1]), hz(ch[3]), hz(ch[2])]
    mus = seq(notas, d, beat / 2, lambda f: pluck(f, 0.9), vol=0.12)
    return mus + drums(d, bpm, "k...s...k.k.s...", vol=0.05)


def _norm_vol(x, vol):
    return x / (np.abs(x).max() + 1e-6) * vol


def musica_rock(d):
    """power chords distorsionados en corcheas, 132 bpm, E5-C5-D5-A5"""
    bpm = 132
    st = 60 / bpm / 2
    def chug(root, largo):
        f = hz(root)
        L = st * (1.9 if largo else 0.9)
        x = sum(tone(f * m, L, "saw") for m in (1, 1.4983, 2)) * 0.5
        x += tone(f / 2, L, "square") * 0.25
        x = np.tanh(x * 4).astype(np.float32) * adsr(len(x), 0.003, 0.03)
        return fft_filter(x, 70, 3200)
    out = np.zeros(int(round(d * SR)), np.float32)
    prog = ["E2", "C3", "D3", "A2"]
    i, t = 0, 0.0
    while t < d:
        root = prog[(i // 8) % 4]
        largo = i % 8 in (0, 6)
        x = chug(root, largo)[:len(out) - int(t * SR)]
        out[int(t * SR):int(t * SR) + len(x)] += x
        i += 2 if largo else 1
        t += st * (2 if largo else 1)
    gt = _norm_vol(out, 0.06)
    bat = drums(d, bpm, "k.h.s.h.kkh.s.h.", vol=0.07)
    return gt + bat


def musica_blues(d):
    """shuffle en La, 88 bpm: bajo boogie + acordes de séptima + batería en tresillos"""
    bpm = 88
    beat = 60 / bpm
    trip = beat / 3
    bars = ["A", "D", "A", "A", "D", "D", "A", "A", "E", "D", "A", "E"]
    boog = [0, 4, 7, 9, 10, 9, 7, 4]
    base = dict(A=hz("A2"), D=hz("D2") * 1.0, E=hz("E2"))
    notas = []
    for b in bars:
        for j, semi in enumerate(boog):
            f = base[b] * 2 ** (semi / 12)
            notas += [f, None] if j % 2 == 0 else [f]
    bajo = seq(notas, d, trip, lambda f: pluck(f, 0.5), vol=0.10)
    out = np.zeros(int(round(d * SR)), np.float32)
    for k in range(int(d / beat) + 1):
        if k % 2 == 1:
            b = bars[(k // 4) % 12]
            r = base[b] * 2
            s = int(k * beat * SR)
            x = sum(pluck(r * 2 ** (m / 12), 0.35, seed=m) for m in (4, 10, 12, 16))
            x = x[:max(0, len(out) - s)]
            out[s:s + len(x)] += x
    stabs = _norm_vol(out, 0.05)
    bat = drums(d, bpm * 1.5, "k.hs.hk.hs.h", vol=0.06)
    return bajo + stabs + bat


def musica_lofi(d):
    """lo-fi tranquilo, 74 bpm: acordes de séptima suaves, melodía de piano eléctrico y crujido de vinilo"""
    bpm = 74
    beat = 60 / bpm
    ch = [chord("F3", "A3", "C4", "E4"), chord("E3", "G3", "B3", "D4"), chord("D3", "F3", "A3", "C4"),
          chord("C3", "E3", "G3", "B3")]
    acordes = pad(ch, d, "sine", vol=0.07, bar=beat * 4, cutoff=1400)
    mel = [hz("A4"), None, hz("C5"), None, None, hz("G4"), None, None, hz("E4"), None, hz("G4"), None, None, None,
           hz("D4"), None]
    rhodes = seq(mel, d, beat / 2, lambda f: tone(f, 1.2, "sine", decay=0.45) + tone(f * 2, 1.2, "sine", decay=0.2) * 0.3,
                 vol=0.06)
    bat = fft_filter(drums(d, bpm, "k...s..kk...s...", vol=0.07), None, 5000)
    rng = np.random.default_rng(7)
    crack = np.zeros(int(round(d * SR)), np.float32)
    pos = rng.integers(0, len(crack) - 200, int(d * 14))
    for q in pos:
        crack[q:q + 40] += rng.standard_normal(40).astype(np.float32) * np.exp(-np.arange(40) / 8)
    crack = fft_filter(crack, 1500, 7000)
    return acordes + rhodes + bat + _norm_vol(crack, 0.012)


def musica_folk(d):
    """arpegio tranquilo de cuerdas pulsadas, sin batería (modo dórico en Re), 70 bpm"""
    beat = 60 / 70
    notas = []
    for ch in (("D3", "A3", "D4", "F4"), ("C3", "G3", "C4", "E4"), ("D3", "A3", "D4", "F4"), ("A2", "E3", "A3", "C4")):
        f = [hz(n) for n in ch]
        notas += [f[0], f[1], f[2], f[3], f[2], f[1]]
    cuerdas = seq(notas, d, beat / 3, lambda f: pluck(f, 1.4), vol=0.11)
    fondo = pad([chord("D3", "A3", "F4"), chord("C3", "G3", "E4"), chord("D3", "A3", "F4"), chord("A2", "E3", "C4")],
                d, "sine", vol=0.035, bar=beat * 6, cutoff=900)
    return cuerdas + fondo


def _mezcla(d, golpes, vol):
    """golpes: (segundo, onda). Suma y normaliza"""
    out = np.zeros(int(round(d * SR)), np.float32)
    for t, x in golpes:
        i = int(t * SR)
        if i >= len(out):
            continue
        x = x[:len(out) - i]
        out[i:i + len(x)] += x
    return _norm_vol(out, vol)


def musica_vals(d):
    """vals clásico de guitarra en La menor, 3/4, sin batería"""
    beat = 60 / 116
    prog = [("A2", "E4", "A4", "C5"), ("E2", "E4", "G#4", "B4"), ("A2", "E4", "A4", "C5"), ("D3", "F4", "A4", "D5"),
            ("A2", "E4", "A4", "C5"), ("B2", "D4", "F4", "B4"), ("E2", "D4", "G#4", "B4"), ("A2", "C4", "E4", "A4")]
    mel = ["E5", "D5", "C5", "F5", "E5", "D5", "B4", "A4"]
    g = []
    for k in range(int(d / (beat * 3)) + 1):
        b, *ac = prog[k % 8]
        t0 = k * beat * 3
        g.append((t0, pluck(hz(b), 1.6) * 1.1))
        g.append((t0, pluck(hz(mel[k % 8]), 1.2, seed=k) * 0.75))
        for j in (1, 2):
            for m, n in enumerate(ac):
                g.append((t0 + beat * j + m * 0.012, pluck(hz(n), 0.6, seed=m + j) * 0.38))
    return _mezcla(d, g, 0.19)


def musica_milonga(d):
    """milonga campera en Mi menor: bordona 3-3-2 y acordes arriba, 84 bpm"""
    beat = 60 / 84
    st = beat / 4
    prog = [("E2", "B2", "E4", "G4", "B4"), ("E2", "B2", "E4", "G4", "B4"), ("B2", "F#3", "D#4", "A4", "B4"),
            ("E2", "B2", "E4", "G4", "B4")]
    g = []
    for k in range(int(d / (beat * 2)) + 1):
        b, q, *ac = prog[k % 4]
        t0 = k * beat * 2
        for paso, n, v in ((0, b, 1.1), (3, q, 0.9), (6, b, 1.0)):
            g.append((t0 + paso * st, pluck(hz(n), 0.9, seed=paso) * v))
        for paso, i in ((1, 0), (2, 1), (4, 2), (5, 1), (7, 0)):
            g.append((t0 + paso * st, pluck(hz(ac[i]), 0.8, seed=paso + 9) * 0.6))
    return _mezcla(d, g, 0.12)


def musica_reggae(d):
    """reggae soleado en Sol, 76 bpm: guitarra a contratiempo, bajo y batería one drop"""
    bpm = 76
    beat = 60 / bpm
    prog = [("G2", ("G3", "B3", "D4")), ("C3", ("G3", "C4", "E4")), ("G2", ("G3", "B3", "D4")), ("D3", ("F#3", "A3", "D4"))]
    ch, bj = [], []
    for k in range(int(d / (beat * 4)) + 1):
        b, ac = prog[k % 4]
        t0 = k * beat * 4
        for j in range(4):
            for m, n in enumerate(ac):
                ch.append((t0 + beat * (j + 0.5) + m * 0.006, pluck(hz(n) * 2, 0.16, seed=m)))
        for pos, m, l in ((0, 1, 0.8), (1.5, 1.5, 0.4), (2, 1, 0.5), (3, 1.25, 0.4)):
            f = hz(b) / 2 * m
            ch_ = tone(f * 2, beat * l, "sine", decay=0.35) + tone(f * 4, beat * l, "sine", decay=0.12) * 0.25
            bj.append((t0 + pos * beat, ch_))
    return _mezcla(d, ch, 0.05) + _mezcla(d, bj, 0.075) + drums(d, bpm, "h.h.h.h.k.h.h.h.", vol=0.05)


def musica_epica(d):
    """marcha de tambores graves con cuerdas en Re menor, 96 bpm (historias de batallas)"""
    bpm = 96
    beat = 60 / bpm
    rng = np.random.default_rng(5)
    n = int(0.7 * SR)
    tt = np.arange(n) / SR
    tambor = (np.sin(2 * np.pi * (62 * tt + 26 * (1 - np.exp(-tt * 22)) / 22)) * np.exp(-tt * 7)).astype(np.float32)
    parche = (rng.standard_normal(n) * np.exp(-tt * 40)).astype(np.float32) * 0.25
    golpe = tambor + fft_filter(parche, 90, 1200)
    tam = []
    for k in range(int(d / (beat * 4)) + 1):
        for pos, v in ((0, 1.0), (0.75, 0.55), (1.5, 0.6), (2, 0.95), (3, 0.6), (3.25, 0.45), (3.5, 0.7)):
            tam.append(((k * 4 + pos) * beat, golpe * v))
    cuer = pad([chord("D3", "A3", "D4", "F4"), chord("A#2", "F3", "D4", "F4"), chord("F3", "A3", "C4", "F4"),
                chord("C3", "G3", "C4", "E4")], d, "saw", vol=0.05, bar=beat * 4, cutoff=1100)
    ost = []
    esc = ["D4", "D4", "F4", "D4", "A4", "G4", "F4", "E4"]
    for k in range(int(d / (beat / 2)) + 1):
        ost.append((k * beat / 2, pluck(hz(esc[k % 8]), 0.35, seed=k % 8)))
    return _mezcla(d, tam, 0.12) + cuer + _mezcla(d, ost, 0.05)


def musica_bossa(d):
    """bossa nova suave, 124 bpm: bajo, acordes con séptima y escobillas"""
    bpm = 124
    beat = 60 / bpm
    prog = [("D3", ("F4", "A4", "C5")), ("G2", ("F4", "B4", "D5")), ("C3", ("E4", "G4", "B4")), ("A2", ("G4", "C#5", "E5"))]
    g, bj = [], []
    for k in range(int(d / (beat * 4)) + 1):
        b, ac = prog[k % 4]
        t0 = k * beat * 4
        for pos in (0, 1.5, 3, 3.5) if k % 2 else (0, 1, 2.5):
            for m, n in enumerate(ac):
                g.append((t0 + pos * beat + m * 0.008, pluck(hz(n), 0.55, seed=m)))
        for pos, m in ((0, 1), (1.5, 1), (2, 1.5), (3.5, 1.5)):
            bj.append((t0 + pos * beat, pluck(hz(b) * m, 0.7, seed=3)))
    return _mezcla(d, g, 0.10) + _mezcla(d, bj, 0.12) + drums(d, bpm, "h.hhh.hhh.hhh.hh", vol=0.022)


MUSICA = dict(folk=musica_folk, pop=musica_pop, rock=musica_rock, blues=musica_blues, lofi=musica_lofi,
              vals=musica_vals, milonga=musica_milonga, reggae=musica_reggae, epica=musica_epica, bossa=musica_bossa)


def audio(ctx, extra=()):
    d = ctx.dur
    mus = MUSICA[ctx.SPEC.get("musica", "pop")](d)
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
