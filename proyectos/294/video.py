"""294 La leyenda que limpiaba la casa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=294, nombre='La leyenda que limpiaba la casa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 62),
           texto='¡Trabajaba limpiando la casa de unos músicos, y la leyenda era ella! Elizabeth Cotten había escrito Freight Train cuando era una nena. Dejó la guitarra muchos años, hasta que en esa casa la escucharon tocar… ¡al revés, porque era zurda! Con más de noventa, ganó un Grammy. ¿Conocías su historia?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "FREIGHT TRAIN", AC)
    b = 2.5 * abs(math.sin(t * 9))
    for i in range(12):
        x = (i * 44 - t * 150) % 528 - 30
        if 26 <= x <= 434:
            tp.line([(x, 326), (x + 20, 326)], 9, (150, 104, 60))
    tp.line([(26, 316), (454, 316)], 6, TINTA)
    for k, c in enumerate(((60, 110, 150), (196, 130, 50))):
        x = 30 + k * 116
        tp.rect(x, 214 + b, x + 102, 288 + b, fill=c, outline=TINTA, w=5, r=4)
        for m in range(3):
            tp.line([(x + 26 + m * 26, 218 + b), (x + 26 + m * 26, 284 + b)], 3, TINTA)
        tp.line([(x + 102, 278 + b), (x + 116, 278 + b)], 7, TINTA)
        for dx in (24, 78):
            tp.circle(x + dx, 298, 16, fill=(70, 60, 56), outline=TINTA, w=4)
    tp.rect(262, 176 + b, 330, 288 + b, fill=AC, outline=TINTA, w=5, r=4)
    tp.rect(276, 192 + b, 316, 228 + b, fill=(255, 230, 160), outline=TINTA, w=4)
    tp.rect(252, 164 + b, 340, 180 + b, fill=TINTA, r=4)
    tp.rect(328, 218 + b, 432, 288 + b, fill=(60, 56, 62), outline=TINTA, w=5, r=14)
    tp.poly([(386, 218 + b), (380, 176 + b), (416, 176 + b), (410, 218 + b)], fill=(60, 56, 62), outline=TINTA, w=5)
    tp.poly([(430, 288 + b), (458, 306), (430, 306)], fill=AC, outline=TINTA, w=4)
    for dx, r in ((296, 20), (354, 20), (404, 20)):
        tp.circle(dx, 294, r, fill=(150, 60, 40), outline=TINTA, w=5)
        q = t * 8
        tp.line([(dx - r * 0.7 * math.cos(q), 294 - r * 0.7 * math.sin(q)), (dx + r * 0.7 * math.cos(q), 294 + r * 0.7 * math.sin(q))], 4, TINTA)
    for j in range(5):
        u = (t * 0.4 + j / 5) % 1
        P.nota(tp, 398 - 300 * u, 164 - 30 * math.sin(u * 2.2) + 6 * math.sin(t * 4 + j), 0.55 + 0.35 * u, P.lerp3(AC, CARD, max(0, u - 0.55) * 2))


SPEC = P.spec(
    294, "lacre", "folk", ['LIMPIABA LA CASA', 'Y LA LEYENDA', 'ERA ELLA'], 'Elizabeth', 'ella', '¡ERA ELLA!',
    fondos=[(None, 114), ('Elizabeth', 97), ('noventa', 91)],
    poses=[(None, 'señala'), ('ella', 'susto'), ('Elizabeth', 'explica'), ('escucharon', 'explica'), ('noventa', 'festeja'), ('Conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Elizabeth', 'Dejo', 'FREIGHT TRAIN:', 'LA ESCRIBIÓ DE NENA'), ('Dejo', 'noventa', 'ZURDA: TOCABA', 'AL REVÉS'), ('noventa', 'Conocias', 'GRAMMY CON', 'MÁS DE 90 AÑOS')],
    preg=('Conocias', '¿Conocías', 'su historia?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
