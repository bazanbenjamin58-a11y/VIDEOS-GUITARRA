"""54 Seis millones por una acústica — fórmula nueva: gancho con plata, tarjeta grande desde el cuadro 0, 15-17 s."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import YEL, WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
NEGRO = (18, 18, 22)
ORO = (255, 200, 40)
VERDE = (40, 190, 100)

CFG = dict(num=54, nombre="Seis millones por una acústica", voz="Charon", rate="+6%", max_voz=17.0, max_dur=19.0,
           tail=1.2,
           texto="Seis millones de dólares… por una guitarra acústica. Es la Martin que Kurt Cobain tocó en el "
                 "Unplugged de MTV. En dos mil veinte se subastó por seis millones diez mil dólares: récord mundial. "
                 "¿Vos la tocarías o la guardarías en una vitrina?",
           sub=dict(comun.SUB, hi=ORO, stroke_col=NEGRO, shadow=NEGRO))


def precio(tp, w, h, t, ki):
    k = pop(t, 0.2, 0.4)
    tp.text(w / 2, 62, "US$ 6.010.000", "arialblack", 50 * k, ORO)
    guitar(tp, w / 2, h / 2 + 30, 0.55, -90 + 6 * math.sin(t * 3), "acustica")
    tp.text(w / 2, h - 50, "UNA ACÚSTICA", "arialblack", 38 * k, WHITE)
    for j, (x, y) in enumerate(((60, 150), (w - 60, 170), (70, h - 120), (w - 70, h - 110))):
        tp.text(x, y + 10 * math.sin(t * 5 + j), "$", "arialblack", 44, VERDE)


SPEC = dict(
    num=54,
    acabado=True,
    musica="rock",
    tema=dict(barra=NEGRO, num=ORO, num_txt=NEGRO, gancho_borde=NEGRO, card=(26, 24, 32), borde=ORO, tinta=WHITE,
              estilo="neon", acento=ORO),
    gancho=[("6 MILLONES", ORO), ("POR UNA ACÚSTICA", WHITE)],
    gancho_hasta="Martin",
    error="record",
    sello=("¡RÉCORD!", ORO),
    sello_sfx="chime",
    fondos=[(None, 31), ("Unplugged", 33), ("subasto", 26)],
    poses=[(None, "susto"), ("Martin", "explica"), ("Unplugged", "señala_arriba"), ("subasto", "explica"),
           ("record", "festeja"), ("Vos", "señala")],
    toca=[("Martin", "subasto", "acustica")],
    caras=[("record", None, "feliz")],
    cards=[
        heroe(precio, "Martin", x=705, w=480),
        tarjeta("Unplugged", "subasto", "KURT COBAIN", "MTV UNPLUGGED", ORO, s1=46, s2=40, w=620, h=180),
        tarjeta("subasto", "Vos", "SUBASTA", "2020", ORO, s1=44, s2=56, w=520, h=190),
        pregunta_card("Vos", "¿La tocarías o la", "guardarías en una vitrina?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
