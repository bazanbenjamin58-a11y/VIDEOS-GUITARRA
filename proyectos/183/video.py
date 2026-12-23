"""183 Se llamaba huevos revueltos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=183, nombre='Se llamaba huevos revueltos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 58),
           texto='Una de las canciones más versionadas del mundo… ¡se llamaba Huevos Revueltos! Paul McCartney soñó la melodía, se despertó, y la tocó en el piano. Como no tenía letra, le cantaba eso. Y preguntó durante semanas si ya existía. Era Yesterday. ¿Alguna vez soñaste una canción?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "HUEVOS REVUELTOS", AC)
    tp.ellipse(70, 232, 360, 340, fill=(52, 56, 70), outline=(26, 28, 38), w=6)
    tp.line([(350, 282), (452, 262)], 22, (26, 28, 38))
    b = 1 + 0.04 * math.sin(t * 5)
    for x, y, r in ((150, 280, 46), (205, 292, 50), (262, 276, 44), (205, 262, 42)):
        tp.ellipse(x - r * 1.15 * b, y - r * 0.62, x + r * 1.15 * b, y + r * 0.62, fill=(255, 238, 190))
    for x, y, r in ((170, 276, 24), (232, 286, 27), (262, 266, 18), (200, 258, 16)):
        tp.ellipse(x - r * 1.2, y - r * 0.7, x + r * 1.2, y + r * 0.7, fill=(255, 200, 60))
    for j in range(3):
        u = (t * 0.5 + j / 3) % 1
        x = 130 + j * 80
        tp.line([(x + 9 * math.sin(k * 0.8 + t * 3), 220 - 90 * u - k * 6) for k in range(7)], 5, (190, 200, 220))
    P.notas(tp, t, 90, 340, 215, 85, 3, ROJO, 0.75)


SPEC = P.spec(
    183, "azul", "pop", ['ESTE CLÁSICO', 'SE LLAMABA', 'HUEVOS REVUELTOS'], 'Paul', 'huevos', '¿¡HUEVOS!?',
    fondos=[(None, 99), ('Paul', 90), ('pregunto', 102)],
    poses=[(None, 'señala'), ('huevos', 'susto'), ('Paul', 'explica'), ('pregunto', 'explica'), ('Yesterday', 'festeja'), ('sonaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Paul', 'letra', 'SOÑÓ LA MELODÍA', 'COMPLETA'), ('letra', 'pregunto', 'SIN LETRA, CANTABA', 'CUALQUIER COSA'), ('pregunto', 'sonaste', 'CREÍA QUE YA', 'EXISTÍA')],
    preg=('sonaste', '¿Soñaste alguna', 'canción?'),
    lado='der', transicion='fundido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
