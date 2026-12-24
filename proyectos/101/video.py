"""101 Los trastes se achican — guitarra, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
TT = {}
NEGRO = (14, 16, 24)
MAGENTA = (255, 80, 200)
PALO = (90, 55, 35)
TINTA = WHITE

CFG = dict(num=101, nombre="Los trastes se achican", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Los trastes de tu guitarra no están a la misma distancia… ¡se achican! Cada traste sube medio "
                 "tono, y para eso cada espacio tiene que ser un poquito más corto que el anterior. Por eso cerca "
                 "del cuerpo los dedos quedan más juntos. ¿Vos lo habías notado?",
           sub=dict(comun.SUB, hi=MAGENTA, stroke_col=NEGRO, shadow=NEGRO))


def trastes(tp, w, h, t, ki):
    x0, y0, y1 = 30, 110, 250
    tp.rect(x0, y0, w - 30, y1, fill=PALO, outline=WHITE, w=3, r=8)
    xs = [x0]
    L = (w - 60) / (1 - 2 ** (-8 / 12))
    for n in range(1, 9):
        xs.append(x0 + L * (1 - 2 ** (-n / 12)))
    if t > 1.4:
        tp.rect(xs[0] + 3, y0 + 3, xs[1] - 3, y1 - 3, fill=MAGENTA)
        tp.rect(xs[7] + 3, y0 + 3, xs[8] - 3, y1 - 3, fill=MAGENTA)
    k = smooth(ramp(t, 0.1, 1.4))
    m = int(1 + k * 8)
    for i in range(min(m, len(xs))):
        tp.line([(xs[i], y0), (xs[i], y1)], 6, (220, 220, 230))
    for s_ in range(6):
        y = y0 + 15 + s_ * 22
        tp.line([(x0, y), (w - 30, y)], 2, (200, 200, 200))
    if t > 1.4:
        tp.text(90, 300, "LARGO", "arialblack", 30, MAGENTA)
        tp.text(w - 90, 300, "CORTO", "arialblack", 30, MAGENTA)
    tp.text(w / 2, 60, "SE ACHICAN", "arialblack", 44, MAGENTA)


SPEC = dict(
    num=101, acabado=True, musica="lofi",
    tema=dict(barra=NEGRO, num=MAGENTA, num_txt=NEGRO, gancho_borde=NEGRO, card=(22, 24, 34), borde=MAGENTA,
              tinta=WHITE, estilo="neon", acento=MAGENTA),
    gancho=[("LOS TRASTES", WHITE), ("NO ESTÁN A LA", MAGENTA), ("MISMA DISTANCIA", WHITE)],
    gancho_hasta="sube",
    error="achican",
    sello=("¡SE ACHICAN!", MAGENTA),
    sello_sfx="boom",
    fondos=[(None, 106), ("sube", 111), ("cerca", 88)],
    vivo=True, transicion="barrido", ambiente="notas",
    poses=[(None, "señala"), ("achican", "susto"), ("sube", "explica"), ("cerca", "explica"),
           ("notado", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(trastes, "cerca", x=705, w=480, h=380, y=1050),
        tarjeta("sube", "cerca", "CADA TRASTE", "= MEDIO TONO", MAGENTA, s1=50, s2=46, w=560, h=180),
        tarjeta("cerca", "notado", "CERCA DEL CUERPO", "DEDOS MÁS JUNTOS", MAGENTA, s1=42, s2=42, w=600, h=180),
        pregunta_card("notado", "¿Vos lo", "habías notado?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
