"""209 El número del paquete de cuerdas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=209, nombre='El número del paquete de cuerdas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 56),
           texto='¿Qué significa el nueve, cuarenta y dos de tus cuerdas? ¡Es el grosor! La primera mide nueve milésimas de pulgada, y la sexta, cuarenta y dos. Más finitas: más blandas para estirar. Más gruesas: más cuerpo, y más fuerza. Para empezar, nueve o diez va perfecto. ¿Qué usás vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "09 - 42", AC)
    act = int(t * 1.4) % 6
    for i, n in enumerate(("09", "11", "16", "24", "32", "42")):
        y = 105 + i * 43
        on = i == act
        g = 3 + int(n) * 0.42
        tp.line([(105, y), (440, y)], g, (255, 210, 120) if on else (176, 170, 200))
        if i > 2:
            for x in range(110, 440, 9):
                tp.line([(x, y - g / 2), (x + 4, y + g / 2)], 2, (120, 90, 60) if on else (110, 104, 136))
        tp.circle(58, y, 20, fill=(255, 60, 90) if on else (70, 54, 104))
        tp.text(58, y, n, "arialblack", 21, WHITE)


SPEC = P.spec(
    209, "violeta", "blues", ['¿QUÉ SIGNIFICA', 'EL 09 - 42 DE', 'TUS CUERDAS?'], 'primera', 'grosor', '¡EL GROSOR!',
    fondos=[(None, 88), ('primera', 80), ('empezar', 96)],
    poses=[(None, 'señala'), ('grosor', 'festeja'), ('primera', 'explica'), ('finitas', 'explica'), ('gruesas', 'susto'), ('usas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('primera', 'finitas', 'MILÉSIMAS', 'DE PULGADA'), ('finitas', 'empezar', 'FINAS: BLANDAS', 'GRUESAS: CUERPO'), ('empezar', 'usas', 'PARA EMPEZAR:', '09 O 10')],
    preg=('usas', '¿Qué usás', 'vos?'),
    lado='der', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
