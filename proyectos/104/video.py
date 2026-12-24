"""104 La guitarra se escribe una octava más aguda — música, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
TT = {}
PIZARRA = (28, 52, 44)
TIZA = (240, 240, 225)
AMAR = (255, 210, 70)

CFG = dict(num=104, nombre="Se escribe una octava más aguda", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="La música para guitarra se escribe… ¡una octava más aguda de lo que suena! Si no, muchísimas "
                 "notas quedarían debajo del pentagrama, llenas de rayitas. Por eso la clave de sol de guitarra a "
                 "veces lleva un ocho chiquito abajo. ¿Vos leés partitura o tablatura?",
           sub=dict(comun.SUB, hi=AMAR, stroke_col=PIZARRA, shadow=PIZARRA))


def pentagrama(tp, w, h, t, ki):
    for i in range(5):
        y = 110 + i * 26
        tp.line([(40, y), (w - 40, y)], 3, TIZA)
    # clave de sol dibujada
    tp.line([(95, 80), (95, 255)], 6, TIZA)
    tp.arc(95, 190, 30, 0, 360, 6, TIZA)
    tp.arc(108, 100, 18, 180, 450, 6, TIZA)
    tp.circle(88, 255, 10, fill=TIZA)
    tp.text(95, 270, "8", "arialblack", 34, AMAR)
    k = smooth(ramp(t, 0.4, 1.4))
    # nota escrita (arriba) y la que suena (bajando)
    xs = w / 2 + 70
    tp.circle(xs, 175, 15, fill=TIZA)
    tp.line([(xs + 14, 175), (xs + 14, 110)], 4, TIZA)
    yb = 175 + 91 * k
    tp.circle(xs + 110, yb, 15, fill=AMAR)
    for yy in range(240, int(yb) + 14, 26):
        tp.line([(xs + 85, yy), (xs + 135, yy)], 3, AMAR)
    tp.text(xs, 60, "ESCRITA", "arialblack", 24, TIZA)
    tp.text(xs + 80, h - 45, "SUENA", "arialblack", 24, AMAR)


SPEC = dict(
    num=104, acabado=True, musica="lofi",
    tema=dict(barra=PIZARRA, num=AMAR, num_txt=PIZARRA, gancho_borde=PIZARRA, card=(34, 62, 52), borde=AMAR,
              tinta=TIZA, estilo="pizarra", acento=AMAR),
    gancho=[("LA GUITARRA", WHITE), ("SE ESCRIBE", AMAR), ("¡MÁS AGUDA!", WHITE)],
    gancho_hasta="quedarian",
    error="octava",
    sello=("¡UNA OCTAVA!", AMAR),
    sello_sfx="chime",
    fondos=[(None, 107), ("quedarian", 90), ("clave", 91)],
    vivo=True, transicion="fundido", ambiente="notas",
    poses=[(None, "señala"), ("octava", "susto"), ("quedarian", "explica"), ("clave", "explica"),
           ("partitura", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(pentagrama, "clave", x=705, w=480, h=380, y=1050),
        tarjeta("quedarian", "clave", "SI NO, NOTAS", "LLENAS DE RAYITAS", AMAR, s1=48, s2=42, w=580, h=180),
        tarjeta("clave", "partitura", "CLAVE DE SOL", "CON UN 8 ABAJO", AMAR, s1=48, s2=44, w=580, h=180),
        pregunta_card("partitura", "¿Partitura", "o tablatura?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
