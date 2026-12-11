"""48 ¿Usar capo es trampa? — voz Charon, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE

CFG = dict(num=48, nombre="¿Usar capo es trampa?", voz="Charon", rate="+8%", max_voz=24.0, max_dur=26.0, tail=1.2,
           texto="¿Usar capo es hacer trampa? ¡Error! El capo aprieta todas las cuerdas en un traste, como una "
                 "cejilla que no se cansa. Cada traste sube medio tono: tocás las mismas posiciones, pero en otro "
                 "tono, el que le queda a tu voz. George Harrison lo puso en el traste siete para Here Comes the Sun. "
                 "Mandáselo a ese amigo que dice que el capo es trampa.",
           sub=comun.SUB)
TT = {}
WOOD = (120, 72, 40)
FRET = (200, 200, 210)


def mastil(tp, w, top, traste, n=9):
    """mástil horizontal con el capo en 'traste' (puede ser fraccional)"""
    x0, x1, y0, y1 = 40, w - 40, top, top + 120
    tp.rect(x0 - 14, y0, x0, y1, fill=(240, 232, 210), r=4)  # cejuela
    tp.rect(x0, y0, x1, y1, fill=WOOD, r=6)
    dx = (x1 - x0) / n
    for i in range(1, n + 1):
        tp.line([(x0 + i * dx, y0), (x0 + i * dx, y1)], 5, FRET, cap=False)
    for f in (3, 5, 7):
        tp.circle(x0 + (f - 0.5) * dx, (y0 + y1) / 2, 9, fill=(235, 225, 200))
    for s in range(6):
        y = y0 + 12 + s * (y1 - y0 - 24) / 5
        tp.line([(x0 - 14, y), (x1, y)], 2 + s * 0.6, (225, 225, 230), cap=False)
    cx = x0 + (traste - 0.35) * dx
    tp.rect(cx - 13, y0 - 22, cx + 13, y1 + 22, fill=(30, 30, 36), r=10)
    tp.rect(cx - 6, y0 - 14, cx + 6, y1 + 14, fill=(70, 70, 80), r=6)
    return x0, dx


def aprieta(tp, w, h, t, ki):
    tp.text(w / 2, 50, "Aprieta las 6 cuerdas", "arialblack", 40, NAVY)
    mastil(tp, w, 100, 2)
    tp.text(w / 2, 262, "como una cejilla que no se cansa", "arialblack", 26, PINK)


def sube(tp, w, h, t, ki):
    u = clamp((t - TT["Cada"]) / 1.6)
    traste = 1 + 4 * smooth(u)
    n = int(round(traste))
    tp.text(w / 2, 50, "+1 traste = +½ tono", "arialblack", 42, NAVY)
    x0, dx = mastil(tp, w, 100, traste)
    tp.circle(x0 + (traste - 0.35) * dx, 262, 26, fill=YEL)
    tp.text(x0 + (traste - 0.35) * dx, 263, str(n), "arialblack", 30, NAVY)


def harrison(tp, w, h, t, ki):
    tp.text(w / 2, 46, "Here Comes the Sun", "arialblack", 44, NAVY)
    tp.text(w / 2, 92, "George Harrison", "arialblack", 28, PINK)
    x0, dx = mastil(tp, w, 130, 7)
    k = pop(t, TT["siete"], 0.3)
    if k > 0:
        tp.circle(x0 + 6.65 * dx, 300, 30 * k, fill=YEL)
        tp.text(x0 + 6.65 * dx, 301, "7", "arialblack", 34 * k, NAVY)
    # solcito
    sx, sy = w - 16, 14
    for i in range(10):
        a = i * math.pi / 5 + t
        tp.line([(sx + 30 * math.cos(a), sy + 30 * math.sin(a)), (sx + 42 * math.cos(a), sy + 42 * math.sin(a))], 5, (255, 170, 0))
    tp.circle(sx, sy, 22, fill=(255, 200, 30))


def avion(tp, w, h, t, ki):
    tp.text(150, 70, "MANDÁSELO", "arialblack", 54, PINK, anchor="lm")
    tp.text(150, 132, "a ese amigo que dice", "arialblack", 30, NAVY, anchor="lm")
    tp.text(150, 172, "que el capo es trampa", "arialblack", 30, NAVY, anchor="lm")
    # avioncito de papel
    cx, cy = 76, 120 + 6 * math.sin(t * 6)
    r = 46 * ki
    if r > 1:
        tp.circle(cx, cy, r * 1.15, fill=(90, 120, 255))
        tp.poly([(cx - r * 0.7, cy + r * 0.05), (cx + r * 0.7, cy - r * 0.55), (cx + r * 0.15, cy + r * 0.6)], fill=WHITE)
        tp.poly([(cx - r * 0.05, cy + r * 0.12), (cx + r * 0.7, cy - r * 0.55), (cx + r * 0.05, cy + r * 0.55)], fill=(215, 225, 255))


SPEC = dict(
    num=48,
    gancho=[("¿USAR CAPO", YEL), ("ES TRAMPA?", WHITE)],
    gancho_hasta="aprieta",
    error=("Error", 0),
    fondos=[(None, 8), ("Cada", 50), ("George", 31), ("Mandaselo", 8)],
    poses=[("Error", "susto"), ("aprieta", "explica"), ("Cada", "señala_arriba"), ("mismas", "explica"),
           ("George", "festeja"), ("Mandaselo", "señala"), (("trampa", 1), "saluda")],
    toca=[("mismas", "George", "crema")],
    caras=[("Error", "aprieta", "preocupa"), ("George", "Mandaselo", "feliz"), ("Mandaselo", None, "feliz")],
    gira=[],
    cards=[
        dict(a="aprieta", b="Cada", x=560, y=560, w=620, h=300, ang=-2, shadow=PINK, draw=aprieta),
        dict(a="Cada", b="George", x=560, y=560, w=620, h=300, ang=2, shadow=GREEN, draw=sube),
        dict(a="mismas", b="George", x=640, y=860, w=520, h=150, ang=-2, icon=("check", True), icon_right=True,
             shadow=GREEN, sfx="ding", lines=[("Mismas posiciones", 32, NAVY), ("el tono de tu voz", 32, GREEN)]),
        dict(a="George", b="Mandaselo", x=560, y=580, w=620, h=350, ang=-2, shadow=YEL, draw=harrison),
        dict(a="Mandaselo", b=None, x=580, y=600, w=600, h=220, ang=2, i="Mandaselo", shadow=PINK, draw=avion),
    ],
)


def setup(ctx):
    F.setup(ctx, SPEC)
    TT["Cada"] = ctx.wt("Cada")
    TT["siete"] = ctx.wt("siete")


def frame(ctx, t):
    img, p, J = F.base(ctx, t)
    F.draw_cards(ctx, t, img)
    return img, F.camera(ctx, t)


def draw_subs(ctx, t, img, subs):
    F.draw_subs(ctx, t, img, subs)


def final(ctx, t, img):
    return F.final(ctx, t, img)


def audio(ctx):
    return F.audio(ctx, [(ctx.wt("siete"), sfx("ding"), 0.3)])
