"""1 Afiná siempre subiendo — idea nueva, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=1, nombre="Afiná siempre subiendo", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5, tail=1.2,
           texto="¿Afinás bajando la cuerda? ¡Error! Si te pasás de la nota y bajás, la cuerda puede quedar floja en "
                 "la clavija, y al rato se desafina sola. El truco: bajala un poco por debajo de la nota y subí "
                 "despacio hasta llegar. Así queda firme y la afinación dura. Mandáselo a ese amigo que siempre afina "
                 "bajando la cuerda.",
           sub=comun.SUB)


def afinador(tp, w, h, t, ki):
    bueno = t >= TT["truco"]
    if not bueno:
        u = clamp((t - TT["pasas"]) / 1.6)
        val = 0.9 * math.sin(math.pi * min(1, u * 1.4)) if u < 0.7 else lerp(0.25, 0.0, (u - 0.7) / 0.3)
        tit, col = "BAJANDO: queda floja", RED
    else:
        u = smooth(clamp((t - TT["subi"]) / 1.4))
        val = lerp(-0.85, 0.0, u) if t >= TT["subi"] else -0.85
        tit, col = "SUBIENDO: queda firme", GREEN
    tp.text(w / 2, 46, tit, "arialblack", 40, col)
    cx, cy, r = w / 2, 250, 150
    tp.arc(cx, cy, r, 210, 330, 14, (225, 225, 232))
    tp.arc(cx, cy, r, 262, 278, 14, GREEN)
    a = math.radians(-90 + 60 * clamp(val, -1, 1))
    tp.line([(cx, cy), (cx + r * 0.95 * math.cos(a), cy + r * 0.95 * math.sin(a))], 8, NAVY)
    tp.circle(cx, cy, 16, fill=NAVY)
    tp.text(cx, cy - r - 26 + 40, "MI", "arialblack", 30, NAVY)
    arrow = "↓" if not bueno else "↑"
    tp.circle(w - 80, 210, 40, fill=col)
    tp.poly([(w - 80, 180), (w - 102, 210), (w - 58, 210)] if bueno else [(w - 80, 240), (w - 102, 210), (w - 58, 210)], fill=WHITE)
    tp.rect(w - 88, 205 if bueno else 185, w - 72, 235 if bueno else 215, fill=WHITE)


SPEC = dict(
    num=1,
    gancho=[("¿AFINÁS", YEL), ("BAJANDO?", WHITE)],
    gancho_hasta="pasas",
    error=("Error", 0),
    fondos=[(None, 24), ("truco", 10)],
    poses=[("Error", "susto"), ("pasas", "explica"), ("floja", "encoge"), ("truco", "señala_arriba"),
           ("despacio", "explica"), ("firme", "festeja")],
    toca=[("despacio", "Mandaselo", "crema")],
    caras=[("Error", "pasas", "preocupa"), ("floja", "truco", "preocupa"), ("firme", None, "feliz")],
    cards=[
        dict(a="pasas", b="Mandaselo", x=570, y=560, w=620, h=330, ang=-2, shadow=NAVY, draw=afinador),
        tarjeta("firme", "Mandaselo", "Queda firme", "la afinación dura", GREEN, ("check", True), y=860, w=520, s1=38, s2=30),
        cta_card("Mandaselo", "a ese amigo que siempre", "afina bajando la cuerda"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(pasas="pasas", truco="truco", subi=("subi", 0, "exact")))
