"""343 Tres hermanos y veinticinco países."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=343, nombre='Tres hermanos y veinticinco países', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡Tres hermanos de Guatemala pusieron a cantar a más de veinticinco países! Josh, Luis y Samy Morales arrancaron en el año dos mil, en la ciudad de San Marcos. Así nació Miel San Marcos. Hoy sus canciones se cantan en iglesias de todo el continente. ¿Qué tema de ellos tocás vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TRES HERMANOS", AC, m=42)
    for i in range(8):
        for j in range(4):
            x = 44 + i * 56 + (28 if j % 2 else 0)
            y = 110 + j * 48
            if 50 < x < 432:
                k = 0.5 + 0.5 * math.sin(t * 2.4 + i * 0.8 - j)
                tp.poly([(x + 29 * math.cos(math.radians(60 * q + 30)), y + 29 * math.sin(math.radians(60 * q + 30))) for q in range(6)], fill=P.lerp3((255, 236, 190), (255, 196, 74), k), outline=(236, 160, 40), w=3)
    tp.rect(24, 330, 456, 356, fill=(112, 62, 24))
    b = 4 * abs(math.sin(t * 5))
    P.monigote(tp, 104, 338 - b, 1.2, (40, 60, 110), pelo=(34, 24, 20), brazos=(70, 40), boca=0.3)
    guitar(tp, 112, 290 - b, 0.23, 58, "acustica")
    P.monigote(tp, 240, 338 - b, 1.3, (200, 50, 50), pelo=(34, 24, 20), brazos=(150 + 14 * math.sin(t * 5), 60), boca=0.6 + 0.4 * abs(math.sin(t * 8)))
    tp.line([(284, 244 - b), (262, 226 - b)], 9, (40, 42, 52))
    tp.circle(262, 224 - b, 9, fill=(150, 156, 170), outline=TINTA, w=3)
    P.monigote(tp, 374, 338 - b, 1.2, (60, 130, 90), pelo=(34, 24, 20), brazos=(60 + 40 * math.sin(t * 10), 60 - 40 * math.sin(t * 10)), boca=0.3)
    for dx, r, c in ((-26, 26, (226, 60, 60)), (28, 26, (226, 60, 60))):
        tp.ellipse(374 + dx - r, 276, 374 + dx + r, 296, fill=WHITE, outline=TINTA, w=4)
        tp.rect(374 + dx - r, 286, 374 + dx + r, 318, fill=c, outline=TINTA, w=4, r=4)


SPEC = P.spec(
    343, "naranja", "pop", ['TRES HERMANOS,', '25 PAÍSES Y UNA', 'SOLA BANDA'], 'Josh', 'veinticinco', '¡25 PAÍSES!',
    fondos=[(None, 103), ('Asi nacio', 139), ('Hoy sus', 91)],
    poses=[(None, 'señala'), ('veinticinco', 'susto'), ('Josh', 'explica'), ('Asi nacio', 'explica'), ('Hoy sus', 'festeja'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Josh', 'Asi nacio', 'SAN MARCOS,', 'GUATEMALA, 2000'), ('Asi nacio', 'Hoy sus', 'NACE MIEL', 'SAN MARCOS'), ('Hoy sus', 'Que tema', 'SE CANTAN EN', 'TODO EL CONTINENTE')],
    preg=('Que tema', '¿Qué tema de ellos', 'tocás vos?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
