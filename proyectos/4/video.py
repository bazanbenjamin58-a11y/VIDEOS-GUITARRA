"""4 Practicar lento te hace más rápido — idea nueva, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=4, nombre="Practicar lento te hace más rápido", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5, tail=1.2,
           texto="¿Para tocar rápido hay que practicar rápido? ¡Error! Si practicás rápido, repetís los errores y se te "
                 "graban. Tocá despacio, con metrónomo, hasta que salga limpio. Después subí la velocidad de a poco. "
                 "Lento y limpio primero; rápido, después. Mandáselo a ese amigo que practica todo a mil.",
           sub=comun.SUB)


def metronomo(tp, w, h, t, ki):
    t0 = TT["subi"]
    bpm = 60 if t < t0 else int(lerp(60, 120, smooth(clamp((t - t0) / 2.0))))
    tp.text(w / 2, 44, "METRÓNOMO", "arialblack", 40, NAVY)
    cx, base = 170, 300
    tp.poly([(cx - 70, base), (cx + 70, base), (cx + 30, 90), (cx - 30, 90)], fill=(150, 95, 52), outline=NAVY, w=4)
    fase = t * bpm / 60 * math.pi
    a = math.radians(28 * math.sin(fase))
    tip = (cx + 170 * math.sin(a), base - 30 - 170 * math.cos(a))
    tp.line([(cx, base - 30), tip], 7, NAVY)
    tp.rect(tip[0] - 14, tip[1] + 30, tip[0] + 14, tip[1] + 50, fill=YEL, r=4)
    tp.text(w - 170, 170, str(bpm), "arialblack", 90, GREEN if bpm > 60 else BLUE)
    tp.text(w - 170, 240, "BPM", "arialblack", 32, NAVY)


SPEC = dict(
    num=4,
    gancho=[("¿PRACTICAR", YEL), ("RÁPIDO?", WHITE)],
    gancho_hasta="practicas",
    error=("Error", 0),
    fondos=[(None, 15), ("despacio", 30)],
    poses=[("Error", "susto"), ("practicas", "explica"), ("graban", "encoge"), ("despacio", "explica"),
           ("subi", "señala_arriba"), ("Lento", "festeja")],
    toca=[("despacio", "Lento", "crema")],
    caras=[("Error", "practicas", "preocupa"), ("graban", "despacio", "preocupa"), ("Lento", None, "feliz")],
    cards=[
        tarjeta("practicas", "despacio", "Rápido y sucio", "los errores se graban", RED, ("check", False), s1=40, s2=30),
        dict(a="despacio", b="Lento", x=570, y=560, w=620, h=330, ang=2, shadow=GREEN, draw=metronomo),
        tarjeta("Lento", "Mandaselo", "Lento y limpio", "rápido, después", GREEN, ("check", True), s1=42, s2=34),
        cta_card("Mandaselo", "a ese amigo que", "practica todo a mil"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(subi=("subi", 0, "exact")))
