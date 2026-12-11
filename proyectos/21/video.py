"""21 Las púas con manchas de tortuga — idea nueva, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=21, nombre="Las púas con manchas de tortuga", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5, tail=1.2,
           texto="¿Por qué tantas púas tienen manchas de tortuga? Antes se hacían con carey, el caparazón de una "
                 "tortuga marina. Hoy está prohibido comerciarlo, para protegerla. ¿Entonces esas púas son de "
                 "tortuga? ¡Error! Son de plástico o celuloide que imita el carey, y las manchas quedaron como estilo. "
                 "Mandáselo a ese amigo que tiene púas con manchas de tortuga.",
           sub=comun.SUB)
CAREY = [(120, 70, 30), (60, 30, 12), (190, 120, 50)]


def pua(tp, cx, cy, r, t):
    pts = []
    for j in range(40):
        a = j / 40 * 2 * math.pi
        rr = r * (1 + 0.28 * math.cos(a - math.pi / 2)) if math.sin(a) > 0 else r
        pts.append((cx + rr * 0.85 * math.cos(a), cy + rr * math.sin(a) * (1.25 if math.sin(a) > 0 else 0.85)))
    tp.poly(pts, fill=CAREY[2], outline=NAVY, w=4)
    for i in range(9):
        a = i * 2.4
        tp.circle(cx + r * 0.45 * math.cos(a), cy + r * 0.4 * math.sin(a) + 8, r * (0.12 + 0.05 * (i % 3)), fill=CAREY[i % 2] + (190,))


def tortuga(tp, w, h, t, ki):
    tp.text(w / 2, 44, "CAREY", "arialblack", 48, NAVY)
    tp.text(w / 2, 90, "caparazón de tortuga marina", "arialblack", 26, PINK)
    cx, cy = w / 2, 215
    sw = math.sin(t * 4) * 8
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        tp.ellipse(cx + sx * 90 - 30, cy + sy * 40 - 14 + sw * sx, cx + sx * 90 + 30, cy + sy * 40 + 14 + sw * sx, fill=(90, 160, 120), outline=NAVY, w=3)
    tp.circle(cx + 125, cy, 26, fill=(90, 160, 120), outline=NAVY, w=3)
    tp.circle(cx + 133, cy - 6, 5, fill=NAVY)
    tp.ellipse(cx - 100, cy - 62, cx + 100, cy + 62, fill=CAREY[0], outline=NAVY, w=4)
    for i in range(7):
        a = i * 0.9
        tp.circle(cx + 55 * math.cos(a), cy + 30 * math.sin(a), 16, fill=CAREY[1 + i % 2] + (200,))


def puas(tp, w, h, t, ki):
    tp.text(w / 2, 44, "Plástico o celuloide", "arialblack", 40, NAVY)
    for i in range(3):
        pua(tp, 130 + i * 180, 190 + 8 * math.sin(t * 3 + i), 60, t)
    tp.text(w / 2, 310, "las manchas quedaron como estilo", "arialblack", 26, GREEN)


SPEC = dict(
    num=21,
    gancho=[("¿PÚAS CON", YEL), ("MANCHAS?", WHITE)],
    gancho_hasta="carey",
    error=("Error", 0),
    fondos=[(None, 18), ("carey", 45), ("plastico", 18)],
    poses=[("Antes", "explica"), ("prohibido", "encoge"), ("Entonces", "piensa"), ("Error", "susto"),
           ("plastico", "explica"), ("estilo", "festeja")],
    caras=[("prohibido", "Entonces", "preocupa"), ("Error", "plastico", "preocupa"), ("estilo", None, "feliz")],
    cards=[
        dict(a="carey", b="prohibido", x=570, y=560, w=620, h=320, ang=-2, shadow=(90, 160, 120), draw=tortuga),
        tarjeta("prohibido", "plastico", "Hoy está prohibido", "comerciarlo", RED, ("check", False), s1=36, s2=40),
        dict(a="plastico", b="Mandaselo", x=570, y=560, w=620, h=350, ang=2, shadow=GREEN, draw=puas),
        cta_card("Mandaselo", "a ese amigo que tiene púas", "con manchas de tortuga"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
