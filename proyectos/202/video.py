"""202 El doble de trabajo con la púa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=202, nombre='El doble de trabajo con la púa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 58),
           texto='¿Tocás siempre con la púa para abajo? ¡Estás haciendo el doble de trabajo! Probá abajo, arriba, abajo, arriba, sin cortar nunca. Se llama púa alternada. Movimientos chiquitos, desde la muñeca. Empezá en una sola cuerda, con cuatro golpes por nota. ¿A qué velocidad llegás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "PÚA ALTERNADA", AC)
    v = 1.6 + 1.4 * (0.5 + 0.5 * math.sin(t * 0.7))
    u = t * v
    y = 185
    P.vibra(tp, 40, 440, y, 6, t, 6, COLOR)
    d = math.sin(u * math.pi * 2)
    P.pua(tp, 240, y - 22 + 34 * d, 1.5, (255, 90, 90), WHITE)
    for i in range(4):
        x = 90 + i * 100
        on = int(u * 2) % 4 == i
        ab = i % 2 == 0
        c = COLOR if on else (90, 96, 118)
        s = 1 if ab else -1
        tp.line([(x, 300 - 26 * s), (x, 300 + 18 * s)], 12, c)
        tp.poly([(x - 22, 300 + 8 * s), (x + 22, 300 + 8 * s), (x, 300 + 38 * s)], fill=c)


SPEC = P.spec(
    202, "cian", "rock", ['¿SIEMPRE PARA', 'ABAJO? HACÉS EL', 'DOBLE DE TRABAJO'], 'Proba', 'doble', '¡EL DOBLE!',
    fondos=[(None, 96), ('Proba', 128), ('Empeza', 82)],
    poses=[(None, 'señala'), ('doble', 'susto'), ('Proba', 'explica'), ('chiquitos', 'explica'), ('Empeza', 'festeja'), ('velocidad', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Proba', 'chiquitos', 'ABAJO, ARRIBA,', 'ABAJO, ARRIBA'), ('chiquitos', 'Empeza', 'MOVIMIENTO CHICO', 'DESDE LA MUÑECA'), ('Empeza', 'velocidad', 'UNA CUERDA, CUATRO', 'GOLPES POR NOTA')],
    preg=('velocidad', '¿A qué velocidad', 'llegás?'),
    lado='izq', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
