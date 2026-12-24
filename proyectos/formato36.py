"""Formato nuevo de la serie (desde el #36), encima de comun.py.

Agrega al SPEC:
  gancho:       [(texto, color_fondo), ...]  pregunta grande en pantalla desde el cuadro 0
  gancho_hasta: momento en que se va la pregunta
  error:        momento del golpe "¡ERROR!" (sello rojo, flash, sacudida)
  num:          número del video para la barra de la serie
El cierre vuelve a la pregunta (loop): en el último segundo reaparece igual que en el cuadro 0.
Cámara: golpe de zoom en cada tarjeta, cambio de fondo y error (micro-movimiento cada ~1-1,5 s).
"""
import math
import numpy as np
from PIL import Image
from palitos import *
import comun, rapido
from comun import PINK, GREEN, RED, YEL, WHITE, NAVY, T

SERIE = "CURIOSIDADES DE GUITARRA"
LOOP = 1.1  # segundos finales en que vuelve la pregunta


def setup(ctx, SPEC):
    comun.setup(ctx, SPEC)
    f = SPEC["fondos"]
    if f[-1][1] != f[0][1]:
        # con "vivo" vuelve el mismo fondo ya tratado, así el loop empalma justo
        ctx.fondos.append((ctx.dur - LOOP, ctx.fondos[0][1] if SPEC.get("vivo") else comun.fondo(f[0][1])))
    ctx.g_hasta = T(ctx, SPEC["gancho_hasta"])
    ctx.t_error = T(ctx, SPEC["error"]) if SPEC.get("error") else None
    golpes = [c["ta"] - 0.1 for c in ctx.cards] + [tf - 0.3 for tf, _ in ctx.fondos[1:]]
    if ctx.t_error is not None:
        golpes.append(ctx.t_error)
    ctx.golpes = sorted(golpes)


def k_gancho(ctx, t):
    """visibilidad de la pregunta: 1 al inicio, se va en gancho_hasta, vuelve en el loop"""
    k = 1 - ramp(t, ctx.g_hasta - 0.2, 0.25)
    return max(k, ramp(t, ctx.dur - LOOP, 0.35))


def k_resto(ctx, t):
    """tarjetas y sello se apagan cuando vuelve la pregunta"""
    return 1 - ramp(t, ctx.dur - LOOP - 0.1, 0.3)


def base(ctx, t):
    return comun.base(ctx, t, entra=False)


def draw_cards(ctx, t, img):
    kr = k_resto(ctx, t)
    if kr <= 0:
        return
    if kr >= 1:
        comun.draw_cards(ctx, t, img)
        return
    capa = img.copy()
    comun.draw_cards(ctx, t, capa)
    img.paste(Image.blend(img, capa, kr))


def camera(ctx, t):
    z = 1.02 + 0.012 * math.sin(t * 0.7)
    for g in ctx.golpes:
        if g <= t < g + 0.5:
            z += 0.045 * math.exp(-(t - g) / 0.12)
    cx, cy = 540, 960
    if ctx.t_error is not None and ctx.t_error <= t < ctx.t_error + 0.45:
        a = 1 - (t - ctx.t_error) / 0.45
        cx += 14 * a * math.sin(t * 90)
        cy += 10 * a * math.cos(t * 77)
        z += 0.03 * a
    return (z, cx, cy)


# ---------------------------------------------------------------- capas fijas (sin zoom)
def sticker(img, cx, cy, w, h, ang, sc, fn):
    if sc <= 0.01:
        return
    pad = 24
    tile = Image.new("RGBA", (int(w + pad * 2), int(h + pad * 2)), (0, 0, 0, 0))
    fn(Pen(tile, 1, ox=pad, oy=pad), w, h)
    if abs(sc - 1) > 1e-3:
        tile = tile.resize((max(1, int(tile.width * sc)), max(1, int(tile.height * sc))), Image.BICUBIC)
    if ang:
        tile = tile.rotate(ang, Image.BICUBIC, expand=True)
    img.paste(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)), tile)


