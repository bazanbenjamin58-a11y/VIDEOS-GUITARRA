"""286 La guitarra que se toca acostada."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=286, nombre='La guitarra que se toca acostada', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 62),
           texto='¡Esta guitarra se toca acostada, y sin apretar las cuerdas! Cuentan que un chico hawaiano, Joseph Kekuku, levantó un tornillo del piso, lo deslizó por las cuerdas, y sonó como un llanto. Después lo cambió por una barra de acero, ¡y así nació la steel guitar! ¿La escuchaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "STEEL GUITAR", AC, m=40)
    xb = 262 + 96 * math.sin(t * 1.5)
    tp.poly([(64, 176), (428, 164), (444, 178), (444, 262), (428, 276), (64, 264), (28, 250), (28, 190)], fill=(168, 96, 48), outline=TINTA, w=5)
    tp.rect(96, 178, 388, 262, fill=(74, 44, 28))
    for i in range(8):
        tp.line([(112 + i * 36, 180), (112 + i * 36, 260)], 4, (226, 214, 180))
    tp.rect(396, 176, 412, 264, fill=(214, 216, 224), outline=TINTA, w=3)
    for i in range(6):
        y = 188 + i * 13
        tp.line([(48, y), (xb, y)], 2.6, (238, 224, 186))
        P.vibra(tp, xb, 404, y, 4.5, t + i, 2.6, (255, 246, 214))
        tp.circle(44, y, 5, fill=(214, 216, 224))
    tp.rect(xb - 12, 162, xb + 12, 282, fill=(172, 180, 194), outline=TINTA, w=4, r=5)
    for k in range(5):
        tp.line([(xb - 11, 214 + k * 13), (xb + 11, 208 + k * 13)], 3, (112, 120, 136))
    tp.poly([(xb - 26, 162), (xb - 26, 144), (xb - 13, 134), (xb + 13, 134), (xb + 26, 144), (xb + 26, 162)], fill=(196, 202, 214), outline=TINTA, w=4)
    P.notas(tp, t, 60, 420, 146, 106, 4, AC, 0.6)
    for j in range(3):
        y = 320 + j * 16
        tp.line([(34 + i * 12, y + 5 * math.sin(i * 0.8 + t * 3 + j)) for i in range(35)], 6, P.lerp3(AC, CARD, 0.2 + 0.22 * j))


SPEC = P.spec(
    286, "turquesa", "bossa", ['SE TOCA ACOSTADA', 'Y SIN APRETAR', 'LAS CUERDAS'], 'Cuentan', 'apretar', '¡ACOSTADA!',
    fondos=[(None, 92), ('tornillo', 133), ('barra', 130)],
    poses=[(None, 'señala'), ('apretar', 'susto'), ('Cuentan', 'explica'), ('tornillo', 'explica'), ('nacio', 'festeja'), ('escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Cuentan', 'tornillo', 'HAWÁI,', 'FINES DE 1800'), ('tornillo', 'Despues', 'UN TORNILLO', 'SOBRE LAS CUERDAS'), ('Despues', 'escuchaste', 'NACIÓ LA', 'STEEL GUITAR')],
    preg=('escuchaste', '¿La escuchaste', 'alguna vez?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
