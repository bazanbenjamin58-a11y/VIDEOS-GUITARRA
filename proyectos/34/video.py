"""34 15 minutos o 2 horas — voz Charon."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun
from comun import PINK, GREEN, RED, NAVY, WHITE

CFG = dict(num=34, nombre="15 minutos o 2 horas", voz="Charon", rate="+8%", max_voz=31.0, max_dur=33.0, tail=0.9,
           texto="¿Qué sirve más: tocar quince minutos todos los días o dos horas el domingo? Los dos practican casi "
                 "lo mismo por semana. Pero el de quince minutos avanza mucho más rápido. Porque los dedos y el cerebro "
                 "aprenden repitiendo, y dormir entre práctica y práctica ayuda a fijar lo aprendido. Además, quince "
                 "minutos son fáciles de cumplir. Dos horas, el domingo, las terminás salteando.",
           sub=comun.SUB)
TT = {}
BLUE = (70, 110, 230)


def versus(tp, w, h, t, ki):
    for i, (key, big, small, col) in enumerate((("quince", "15 min", "todos los días", GREEN),
                                                ("horas", "2 horas", "el domingo", BLUE))):
        k = pop(t, TT[key] - 0.1, 0.35)
        if k <= 0:
            continue
        cx = w * (0.25 + 0.5 * i)
        comun.clock(tp, cx, 90, 52 * k, t * (6 if i == 0 else 1.5))
        tp.text(cx, 180, big, "arialblack", 46 * k, col)
        tp.text(cx, 230, small, "arialblack", 28 * k, NAVY)
    tp.circle(w / 2, 120, 34, fill=PINK)
    tp.text(w / 2, 120, "VS", "arialblack", 30, WHITE)


def semana(tp, w, h, t, ki):
    tp.text(w / 2, 46, "Por semana: casi igual", "arialblack", 38, NAVY)
    k = ramp(t, TT["practican"], 1.2)
    for i, (lab, val, col) in enumerate((("15 min × 7", 105, GREEN), ("2 h × 1", 120, BLUE))):
        y = 125 + i * 95
        tp.text(30, y - 26, lab, "arialblack", 28, NAVY, anchor="lm")
        tp.rect(30, y, 30 + (w - 240) * val / 120, y + 40, fill=(230, 230, 236), r=20)
        tp.rect(30, y, 30 + max(40, (w - 240) * val / 120 * k), y + 40, fill=col, r=20)
        tp.text(w - 185, y + 20, f"{int(val * k)} min", "arialblack", 30, col, anchor="lm")


def carrera(tp, w, h, t, ki):
    tp.text(w / 2, 46, "¿Quién avanza más?", "arialblack", 40, NAVY)
    t0 = TT["avanza"]
    for i, (lab, vel, col) in enumerate((("15 min/día", 1.0, GREEN), ("2 h/domingo", 0.45, BLUE))):
        y = 120 + i * 90
        u = clamp((t - t0) / 2.2 * vel)
        tp.line([(40, y + 24), (w - 40, y + 24)], 4, (210, 210, 220), cap=False)
        tp.text(40, y - 8, lab, "arialblack", 26, NAVY, anchor="lm")
        x = lerp(60, w - 70, u)
        tp.circle(x, y + 24, 22, fill=col)
        tp.circle(x + 6, y + 18, 5, fill=WHITE)
        if i == 0:
            kc = pop(t, TT["rapido"] + 0.2, 0.3)
            if kc > 0:
                comun.check(tp, w - 45, y + 24, 28 * kc, True)


SPEC = dict(
    fondos=[(None, 15), ("dormir", 20), ("Ademas", 16)],
    poses=[("sirve", "piensa"), ("quince", "explica"), ("avanza", "señala_arriba"), ("dedos", "explica"),
           ("faciles", "festeja"), ("salteando", "encoge")],
    toca=[("Pero", "dedos", "crema")],
    caras=[("faciles", "salteando", "feliz"), ("salteando", None, "preocupa")],
    cards=[
        dict(a="sirve", b="practican", x=560, y=520, w=620, h=270, ang=-2, shadow=PINK, draw=versus),
        dict(a="practican", b="avanza", x=560, y=520, w=620, h=290, ang=2, shadow=NAVY, draw=semana),
        dict(a="avanza", b="dedos", x=560, y=520, w=620, h=290, ang=-2, shadow=GREEN, draw=carrera),
        dict(a="dedos", b="dormir", x=600, y=520, w=560, h=170, ang=2, icon=("repeat",), shadow=PINK,
             lines=[("Dedos y cerebro", 36, NAVY), ("aprenden repitiendo", 32, PINK)]),
        dict(a="dormir", b="Ademas", x=600, y=520, w=560, h=170, ang=-2, icon=("moon",), shadow=GREEN,
             lines=[("Dormir entre prácticas", 30, NAVY), ("fija lo aprendido", 36, GREEN)]),
        dict(a="faciles", b=None, x=640, y=480, w=560, h=160, ang=-2, icon=("check", True), icon_right=True,
             shadow=GREEN, sfx="ding", lines=[("15 minutos", 46, NAVY), ("fáciles de cumplir", 30, GREEN)]),
        dict(a="salteando", b=None, x=640, y=700, w=600, h=160, ang=2, icon=("check", False), icon_right=True,
             shadow=RED, sfx="buzz", lines=[("2 h el domingo", 40, NAVY), ("las terminás salteando", 26, RED)]),
    ],
)


def setup(ctx):
    comun.setup(ctx, SPEC)
    TT["quince"] = ctx.wt("quince")
    TT["horas"] = ctx.wt("horas")
    for k in ("practican", "avanza", "rapido"):
        TT[k] = ctx.wt(k)


def frame(ctx, t):
    img, p, J = comun.base(ctx, t)
    comun.draw_cards(ctx, t, img)
    return img, comun.camera(t)


def audio(ctx):
    return comun.audio(ctx, [(ctx.wt("horas") - 0.1, sfx("pop"), 0.4), (ctx.wt("rapido") + 0.2, sfx("ding"), 0.3)])
