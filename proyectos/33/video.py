"""33 Por qué se desafina tu guitarra (cuerdas nuevas) — voz Kore."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun
from comun import PINK, GREEN, RED, NAVY, WHITE

CFG = dict(num=33, nombre="Por qué se desafina tu guitarra", voz="Kore", rate="+5%", max_voz=31.0, max_dur=33.0, tail=0.9,
           texto="¿Cambiaste las cuerdas y la guitarra se desafina a cada rato? No está rota. Las cuerdas nuevas se "
                 "estiran durante los primeros días, como un elástico nuevo. Por eso se aflojan solas y bajan de tono. "
                 "El truco: después de ponerlas, estiralas suavemente con la mano, afiná, y repetí dos o tres veces. "
                 "En uno o dos días se acomodan y ya no se mueven.",
           sub=comun.SUB)
TT = {}


def elastico(tp, w, h, t, ki):
    tp.text(w / 2, 46, "Las cuerdas nuevas", "arialblack", 38, NAVY)
    tp.text(w / 2, 94, "se estiran", "arialblack", 44, PINK)
    k = 0.65 + 0.3 * (0.5 + 0.5 * math.sin(t * 3))
    x0, x1, y = 70, 70 + (w - 140) * k, 180
    amp = 10 * math.sin(t * 22) * (1 - k)
    pts = [(lerp(x0, x1, i / 30), y + amp * math.sin(i / 30 * math.pi)) for i in range(31)]
    tp.line(pts, 6, (200, 205, 215))
    for x in (x0, x1):
        tp.circle(x, y, 18, fill=NAVY)
        tp.circle(x, y, 8, fill=(200, 200, 205))
    ke = ramp(t, TT["elastico"] - 0.1, 0.3)
    if ke > 0:
        tp.text(w / 2, 232, "como un elástico", "arialblack", 30 * (0.6 + 0.4 * ke), NAVY)


def pasos(tp, w, h, t, ki):
    tp.text(w / 2, 50, "EL TRUCO", "arialblack", 52, PINK)
    rows = (("estiralas", "Estiralas suave"), ("afina", "Afiná"), ("repeti", "Repetí 2 o 3 veces"))
    for i, (key, txt) in enumerate(rows):
        k = pop(t, TT[key] - 0.1, 0.3)
        if k <= 0:
            continue
        y = 130 + i * 82
        tp.circle(60, y, 30 * k, fill=PINK)
        tp.text(60, y, str(i + 1), "arialblack", 36 * k, WHITE)
        tp.text(110, y, txt, "arialblack", 36, NAVY, anchor="lm")
        kc = pop(t, TT[key] + 0.4, 0.3)
        if kc > 0:
            comun.check(tp, w - 55, y, 26 * kc, True)


SPEC = dict(
    fondos=[(None, 29), ("truco", 10), ("acomodan", 14)],
    poses=[("rota", "encoge"), ("nuevas", "explica"), ("truco", "señala_arriba"), ("estiralas", "explica"),
           ("acomodan", "festeja")],
    toca=[("Cambiaste", "rota", "crema"), ("mueven", None, "crema")],
    caras=[("desafina", "nuevas", "preocupa"), ("acomodan", None, "feliz")],
    cards=[
        dict(a="desafina", b="rota", x=600, y=480, w=540, h=170, ang=-3, shadow=RED,
             icon=("tuner", lambda t: -0.75 + 0.25 * math.sin(t * 5)), lines=[("¿Se desafina", 42, NAVY), ("a cada rato?", 42, RED)]),
        dict(a="rota", b="nuevas", x=620, y=480, w=540, h=130, ang=2, shadow=GREEN, icon=("check", True), icon_right=True,
             sfx="ding", lines=[("No está rota", 48, GREEN)]),
        dict(a="estiran", b="truco", x=600, y=520, w=560, h=270, ang=-2, shadow=PINK, draw=elastico),
        dict(a="aflojan", b="truco", x=650, y=840, w=560, h=170, ang=2, shadow=RED, icon=("tuner", -0.9),
             lines=[("Se aflojan", 42, NAVY), ("y bajan de tono", 36, RED)]),
        dict(a="truco", b="acomodan", x=600, y=560, w=600, h=370, ang=-2, shadow=PINK, draw=pasos),
        dict(a="acomodan", b=None, x=580, y=520, w=580, h=240, ang=-2, shadow=GREEN, icon=("cal",),
             lines=[("En 1 o 2 días", 46, NAVY), ("se acomodan", 42, GREEN), ("y no se mueven", 34, NAVY)]),
    ],
)


def setup(ctx):
    comun.setup(ctx, SPEC)
    TT["elastico"] = ctx.wt("elastico")
    TT["estiralas"] = ctx.wt("estiralas")
    TT["afina"] = ctx.wt("afina", 0, exact=True)
    TT["repeti"] = ctx.wt("repeti")


def frame(ctx, t):
    img, p, J = comun.base(ctx, t)
    comun.draw_cards(ctx, t, img)
    return img, comun.camera(t)


def audio(ctx):
    ev = [(ctx.wt(k) + 0.4, sfx("ding"), 0.3) for k in ("estiralas", "repeti")]
    ev.append((ctx.wt("afina", 0, exact=True) + 0.4, sfx("ding"), 0.3))
    return comun.audio(ctx, ev)
