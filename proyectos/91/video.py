"""91 El doble punto del traste 12 — fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
NEGRO = (16, 18, 26)
VERDE = (60, 230, 140)
CREMA = (245, 236, 210)
TINTA = (25, 30, 45)

CFG = dict(num=91, nombre="El doble punto del traste 12", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Mirá el mástil de tu guitarra: ¿por qué en el traste doce hay dos puntos? ¡Porque ahí la cuerda "
                 "queda justo a la mitad! Esa nota es la misma que al aire, una octava más aguda. Desde ahí, todo se "
                 "repite. ¿Lo sabías?",
           sub=dict(comun.SUB, hi=VERDE, stroke_col=NEGRO, shadow=NEGRO))


def doce(tp, w, h, t, ki):
    x0, x1, y0, y1 = 30, w - 30, 110, 250
    tp.rect(x0, y0, x1, y1, fill=(120, 70, 35), outline=TINTA, w=3, r=8)
    n = 13
    xs = [x0 + (x1 - x0) * (1 - 2 ** (-i / 12)) * 2 for i in range(n + 1)]
    for i, x in enumerate(xs):
        if x <= x1:
            tp.line([(x, y0), (x, y1)], 5 if i else 10, (210, 210, 215))
    ym = (y0 + y1) / 2
    for f in (3, 5, 7, 9):
        tp.circle((xs[f - 1] + xs[f]) / 2, ym, 9, fill=CREMA)
    xc = (xs[11] + xs[12]) / 2
    p = 1 + 0.25 * math.sin(t * 8)
    tp.circle(xc, ym - 32, 10 * p, fill=VERDE)
    tp.circle(xc, ym + 32, 10 * p, fill=VERDE)
    for k in range(6):
        y = y0 + 14 + k * 22
        tp.line([(x0, y), (x1, y)], 2 + k * 0.5, (230, 230, 230))
    tp.text(xc, y0 - 40, "12", "arialblack", 46, VERDE)
    k = smooth(ramp(t, 0.3, 1.4))
    tp.line([(x0, y1 + 50), (x0 + (xs[12] - x0) * k, y1 + 50)], 10, VERDE)
    tp.text((x0 + xs[12]) / 2, y1 + 95, "MITAD DE LA CUERDA", "arialblack", 30, CREMA)


SPEC = dict(
    num=91, acabado=True, musica="lofi",
    tema=dict(barra=NEGRO, num=VERDE, num_txt=NEGRO, gancho_borde=NEGRO, card=(22, 26, 36), borde=VERDE, tinta=WHITE,
              estilo="neon", acento=VERDE),
    gancho=[("EN EL TRASTE 12", WHITE), ("HAY DOS PUNTOS", VERDE), ("¿POR QUÉ?", WHITE)],
    gancho_hasta="Esa",
    error="mitad",
    sello=("¡LA MITAD!", VERDE),
    sello_sfx="boom",
    fondos=[(None, 56), ("Esa", 7), ("Desde", 38)],
    poses=[(None, "señala"), ("mitad", "festeja"), ("Esa", "explica"), ("Desde", "explica"), ("sabias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(doce, "Desde", x=660, w=560, h=400, y=1050),
        tarjeta("Esa", "Desde", "TRASTE 12", "= UNA OCTAVA", VERDE, s1=50, s2=44, w=560, h=180),
        tarjeta("Desde", "sabias", "DEL 13 EN ADELANTE", "SE REPITE TODO", VERDE, s1=42, s2=40, w=600, h=180),
        pregunta_card("sabias", "¿Lo sabías?", "Contame abajo"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
