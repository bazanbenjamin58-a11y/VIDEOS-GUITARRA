"""103 La de 12 cuerdas no tiene cuerdas repetidas — guitarra, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
TT = {}
VIOLETA = (55, 30, 90)
LILA = (200, 150, 255)
TINTA = (40, 25, 60)

CFG = dict(num=103, nombre="La guitarra de 12 cuerdas", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="La guitarra de doce cuerdas… ¡no son seis cuerdas repetidas! En los cuatro pares graves, una cuerda "
                 "va afinada una octava más aguda. Los dos pares agudos van iguales. Por eso suena tan brillante, "
                 "como dos guitarras juntas. ¿Vos tocaste alguna de doce?",
           sub=dict(comun.SUB, hi=LILA, stroke_col=VIOLETA, shadow=VIOLETA))


def pares(tp, w, h, t, ki):
    notas = ("MI", "LA", "RE", "SOL", "SI", "MI")
    for i in range(6):
        k = smooth(ramp(t, 0.12 * i, 0.12 * i + 0.4))
        if k <= 0:
            continue
        y = 55 + i * 52
        grave = i < 4
        tp.line([(130, y - 8), (w - 130, y - 8)], 7 if grave else 4, (150, 140, 120))
        tp.line([(130, y + 8), (w - 130, y + 8)], 3 if grave else 4, (150, 140, 120))
        tp.text(70, y, notas[i], "arialblack", 26, TINTA)
        tp.text(w - 65, y, "8ª" if grave else "=", "arialblack", 30, (150, 70, 220) if grave else TINTA)


SPEC = dict(
    num=103, acabado=True, musica="pop",
    tema=dict(barra=VIOLETA, num=LILA, num_txt=VIOLETA, gancho_borde=VIOLETA, card=(248, 244, 255), borde=VIOLETA,
              tinta=TINTA, estilo="cuaderno", acento=(150, 70, 220)),
    gancho=[("LAS 12 CUERDAS", WHITE), ("NO SON 6 CUERDAS", LILA), ("¡REPETIDAS!", WHITE)],
    gancho_hasta="cuatro",
    error="repetidas",
    sello=("¡OCTAVAS!", (150, 70, 220)),
    sello_sfx="chime",
    fondos=[(None, 84), ("cuatro", 107), ("brillante", 113)],
    vivo=True, transicion="circulo", ambiente="luces",
    poses=[(None, "señala"), ("repetidas", "susto"), ("cuatro", "explica"), ("brillante", "festeja"),
           ("tocaste", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(pares, "brillante", x=705, w=480, h=380, y=1050),
        tarjeta("cuatro", "brillante", "4 PARES GRAVES:", "UNA OCTAVA ARRIBA", (150, 70, 220), s1=46, s2=40,
                w=600, h=180),
        tarjeta("brillante", "tocaste", "COMO DOS GUITARRAS", "JUNTAS", (150, 70, 220), s1=42, s2=50, w=600, h=180),
        pregunta_card("tocaste", "¿Tocaste alguna", "de 12 cuerdas?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
