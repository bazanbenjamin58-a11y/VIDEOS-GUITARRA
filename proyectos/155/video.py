"""155 Tu primer acorde lleva dos dedos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=155, nombre='Tu primer acorde lleva dos dedos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 62),
           texto='¡Tu primer acorde lleva solo dos dedos! Es Mi menor: mayor y anular juntos, en el traste dos, sobre la quinta y la cuarta cuerda. Y lo mejor: podés tocar las seis cuerdas sin miedo. Con ese acorde ya practicás cualquier ritmo. ¿Cuál fue tu primer acorde?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "MI MENOR", "arialblack", 46, AC)
    P.diagrama(tp, [(5, 2, "2", (225, 45, 55)), (4, 2, "3", (225, 45, 55))], TINTA,
               arriba=[(s, "O", (120, 220, 140)) for s in (6, 3, 2, 1)])
    u = (t * 1.1) % 2
    if u < 0.75:
        x = 130 + u / 0.75 * 5 * 44
        tp.line([(x, 112), (x, 350)], 8, (255, 210, 90))


SPEC = P.spec(
    155, "pizarra", "pop", ['TU PRIMER ACORDE', 'LLEVA SOLO', '2 DEDOS'], 'menor', 'dos', '¡SOLO DOS!',
    fondos=[(None, 88), ('menor', 83), ('ritmo', 87)],
    poses=[(None, 'señala'), ('dos', 'festeja'), ('menor', 'explica'), ('mejor', 'festeja'), ('ritmo', 'explica'), (('cual', 0, 'exact'), 'señala')],
    dibujo=dibujo,
    tarjetas=[('menor', 'mejor', 'MAYOR Y ANULAR', '5ª Y 4ª, TRASTE 2'), ('mejor', 'ritmo', 'SUENAN LAS SEIS', 'CUERDAS SIN MIEDO'), ('ritmo', ('cual', 0, 'exact'), 'YA PODÉS PRACTICAR', 'CUALQUIER RITMO')],
    preg=(('cual', 0, 'exact'), '¿Cuál fue tu', 'primer acorde?'),
    lado='izq', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
