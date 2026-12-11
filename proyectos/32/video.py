"""32 El acorde que todos odian (Fa con cejilla) — voz Charon."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun
from comun import PINK, GREEN, RED, NAVY, WHITE

CFG = dict(num=32, nombre="El acorde que todos odian", voz="Charon", rate="+12%", max_voz=31.5, max_dur=33.5, tail=0.9,
           texto="Hay un acorde que hace que la mitad de la gente deje la guitarra. Se llama Fa. Para hacerlo tenés "
                 "que apretar todas las cuerdas con un solo dedo. Eso se llama cejilla. Al principio suena con zumbidos "
                 "y cuesta muchísimo. El truco: no aprietes más fuerte. Poné el dedo bien pegado al traste y giralo un "
                 "poquito de costado, usando el hueso, no la parte blanda. Y practicalo un minuto por día, no media "
                 "hora. Todos los que tocan pasaron por el Fa. Los que siguieron, hoy lo hacen sin pensar.",
           sub=comun.SUB)
TT = {}


def acorde_fa(tp, w, h, t, ki):
    """diagrama del Fa con cejilla (forma de Mi en el traste 1)"""
    tp.text(w / 2, 52, "FA", "arialblack", 70, PINK)
    xs = [60 + i * 42 for i in range(6)]
    y0, step = 115, 66
    for i in range(5):
        tp.line([(xs[0], y0 + i * step), (xs[-1], y0 + i * step)], 9 if i == 0 else 3, NAVY, cap=False)
    for x in xs:
        tp.line([(x, y0), (x, y0 + 4 * step)], 3, (120, 120, 130), cap=False)
    kd = ramp(t, TT["todas"] - 0.2, 0.3)
    kc = ramp(t, TT["cejilla"] - 0.1, 0.3)
    if kd > 0:
        col = mix(NAVY, PINK, kc * (0.6 + 0.4 * math.sin(t * 8)))
        tp.rect(xs[0] - 18, y0 + step * 0.5 - 17, xs[0] - 18 + (xs[-1] - xs[0] + 36) * kd, y0 + step * 0.5 + 17,
                fill=col, r=17)
    for i, (sx, fr) in enumerate(((1, 3), (2, 3), (3, 2))):
        kk = pop(t, TT["todas"] + 0.15 * i, 0.3)
        if kk > 0:
            tp.circle(xs[sx], y0 + step * (fr - 0.5), 18 * kk, fill=NAVY)
    if kc > 0:
        tp.text(w / 2, h - 40, "CEJILLA", "arialblack", 40 * (0.6 + 0.4 * kc), PINK)


SPEC = dict(
    fondos=[(None, 24), ("truco", 16), ("Todos", 32)],
    poses=[("acorde", "explica"), ("deje", "encoge"), ("llama", "explica"), ("truco", "señala_arriba"),
           ("fuerte", "explica"), ("minuto", "explica"), ("Todos", "festeja")],
    toca=[("apretar", "cuesta", "crema"), ("siguieron", None, "crema")],
    caras=[("mitad", "llama", "preocupa"), ("zumbidos", "truco", "preocupa"), ("Todos", None, "feliz")],
    cards=[
        dict(a="acorde", b="llama", x=600, y=470, w=520, h=170, ang=-3, icon=("txt", "!", RED),
             lines=[("La mitad", 46, NAVY), ("deja la guitarra", 38, RED)]),
        dict(a="llama", b="truco", x=610, y=560, w=330, h=440, ang=2, shadow=PINK, draw=acorde_fa),
        dict(a="zumbidos", b="truco", x=330, y=330, w=380, h=150, ang=-6, shadow=RED, sfx="buzz",
             lines=[("¡Bzzz!", 60, RED), ("cuesta muchísimo", 30, NAVY)]),
        dict(a="truco", b="minuto", x=560, y=390, w=470, h=130, ang=-2, icon=("txt", "!", PINK), shadow=PINK,
             lines=[("EL TRUCO", 52, PINK)]),
        dict(a="fuerte", b="minuto", x=650, y=580, w=580, h=130, ang=2, icon=("check", False), icon_right=True,
             shadow=RED, sfx="buzz", lines=[("Más fuerte", 44, NAVY)]),
        dict(a="pegado", b="minuto", x=650, y=760, w=580, h=130, ang=-2, icon=("check", True), icon_right=True,
             shadow=GREEN, sfx="ding", lines=[("Pegado al traste", 34, NAVY)]),
        dict(a="hueso", b="minuto", x=650, y=950, w=580, h=160, ang=2, icon=("check", True), icon_right=True,
             shadow=GREEN, sfx="ding", lines=[("De costado,", 38, NAVY), ("con el hueso", 38, GREEN)]),
        dict(a="minuto", b="Todos", x=640, y=500, w=540, h=140, ang=-2, icon=("check", True), icon_right=True,
             shadow=GREEN, sfx="ding", lines=[("1 minuto", 46, NAVY), ("por día", 34, GREEN)]),
        dict(a="media", b="Todos", x=640, y=730, w=540, h=140, ang=2, icon=("check", False), icon_right=True,
             shadow=RED, sfx="buzz", lines=[("Media hora", 46, NAVY), ("de golpe", 34, RED)]),
        dict(a="Todos", b=None, x=560, y=500, w=620, h=240, ang=-2, shadow=PINK,
             lines=[("TODOS PASARON", 42, NAVY), ("POR EL FA", 62, PINK), ("hoy lo hacen sin pensar", 32, NAVY)]),
    ],
)


def setup(ctx):
    comun.setup(ctx, SPEC)
    for k in ("todas", "cejilla"):
        TT[k] = ctx.wt(k)


def frame(ctx, t):
    img, p, J = comun.base(ctx, t)
    comun.draw_cards(ctx, t, img)
    return img, comun.camera(t)


def audio(ctx):
    return comun.audio(ctx)
