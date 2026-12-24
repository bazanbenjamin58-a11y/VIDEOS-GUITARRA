"""312 La guitarra de siete cuerdas de Compay."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=312, nombre='La guitarra de siete cuerdas de Compay', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 74),
           texto='¡Inventó una guitarra de siete cuerdas, y el mundo lo descubrió a los ochenta y nueve! Compay Segundo juntó la guitarra con el tres cubano, y la llamó armónico. Tocó toda la vida en Cuba, hasta que llegó Buena Vista Social Club. ¿Vos qué cuerda le agregarías a la tuya?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡UNA MÁS!", AC)
    tp.rect(48, 92, 432, 356, fill=(198, 128, 66), outline=TINTA, w=5, r=18)
    for i in range(6):
        tp.line([(60, 116 + i * 44), (420, 120 + i * 44 + 4 * math.sin(i))], 2, (180, 112, 54))
    cx, cy = 240, 216
    for r, c in ((94, (120, 70, 34)), (88, (240, 206, 140)), (78, (120, 70, 34)), (70, (40, 24, 16))):
        tp.circle(cx, cy, r, fill=c)
    n = int(t * 3) % 7
    for i in range(7):
        x = 171 + i * 23
        nueva = i == 3
        a = 5 * (1 - (t * 3) % 1) if i == n else 0
        col = (255, 92, 40) if nueva else (250, 240, 214)
        tp.line([(x + a * math.sin(math.pi * k / 20) * math.sin(t * 50 + k * 0.6), 94 + 258 * k / 20) for k in range(21)], 6 if nueva else 4, col)
    tp.rect(150, 318, 330, 340, fill=(74, 42, 24), outline=TINTA, w=4, r=5)
    p = 1 + 0.1 * math.sin(t * 6)
    tp.circle(376, 140, 36 * p, fill=(255, 92, 40), outline=TINTA, w=5)
    tp.text(376, 140, "7", "arialblack", 42 * p, WHITE)
    tp.ellipse(60, 154, 168, 184, fill=(250, 240, 214), outline=TINTA, w=4)
    tp.poly([(82, 168), (86, 128), (100, 118), (114, 124), (128, 118), (142, 128), (146, 168)], fill=(250, 240, 214), outline=TINTA, w=4)
    tp.poly([(83, 166), (84, 152), (144, 152), (145, 166)], fill=(30, 30, 40))


SPEC = P.spec(
    312, "naranja", "bossa", ['INVENTÓ UNA', 'GUITARRA DE', '7 CUERDAS'], 'Compay', 'ochenta', '¡A LOS 89!',
    fondos=[(None, 92), ('Toco', 98), ('hasta', 91)],
    poses=[(None, 'señala'), ('ochenta', 'susto'), ('Compay', 'explica'), ('Toco', 'explica'), ('Buena', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Compay', 'Toco', 'GUITARRA + TRES', '= ARMÓNICO'), ('Toco', 'hasta', 'UNA VIDA ENTERA', 'TOCANDO EN CUBA'), ('hasta', 'Vos', 'BUENA VISTA', 'SOCIAL CLUB')],
    preg=('Vos', '¿Qué cuerda', 'le agregarías?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
