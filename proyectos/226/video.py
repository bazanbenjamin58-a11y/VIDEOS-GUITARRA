"""226 Una estrella que seguía tomando clases."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=226, nombre='Una estrella que seguía tomando clases', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 60),
           texto='¡Tocaba con Ozzy… y seguía tomando clases! En plena gira, Randy Rhoads abría la guía de teléfonos de cada ciudad, buscaba un profesor de guitarra clásica, y se iba a estudiar. Ya era una estrella, y quería aprender más. ¿Y vos, hace cuánto que no tomás una clase?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LA GUÍA DE CADA CIUDAD", COLOR)
    u = (t * 0.55) % 1
    i = int(t * 0.55) % 3
    tp.poly([(60, 96), (420, 96), (420, 356), (60, 356)], fill=(200, 160, 30), outline=(70, 56, 10), w=5)
    tp.rect(72, 90, 408, 344, fill=(255, 222, 92), outline=(90, 72, 14), w=3)
    tp.text(240, 116, "PROFESORES", "arialblack", 30, (60, 46, 10))
    tp.line([(240, 138), (240, 336)], 3, (150, 122, 40))
    for c in (0, 1):
        for j in range(7):
            x, y = 88 + c * 164, 152 + j * 27
            tp.line([(x, y), (x + 78 + (j * 31 + c * 17) % 34, y)], 6, (120, 98, 34))
            tp.line([(x + 122, y), (x + 138, y)], 6, (150, 122, 40))
    c, j = ((0, 2), (1, 4), (0, 5))[i]
    x, y = 88 + c * 164, 152 + j * 27
    k = smooth(min(1, u * 3))
    tp.rect(x - 8, y - 17, x - 8 + 156 * k, y + 17, fill=(255, 90, 70), r=6)
    if k > 0.8:
        tp.text(x + 70, y, "GUITARRA", "arialblack", 23, WHITE)
    px, py = x + 120 - 40 * k + 5 * math.sin(t * 9), y + 26
    if u < 0.8:
        tp.poly([(px, py), (px + 15, py + 6), (px + 60, py + 74), (px + 34, py + 92), (px - 4, py + 18)], fill=(240, 192, 152), outline=(40, 30, 24), w=4)
    if u > 0.86:
        q = (u - 0.86) / 0.14
        tp.poly([(408 - 336 * q, 90 - 14 * math.sin(q * 3.14)), (408, 90), (408, 344), (408 - 336 * q, 344 + 10 * math.sin(q * 3.14))], fill=(255, 236, 150), outline=(90, 72, 14), w=3)


SPEC = P.spec(
    226, "lima", "epica", ['TOCABA CON OZZY', 'Y SEGUÍA', 'TOMANDO CLASES'], 'gira', 'clases', '¡CLASES!',
    fondos=[(None, 82), ('buscaba', 115), ('estrella', 103)],
    poses=[(None, 'señala'), ('clases', 'susto'), ('gira', 'explica'), ('buscaba', 'explica'), ('estrella', 'festeja'), ('cuanto', 'señala')],
    dibujo=dibujo,
    tarjetas=[('gira', 'buscaba', 'RANDY RHOADS', 'EN PLENA GIRA'), ('buscaba', 'estrella', 'BUSCABA PROFE', 'EN CADA CIUDAD'), ('estrella', 'cuanto', 'YA ERA FAMOSO', 'Y QUERÍA MÁS')],
    preg=('cuanto', '¿Hace cuánto no', 'tomás una clase?'),
    lado='izq', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
