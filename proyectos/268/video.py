"""268 Vos sí tenés oído."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=268, nombre='Vos sí tenés oído', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡Dejá de decir que no tenés oído! La sordera musical de verdad la tienen una o dos personas de cada cien. Si te das cuenta cuando alguien desafina, tu oído funciona. Lo que falta es práctica: cantá una nota, y buscala en la guitarra. ¿Probás ahora?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "98 DE CADA 100", AC)
    n = min(100, int((t % 4.2) * 46))
    for i in range(100):
        x, y = 60 + (i % 10) * 40, 96 + (i // 10) * 27.5
        mal = i in (37, 74)
        c = (206, 212, 208) if i >= n else ((170, 176, 174) if mal else (AC, COLOR, (240, 170, 50), (60, 140, 220))[(i * 7) % 4])
        b = 2.4 * math.sin(t * 6 + i * 0.7) if i < n and not mal else 0
        tp.circle(x, y - 6 - b, 6, fill=c)
        tp.rect(x - 9, y + 1 - b, x + 9, y + 13 - b, fill=c, r=6)
        if mal and i < n:
            tp.line([(x + 9, y - 13), (x + 17, y - 5)], 3, ROJO)
            tp.line([(x + 17, y - 13), (x + 9, y - 5)], 3, ROJO)


SPEC = P.spec(
    268, "verde", "pop", ['DEJÁ DE DECIR', 'QUE NO TENÉS', 'OÍDO'], 'sordera', 'oido', '¡SÍ TENÉS!',
    fondos=[(None, 99), ('sordera', 111), ('falta', 86)],
    poses=[(None, 'señala'), ('oido', 'susto'), ('sordera', 'explica'), ('desafina', 'festeja'), ('falta', 'explica'), ('Probas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('sordera', 'desafina', 'SOLO 1 O 2', 'DE CADA 100'), ('desafina', 'falta', 'SI NOTÁS QUE DESAFINA,', 'TU OÍDO ANDA'), ('falta', 'Probas', 'CANTÁ UNA NOTA', 'Y BUSCALA')],
    preg=('Probas', '¿Probás', 'ahora?'),
    lado='izq', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