def barra(ctx, img):
    num = ctx.SPEC.get("num", ctx.num)
    p = Pen(img, 1)
    tw = p.textsize(SERIE, "arialblack", 30)[0]
    w = tw + 150
    x0 = 540 - w / 2
    y0 = 168
    p.rect(x0 + 5, y0 + 6, x0 + w + 5, y0 + 62, fill=(0, 0, 0, 90), r=31)
    tm = ctx.SPEC.get("tema", {})
    p.rect(x0, y0, x0 + w, y0 + 56, fill=tm.get("barra", NAVY) + (235,), r=28)
    p.text(x0 + 28 + tw / 2, y0 + 29, SERIE, "arialblack", 30, WHITE)
    p.rect(x0 + w - 104, y0 + 7, x0 + w - 8, y0 + 49, fill=tm.get("num", YEL), r=21)
    p.text(x0 + w - 56, y0 + 29, f"#{num}", "arialblack", 28, tm.get("num_txt", NAVY))


def gancho(ctx, t, img):
    k = k_gancho(ctx, t)
    if k <= 0:
        return
    lines = ctx.SPEC["gancho"]
    y = 360
    for i, (txt, bg) in enumerate(lines):
        size = 96 if len(txt) <= 12 else 80
        p = Pen(img, 1)
        tw, th = p.textsize(txt, "arialblack", size)
        if tw > 890:  # línea muy larga: se achica sola para no tocar los bordes
            size = int(size * 890 / tw)
            tw, th = p.textsize(txt, "arialblack", size)
        w, h = tw + 70, size * 1.32
        ang = (-3, 2.5, -2)[i % 3] + 0.8 * math.sin(t * 2.2 + i)
        sc = (0.92 + 0.08 * k) * (1 + 0.02 * math.sin(t * 5 + i))
        bo = ctx.SPEC.get("tema", {}).get("gancho_borde", NAVY)
        fg = bo if sum(bg) > 450 else WHITE

        def fn(tp, w, h, txt=txt, bg=bg, fg=fg, size=size, bo=bo):
            tp.rect(8, 10, w + 8, h + 10, fill=bo + (255,), r=26)
            tp.rect(0, 0, w, h, fill=bg + (255,), outline=bo + (255,), w=6, r=26)
            tp.text(w / 2, h / 2 + 2, txt, "arialblack", size, fg + (255,))
        tile_x = 540 + (i % 2 * 2 - 1) * 8
        if k < 1:
            capa = img.copy()
            sticker(capa, tile_x, y + h / 2, w, h, ang, sc, fn)
            img.paste(Image.blend(img, capa, k))
        else:
            sticker(img, tile_x, y + h / 2, w, h, ang, sc, fn)
        y += h + 18


def error(ctx, t, img):
    te = ctx.t_error
    if te is None or t < te - 0.05 or t > te + 1.3:
        return
    # flash rojo en los bordes
    txt, sc_col = ctx.SPEC.get("sello", ("¡ERROR!", (230, 30, 50)))
    a = math.exp(-(t - te) / 0.18) if t >= te else 0
    if a > 0.02:
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
        po = Pen(ov, 1)
        for i in range(6):
            po.rect(-40 + i * 22, -40 + i * 22, 1120 - i * 22, 1960 - i * 22, outline=sc_col + (int(70 * a),), w=26)
        po.rect(0, 0, 1080, 1920, fill=sc_col + (int(55 * a),))
        img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"))
    k = pop(t, te, 0.22) * (1 - ramp(t, te + 1.0, 0.25))
    if k <= 0:
        return
    sc = k * (1 + 0.35 * math.exp(-max(0, t - te) / 0.07))

    size = 120 if len(txt) <= 7 else 104
    tw = font("arialblack", size).getbbox(txt)
    tw = tw[2] - tw[0]
    ancho = int(min(700, max(560, tw + 90)))          # crece con el texto, sin llegar a tapar la cara del personaje
    size = min(size, size * (ancho - 70) / max(1, tw))  # y si igual no entra, achica la letra
    lado = 1 if ctx.SPEC.get("pos_x", 250) < 540 else -1

    def fn(tp, w, h):
        tp.rect(0, 0, w, h, fill=sc_col + (255,), outline=WHITE + (255,), w=10, r=22)
        tp.rect(16, 16, w - 16, h - 16, outline=WHITE + (255,), w=4, r=14)
        tp.text(w / 2, h / 2 + 4, txt, "arialblack", size, WHITE + (255,))
    sticker(img, 540 + 165 * lado, 835, ancho, max(150, int(size * 1.5) + 34), 7 * lado, sc, fn)


