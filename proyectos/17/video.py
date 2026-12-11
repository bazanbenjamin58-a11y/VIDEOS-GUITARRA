"""17 El mástil torcido en 10 segundos — guion de Drive, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=17, nombre="El mástil torcido en 10 segundos", voz="Charon", rate="+8%", max_voz=25.0, max_dur=27.0, tail=1.2,
           texto="¿Cómo sabés si el mástil de una usada está torcido? En diez segundos. Mirá el mástil de costado, "
                 "desde la punta hacia el cuerpo, como apuntando con un rifle. Tiene que verse casi derecho. ¿Una "
                 "curvita la arruina? ¡Error! Eso se arregla ajustando el alma. Pero si está retorcido como una hélice, "
                 "no tiene arreglo barato. Mandáselo a ese amigo que va a comprar una usada sin mirar el mástil.",
           sub=comun.SUB)
WOOD = (150, 95, 52)


def vista(tp, w, h, t, ki):
    """el mástil visto 'con rifle': derecho, curva leve o hélice según el momento"""
    if t < TT["curvita"]:
        modo, tit, col = 0, "Casi derecho", GREEN
    elif t < TT["helice"]:
        modo, tit, col = 1, "Curva leve: se ajusta", YEL
    else:
        modo, tit, col = 2, "Hélice: no tiene arreglo", RED
    tp.text(w / 2, 44, "VISTA DE RIFLE", "arialblack", 44, NAVY)
    # ojo
    ex, ey = 70, 170
    tp.ellipse(ex - 34, ey - 20, ex + 34, ey + 20, fill=WHITE, outline=NAVY, w=4)
    tp.circle(ex + 6, ey, 11, fill=NAVY)
    pts_a, pts_b = [], []
    for i in range(41):
        u = i / 40
        x = 130 + u * (w - 180)
        if modo == 0:
            dy = 0
        elif modo == 1:
            dy = -26 * math.sin(math.pi * u)
        else:
            dy = 30 * math.sin(u * 9 + t * 4)
        th = 16 - 6 * u
        pts_a.append((x, ey + dy - th))
        pts_b.append((x, ey + dy + th))
    tp.poly(pts_a + pts_b[::-1], fill=WOOD, outline=NAVY, w=3)
    tp.line([(ex + 36, ey), (w - 40, ey)], 2, (*col, 200), cap=False)
    tp.text(w / 2, 262, tit, "arialblack", 34, col if col != YEL else (200, 150, 0))


SPEC = dict(
    num=17,
    gancho=[("¿MÁSTIL", YEL), ("TORCIDO?", WHITE)],
    gancho_hasta="diez",
    error=("Error", 0),
    fondos=[(None, 15), ("costado", 11)],
    poses=[("diez", "explica"), ("costado", "señala"), ("derecho", "festeja"), ("curvita", "piensa"),
           ("Error", "susto"), ("arregla", "explica"), ("helice", "encoge")],
    caras=[("curvita", "arregla", "preocupa"), ("helice", "Mandaselo", "preocupa")],
    cards=[
        tarjeta("diez", "costado", "10 SEGUNDOS", "y sabés si está torcido", PINK, ("clock",), s1=44, s2=28),
        dict(a="costado", b="Mandaselo", x=570, y=560, w=620, h=300, ang=2, shadow=NAVY, draw=vista),
        tarjeta("alma", "helice", "Se arregla", "ajustando el alma", GREEN, ("check", True), y=860, w=520, s1=36, s2=32),
        tarjeta("barato", "Mandaselo", "Sin arreglo", "barato", RED, ("check", False), y=860, w=520, s1=36, s2=36),
        cta_card("Mandaselo", "a ese amigo que va a", "comprar una usada"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(curvita="curvita", helice="helice"))
