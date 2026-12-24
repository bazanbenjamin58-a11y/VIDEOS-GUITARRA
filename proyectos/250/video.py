"""250 Bach caminó 400 kilómetros."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=250, nombre='Bach caminó 400 kilómetros', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 60),
           texto='¡Caminó cuatrocientos kilómetros para escuchar a un músico! Bach tenía veinte años, y pidió cuatro semanas de permiso en el trabajo. Se fue a pie hasta Lübeck, para oír al organista Buxtehude. Le gustó tanto, que volvió… ¡tres meses tarde! ¿Por quién caminarías tanto vos?')


def dibujo(tp, w, h, t, ki):
    u = min(0.99, 0.893 * t / TT["x"]) if TT else (t * 0.19) % 1
    km = int(400 * min(1, u * 1.12))
    P.tit(tp, w, "%d KM" % km if km < 400 else "¡400 KM!", AC)
    tp.poly([(40, 300), (110, 236), (180, 276), (262, 220), (340, 270), (440, 232), (440, 300)], fill=(196, 226, 214))
    for i in range(6):
        x = 460 - ((i * 86 + t * 74) % 516)
        if 46 < x < 446:
            tp.line([(x, 306), (x, 268)], 8, (120, 78, 46))
            tp.circle(x, 246, 25, fill=((226, 130, 50), (214, 90, 50), (236, 170, 60))[i % 3])
            tp.circle(x - 12, 260, 17, fill=((214, 90, 50), (236, 170, 60), (226, 130, 50))[i % 3])
    tp.rect(36, 304, 452, 356, fill=(206, 178, 130), r=8)
    for i in range(9):
        x = 460 - ((i * 56 + t * 74) % 504)
        if 44 < x < 420:
            tp.line([(x, 332), (x + 22, 332)], 5, (170, 140, 96))
    if u > 0.8:
        z = min(1, (u - 0.8) * 9)
        x = 520 - 128 * z
        if x < 470:
            tp.rect(x - 34, 206, min(452, x + 34), 304, fill=(236, 220, 190), outline=TINTA, w=4)
            tp.poly([(x - 40, 206), (x, 140), (min(452, x + 40), 206)], fill=(170, 80, 56), outline=TINTA, w=4)
            tp.line([(x, 140), (x, 112)], 5, TINTA)
            tp.line([(x - 9, 122), (x + 9, 122)], 5, TINTA)
            tp.rect(x - 11, 260, x + 11, 304, fill=(90, 58, 36), r=10)
    b = 5 * abs(math.sin(t * 8))
    x, y = 190, 334 - b
    a = 26 * math.sin(t * 8)
    for d in (-1, 1):
        tp.line([(x, y - 44), (x + d * a * 0.7, y - 20), (x + d * a - 4, y + 2 + b * (d > 0))], 11, (60, 50, 70))
    tp.rect(x - 20, y - 98, x + 20, y - 38, fill=(150, 50, 56), outline=TINTA, w=4, r=11)
    tp.line([(x + 14, y - 84), (x + 34, y - 60 + a * 0.3)], 10, (150, 50, 56))
    tp.line([(x + 34, y - 104), (x + 36, y + 4)], 6, (120, 78, 46))
    tp.circle(x + 3, y - 118, 21, fill=(240, 196, 158), outline=TINTA, w=3)
    for c, d, r in ((-20, -124, 13), (-22, -106, 12), (-18, -92, 10), (-6, -136, 13), (8, -138, 11)):
        tp.circle(x + c, y + d, r, fill=(246, 244, 238), outline=(200, 196, 188), w=2)
    tp.circle(x + 13, y - 119, 2.8, fill=TINTA)


SPEC = P.spec(
    250, "turquesa", "folk", ['CAMINÓ 400 KM', 'PARA ESCUCHAR', 'A UN MÚSICO'], 'Bach', 'musico', '¡A PIE!',
    fondos=[(None, 85), ('organista', 108), ('volvio', 101)],
    poses=[(None, 'señala'), ('musico', 'susto'), ('Bach', 'explica'), ('pie', 'explica'), ('gusto', 'festeja'), ('volvio', 'susto'), ('Por quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Bach', 'pie', 'BACH, 20 AÑOS:', '4 SEMANAS DE PERMISO'), ('pie', 'gusto', 'A PIE HASTA', 'LÜBECK'), ('gusto', 'Por quien', 'VOLVIÓ', 'TRES MESES TARDE')],
    preg=('Por quien', '¿Por quién', 'caminarías tanto?'),
    lado='der', transicion='barrido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Buxtehude'})