def draw_subs(ctx, t, img, subs):
    if ctx.SPEC.get("acabado") and not getattr(ctx, "rapido", False):
        img.paste(acabado(img, t))
    if t < ctx.dur - LOOP + 0.05:
        subs.draw(img, t)


_VIÑETA = {}


def acabado(img, t):
    """viñeta suave y grano de película fino"""
    if "v" not in _VIÑETA:
        yy, xx = np.mgrid[0:img.height, 0:img.width].astype(np.float32)
        r = np.sqrt(((xx - img.width / 2) / (img.width * 0.62)) ** 2 + ((yy - img.height * 0.46) / (img.height * 0.62)) ** 2)
        _VIÑETA["v"] = (1 - 0.32 * np.clip(r - 0.45, 0, 1) ** 1.4)[..., None]
        _VIÑETA["g"] = np.random.default_rng(1).normal(0, 3.0, (img.height + 64, img.width + 64)).astype(np.float32)
    g = _VIÑETA["g"]
    ox, oy = int(t * 997) % 64, int(t * 613) % 64
    a = np.asarray(img, np.float32) * _VIÑETA["v"] + g[oy:oy + img.height, ox:ox + img.width, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def final(ctx, t, img):
    gancho(ctx, t, img)
    error(ctx, t, img)
    barra(ctx, img)
    return img


def audio(ctx, extra=()):
    ev = list(extra)
    if ctx.t_error is not None:
        ev += [(ctx.t_error, sfx("boom", 0.6), 0.5), (ctx.t_error, sfx(ctx.SPEC.get("sello_sfx", "buzz")), 0.35)]
    ev.append((ctx.dur - LOOP - 0.2, sfx("whoosh", 0.7), 0.35))
    mus, evs = comun.audio(ctx, ev)
    return mus, evs


# ---------------------------------------------------------------- piezas reutilizables
def cta(l2, l3):
    """tarjeta 'MANDÁSELO' con avioncito"""
    def fn(tp, w, h, t, ki):
        tp.text(150, 70, "MANDÁSELO", "arialblack", 54, comun.TEMA["acento"], anchor="lm")
        for y, l in ((132, l2), (172, l3)):
            sz = min(30, 30 * (w - 180) / max(1, tp.textsize(l, "arialblack", 30)[0]))
            tp.text(150, y, l, "arialblack", sz, comun.TEMA["tinta"], anchor="lm")
        cx, cy = 76, 120 + 6 * math.sin(t * 6)
        r = 46 * ki
        if r > 1:
            tp.circle(cx, cy, r * 1.15, fill=(90, 120, 255))
            tp.poly([(cx - r * 0.7, cy + r * 0.05), (cx + r * 0.7, cy - r * 0.55), (cx + r * 0.15, cy + r * 0.6)], fill=WHITE)
            tp.poly([(cx - r * 0.05, cy + r * 0.12), (cx + r * 0.7, cy - r * 0.55), (cx + r * 0.05, cy + r * 0.55)], fill=(215, 225, 255))
    return fn


def cta_card(a, l2, l3):
    return dict(a=a, b=None, x=580, y=600, w=600, h=220, ang=2, i=a, shadow="acento", draw=cta(l2, l3))


def modulo(SPEC, TT, tt=None, extra=None):
    """devuelve setup, frame, final, draw_subs, audio para un video del formato nuevo.
    tt: {nombre: momento} que se guardan en TT; extra(ctx) -> eventos de audio adicionales"""
    def _setup(ctx):
        ctx.rapido = rapido.ACTIVO and SPEC.get("acabado") and SPEC.get("vivo")
        if ctx.rapido:
            ctx.guardados = rapido.guardados(ctx, SPEC)
        setup(ctx, SPEC)
        for k, v in (tt or {}).items():
            TT[k] = T(ctx, v)
        tl = ctx.dur - LOOP - 0.25
        ctx.poses.append((tl, "saluda"))
        ctx.caras.append((tl, 1e9, "feliz"))
        ctx.toca = [(a, min(b, tl), k) for a, b, k in ctx.toca]
        if ctx.rapido:
            rapido.preparar(ctx)

    def _frame(ctx, t):
        if ctx.rapido:
            return rapido.cuadro(ctx, t, camera(ctx, t), k_resto(ctx, t)), None
        img, p, J = base(ctx, t)
        draw_cards(ctx, t, img)
        return img, camera(ctx, t)

    def _final(ctx, t, img):
        return final(ctx, t, img)

    def _subs(ctx, t, img, subs):
        draw_subs(ctx, t, img, subs)

    def _audio(ctx):
        return audio(ctx, extra(ctx) if extra else ())
    return _setup, _frame, _final, _subs, _audio


def tarjeta(a, b, l1, l2, col=PINK, icono=None, y=560, x=600, w=580, h=170, ang=-2, shadow=None, sfx=None,
            s1=40, s2=34, derecha=True):
    """tarjeta de dos líneas; icono=('check', True) etc."""
    c = dict(a=a, b=b, x=x, y=y, w=w, h=h, ang=ang, shadow=shadow or col,
             lines=[(l1, s1, NAVY), (l2, s2, col)])
    if icono:
        c["icon"] = icono
        c["icon_right"] = derecha
        c["i"] = a
    if sfx:
        c["sfx"] = sfx
    return c


# ---------------------------------------------------------------- fórmula nueva (desde el #54)
def pregunta(l1, l2):
    """tarjeta de cierre que invita a comentar: globito con '?' + pregunta en dos líneas"""
    def fn(tp, w, h, t, ki):
        tp.text(150, 64, "COMENTÁ", "arialblack", 52, comun.TEMA["acento"], anchor="lm")
        for y, l in ((128, l1), (170, l2)):
            sz = min(32, 32 * (w - 180) / max(1, tp.textsize(l, "arialblack", 32)[0]))
            tp.text(150, y, l, "arialblack", sz, comun.TEMA["tinta"], anchor="lm")
        cx, cy = 76, 112 + 5 * math.sin(t * 6)
        r = 44 * ki
        if r > 1:
            tp.rect(cx - r, cy - r * 0.8, cx + r, cy + r * 0.7, fill=(255, 196, 40), r=r * 0.45)
            tp.poly([(cx - r * 0.5, cy + r * 0.5), (cx - r * 0.75, cy + r * 1.15), (cx, cy + r * 0.6)], fill=(255, 196, 40))
            tp.text(cx, cy - r * 0.05, "?", "arialblack", r * 1.2, (40, 30, 20))
    return fn


def pregunta_card(a, l1, l2):
    return dict(a=a, b=None, x=580, y=600, w=600, h=220, ang=2, i=a, shadow="acento", draw=pregunta(l1, l2))


def heroe(draw, b, w=540, h=420, x=660, y=1010, ang=-2, shadow="acento"):
    """tarjeta grande visible desde el cuadro 0 (debajo de la pregunta, al lado del personaje)"""
    return dict(a=None, b=b, x=x, y=y, w=w, h=h, ang=ang, shadow=shadow, draw=draw)
