"""338 El número uno que fue relleno."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=338, nombre='El número uno que fue relleno', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 68),
           texto='¡El tema más famoso de Paco de Lucía salió para rellenar! Al disco Fuente y caudal le faltaba una canción, en mil novecientos setenta y tres. Se pusieron a improvisar en el estudio, sobre una rumba. ¡Así nació Entre dos aguas, y llegó al número uno! ¿Vos improvisás, o no te animás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ENTRE DOS AGUAS", AC)
    g = 7 * math.sin(t * 2.1)
    guitar(tp, 212, 214 + 7 * math.sin(t * 2.1 + 1), 0.48, 76 + g, "criolla")
    for lado, cols in ((0, ((26, 78, 150), (44, 116, 196), (92, 170, 232))), (1, ((14, 96, 84), (26, 140, 118), (92, 206, 170)))):
        for j, c in enumerate(cols):
            if lado == 0:
                y = 138 - j * 17
                pts = [(24 + i * 14.4, y + 9 * math.sin(i * 0.62 + t * (2.4 - 0.4 * j) + j)) for i in range(31)]
                pts = [(x, max(y2, 82 + j * 0)) for x, y2 in pts]
                tp.poly([(24, 76)] + pts + [(456, 76)], fill=c)
            else:
                y = 290 + j * 18
                pts = [(24 + i * 14.4, y + 9 * math.sin(i * 0.58 - t * (2.2 - 0.4 * j) + j)) for i in range(31)]
                tp.poly([(24, 356)] + pts + [(456, 356)], fill=c)
    for j in range(6):
        k = 0.5 + 0.5 * math.sin(t * 6 + j * 1.7)
        tp.circle(56 + (j * 83) % 380, 326 + (j * 11) % 22, 2 + 3 * k, fill=(226, 255, 246))
    P.notas(tp, t, 52, 104, 262, 186, 2, AC, 0.8)


SPEC = P.spec(
    338, "oro", "bossa", ['EL TEMA MÁS', 'FAMOSO DE PACO', 'FUE RELLENO'], 'Al disco', 'rellenar', '¡DE RELLENO!',
    fondos=[(None, 92), ('Se pusieron', 87), ('Asi nacio', 98)],
    poses=[(None, 'señala'), ('rellenar', 'susto'), ('Al disco', 'explica'), ('Se pusieron', 'explica'), ('Asi nacio', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Al disco', 'Se pusieron', 'FUENTE Y CAUDAL,', '1973'), ('Se pusieron', 'Asi nacio', 'IMPROVISARON', 'EN EL ESTUDIO'), ('Asi nacio', 'Vos', 'NÚMERO UNO', 'EN ESPAÑA')],
    preg=('Vos', '¿Vos improvisás,', 'o no te animás?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
