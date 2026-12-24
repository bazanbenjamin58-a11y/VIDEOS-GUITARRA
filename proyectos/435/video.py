"""435 La marcha que se vendió por monedas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=435, nombre='La marcha que se vendió por monedas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡Escribió una de las marchas más famosas del país, y la vendió por monedas! Cayetano Silva era uruguayo, tocaba el violín, y en mil novecientos uno compuso San Lorenzo, en Venado Tuerto. Hoy suena en todos los actos… ¡y él murió en la pobreza! ¿La cantaste en la escuela?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "MARCHA SAN LORENZO", AC, m=37)
    B = (58, 32, 18)
    tp.rect(40, 84, 440, 356, fill=(250, 236, 200), outline=(150, 110, 60), w=3)
    tp.poly([(42, 208), (90, 200), (140, 197), (190, 201), (240, 204), (290, 198), (340, 195), (390, 199), (438, 206), (438, 236), (42, 236)], fill=(170, 190, 120))
    tp.rect(42, 232, 438, 300, fill=(222, 196, 140))
    s = (t * 34) % 74
    for i in range(7):
        x = 24 + i * 74 - s + 37
        if not 66 < x < 414:
            continue
        k = i + int(t * 34 // 74)
        p = math.sin(t * 9 + k * math.pi)
        for d in (-1, 1):
            tp.line([(x, 262), (x + d * 9 * p, 292)], 9, (36, 50, 96))
            tp.line([(x + d * 9 * p, 292), (x + d * 9 * p + 5, 293)], 8, B)
        tp.rect(x - 15, 216, x + 15, 266, fill=(30, 60, 130), outline=B, w=3, r=6)
        for d in (226, 240, 254):
            tp.line([(x - 9, d), (x + 9, d)], 3, (240, 200, 90))
        tp.circle(x, 200, 14, fill=(236, 190, 150), outline=B, w=3)
        tp.rect(x - 13, 168, x + 13, 192, fill=(30, 60, 130), outline=B, w=3, r=3)
        tp.line([(x, 168), (x, 156)], 6, (206, 40, 50))
        if k % 3 == 0:
            tp.line([(x + 6, 206), (x + 40, 200)], 7, (222, 170, 60))
            tp.poly([(x + 38, 192), (x + 54, 184), (x + 54, 216), (x + 38, 208)], fill=(240, 190, 80), outline=B, w=2)
        elif k % 3 == 1:
            tp.ellipse(x + 2, 232, x + 38, 262, fill=(250, 244, 230), outline=B, w=3)
            tp.line([(x + 34, 214), (x + 22, 232 + 6 * abs(p))], 4, B)
        else:
            tp.line([(x + 6, 208), (x + 34, 206)], 5, (60, 44, 40))
    P.notas(tp, t, 70, 400, 160, 92, 5, AC, 0.62)
    tp.rect(42, 298, 438, 354, fill=(150, 98, 54), outline=B, w=4)
    tp.rect(58, 306, 214, 346, fill=(255, 250, 236), outline=B, w=3, r=4)
    for i in range(4):
        tp.line([(66, 314 + i * 8), (206, 314 + i * 8)], 2, (150, 130, 100))
    for i in range(6):
        x, y = 78 + i * 23, 334 - (i * 5 % 4) * 6
        tp.ellipse(x - 5, y - 4, x + 5, y + 4, fill=B)
        tp.line([(x + 5, y), (x + 5, y - 17)], 2.4, B)
    tp.line([(226, 326), (262, 326)], 6, (250, 236, 200))
    tp.poly([(262, 315), (278, 326), (262, 337)], fill=(250, 236, 200))
    for i in range(5):
        u = (t * 0.9 - i * 0.16) % 2.2
        y = 338 - 62 * max(0, 1 - u / 0.3) if u < 0.3 else 338
        tp.ellipse(290 + i * 27, y - 13, 316 + i * 27, y + 7, fill=(240, 196, 80), outline=B, w=3)
        tp.text(303 + i * 27, y - 3, "$", "arialblack", 14, B)


SPEC = P.spec(
    435, "lacre", "epica", ['VENDIÓ SU', 'MARCHA FAMOSA', 'POR MONEDAS'], 'Cayetano', 'monedas', '¡POR MONEDAS!',
    fondos=[(None, 138), ('compuso', 98), ('actos', 147)],
    poses=[(None, 'señala'), ('monedas', 'susto'), ('Cayetano', 'explica'), ('compuso', 'explica'), ('actos', 'festeja'), ('cantaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Cayetano', 'compuso', 'CAYETANO SILVA,', 'VIOLINISTA URUGUAYO'), ('compuso', 'actos', 'VENADO TUERTO,', 'SANTA FE, 1901'), ('actos', 'cantaste', 'MURIÓ POBRE,', 'EN 1920')],
    preg=('cantaste', '¿La cantaste en', 'la escuela?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
