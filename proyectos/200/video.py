"""200 Sacá un dedo y suena más lindo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=200, nombre='Sacá un dedo y suena más lindo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 60),
           texto='Sacá un dedo… ¡y el acorde suena más lindo! Hacé La menor, y levantá el anular de la tercera cuerda. Ahora es La menor siete: más abierto, más de canción lenta. Con Do pasa algo parecido: sacá el índice, y es Do mayor siete. ¿Cuál te gusta más?')


def dibujo(tp, w, h, t, ki):
    k = P.ida_vuelta(t, 1.0, 0.35)
    P.tit(tp, w, "LA MENOR" if k < 0.5 else "LA MENOR 7", AC)
    arr = [(6, "X", ROJO), (5, "O", VERDE), (1, "O", VERDE)]
    if k > 0.6:
        arr.append((3, "O", VERDE))
    P.diagrama(tp, [(2, 1, "1", AC), (4, 2, "2", AC)], TINTA, arriba=arr)
    x, y = 130 + 3 * 44 + 118 * k, 115 + 1.5 * 58 - 24 * math.sin(math.pi * k) + 46 * k
    tp.circle(x, y, 22, fill=ROJO)
    tp.text(x, y, "3", "arialblack", 26, WHITE)
    if k > 0.9:
        P.rayos(tp, 262, 90, 18, 28, 8, (255, 190, 60), t, 4)
        tp.text(414, 306, "¡CHAU!", "arialblack", 24, ROJO)


SPEC = P.spec(
    200, "verde", "lofi", ['SACÁ UN DEDO', 'Y SUENA', 'MÁS LINDO'], 'Hace', 'lindo', '¡UN DEDO MENOS!',
    fondos=[(None, 101), ('Hace', 102), ('parecido', 89)],
    poses=[(None, 'señala'), ('lindo', 'festeja'), ('Hace', 'explica'), ('abierto', 'festeja'), ('parecido', 'explica'), ('Cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Hace', 'abierto', 'LA MENOR SIN', 'EL ANULAR'), ('abierto', 'parecido', 'ES LA MENOR 7:', 'MÁS ABIERTO'), ('parecido', 'Cual', 'DO SIN EL ÍNDICE:', 'DO MAYOR 7')],
    preg=('Cual', '¿Cuál te gusta', 'más?'),
    lado='izq', transicion='fundido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
