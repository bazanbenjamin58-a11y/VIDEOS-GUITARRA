"""277 La madera que no se vio nunca más."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=277, nombre='La madera que no se vio nunca más', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 60),
           texto='¡Hicieron arpas con una madera que nunca más se vio! La trajeron en barco desde Ofir, para el templo de Jerusalén. Con ella hicieron barandas, arpas y liras para los cantores. Y la Biblia avisa que madera así no volvió a llegar jamás. ¿Vos sabés de qué madera es tu guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "1 REYES 10:12", AC)
    k = P.paso(t, TT, "x", dur=0.7)
    x, y = 142, 226
    r = 86
    tp.poly([(x, y - r), (x + 150 * (1 - k) + 20, y - r + 12), (x + 150 * (1 - k) + 20, y + r - 12), (x, y + r)], fill=(120, 66, 38), outline=TINTA, w=5)
    tp.circle(x, y, r, fill=(226, 160, 96), outline=TINTA, w=6)
    for i in range(6):
        q = 74 - i * 13
        tp.circle(x + 2 * math.sin(i), y + 2 * math.cos(i * 2), q, outline=(178, 104, 56), w=4)
    tp.line([(x + 6, y + 4), (x + 58, y - 36)], 4, (150, 84, 44))
    tp.line([(x - 4, y + 6), (x - 48, y + 40)], 4, (150, 84, 44))
    f = P.giro(362, 226, 0.92 * k + 0.02, 0)
    if k > 0.05:
        cu = [f(60 - 118 * q / 14 + 0, -118 + 34 * math.sin(math.pi * q / 14) - 18 * (q / 14)) for q in range(15)]
        for i in range(9):
            a = -46 + i * 12
            top = -118 + 34 * math.sin(math.pi * (60 - a) / 118) - 18 * ((60 - a) / 118)
            tp.line([f(a, top), f(a, 100 - (a + 58) * 1.02)], 3, (250, 214, 120) if (i + int(t * 6)) % 4 else WHITE)
        tp.line(cu, 15 * k, (166, 84, 42))
        tp.line([f(-58, -136), f(-58, 112)], 15 * k, (166, 84, 42))
        tp.line([f(-58, 112), f(60, -112)], 20 * k, (196, 108, 56))
        P.notas(tp, t, 330, 440, 200, 90, 3, AC, 0.6 * k)
    tp.text(142, 344, "MADERA DE OFIR", "arialblack", 22, TINTA)


SPEC = P.spec(
    277, "naranja", "milonga", ['UNA MADERA QUE', 'NO SE VIO', 'NUNCA MÁS'], 'barco', 'nunca', '¡NUNCA MÁS!',
    fondos=[(None, 80), ('barco', 131), ('templo', 153)],
    poses=[(None, 'señala'), ('nunca', 'susto'), ('Ofir', 'explica'), ('arpas y', 'festeja'), ('avisa', 'susto'), ('sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('barco', 'arpas y', 'LLEGÓ EN BARCO', 'DESDE OFIR'), ('arpas y', 'avisa', 'ARPAS Y LIRAS PARA', 'LOS CANTORES'), ('avisa', 'sabes', '1 REYES 10:12:', 'NO HUBO MÁS')],
    preg=('sabes', '¿De qué madera', 'es tu guitarra?'),
    lado='der', transicion='barrido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'arpas y'})
