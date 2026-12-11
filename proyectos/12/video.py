"""12 El tronco que cambió la música — guion de Drive (Ideas 11), formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=12, nombre="El tronco que cambió la música", voz="Charon", rate="+8%", max_voz=25.0, max_dur=27.0, tail=1.2,
           texto="¿La guitarra eléctrica empezó con un tronco? En 1941, Les Paul agarró un bloque macizo de madera y "
                 "le puso mástil, cuerdas y pastillas. Para disimularlo, le pegó los costados de una guitarra común: "
                 "The Log, el tronco. ¿Un chiste? ¡Error! Al ser maciza, acopla menos y suena más tiempo. Después, "
                 "Gibson sacó la Les Paul. Mandáselo a ese amigo que no sabe que todo empezó con un tronco.",
           sub=comun.SUB)
WOOD = (176, 120, 70)
DARK = (110, 70, 38)


def tronco(tp, w, h, t, ki):
    tp.text(w / 2, 44, "THE LOG", "arialblack", 50, NAVY)
    tp.text(w / 2, 92, "Les Paul · 1941", "arialblack", 28, PINK)
    cx, cy = w / 2 - 40, 210
    k = pop(t, TT["costados"], 0.4)
    if k > 0:  # costados de guitarra hueca
        for sgn in (-1, 1):
            tp.ellipse(cx - 150 - 40 * k + (0 if sgn < 0 else 0), cy - 70 * k, cx - 20, cy + 70 * k, fill=ORANGE, outline=NAVY, w=4) if sgn < 0 else                 tp.ellipse(cx + 20, cy - 70 * k, cx + 150 + 40 * k, cy + 70 * k, fill=ORANGE, outline=NAVY, w=4)
    tp.rect(cx - 150, cy - 26, cx + 150, cy + 26, fill=WOOD, outline=NAVY, w=4, r=6)
    for i in range(4):
        tp.line([(cx - 130 + i * 70, cy - 12), (cx - 90 + i * 70, cy - 12)], 3, DARK, cap=False)
    tp.rect(cx + 150, cy - 12, cx + 300, cy + 12, fill=DARK, outline=NAVY, w=3, r=4)
    tp.rect(cx - 60, cy - 18, cx - 30, cy + 18, fill=(40, 40, 40), r=4)
    tp.rect(cx + 10, cy - 18, cx + 40, cy + 18, fill=(40, 40, 40), r=4)
    for s in range(4):
        tp.line([(cx - 120, cy - 15 + s * 10), (cx + 300, cy - 15 + s * 10)], 1.5, (230, 230, 235), cap=False)


SPEC = dict(
    num=12,
    gancho=[("¿EMPEZÓ CON", YEL), ("UN TRONCO?", WHITE)],
    gancho_hasta="1941",
    error=("Error", 0),
    fondos=[(None, 12), ("costados", 44), ("Gibson", 39)],
    poses=[("1941", "explica"), ("costados", "señala"), ("chiste", "piensa"), ("Error", "susto"),
           ("maciza", "explica"), ("Gibson", "festeja")],
    toca=[("Gibson", "Mandaselo", "electrica")],
    caras=[("chiste", "maciza", "preocupa"), ("Gibson", None, "feliz")],
    cards=[
        dict(a="1941", b="maciza", x=570, y=560, w=620, h=320, ang=-2, shadow=ORANGE, draw=tronco),
        tarjeta("maciza", "Gibson", "Maciza = acopla menos", "y suena más tiempo", GREEN, ("check", True), s1=32, s2=32, w=600),
        tarjeta("Gibson", "Mandaselo", "Gibson sacó", "la Les Paul", PINK, ("guitar", "electrica"), s1=40, s2=46),
        cta_card("Mandaselo", "a ese amigo que no sabe", "que empezó con un tronco"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(costados="costados"))
