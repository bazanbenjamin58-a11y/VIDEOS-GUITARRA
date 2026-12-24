"""342 La tormenta que terminó en canción."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=342, nombre='La tormenta que terminó en canción', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡Una tormenta inspiró Cuán grande es Él! En mil ochocientos ochenta y cinco, el sueco Carl Boberg volvía a su casa, y lo agarraron los truenos. Cuando paró, abrió la ventana: la bahía estaba quieta, y sonaban campanas. Esa noche escribió la letra. ¿Qué tormenta te hizo cantar a vos?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "DESPUÉS, LA CALMA" if u > 0.6 else "PRIMERO, EL TRUENO", AC, m=40)
    cielo = P.lerp3((70, 84, 120), (160, 218, 250), u)
    tp.rect(24, 84, 456, 270, fill=cielo)
    if u > 0.3:
        r = 34 * min(1, (u - 0.3) / 0.6)
        P.rayos(tp, 372, 136, r + 6, r + 18, 12, (255, 206, 80), t, 5)
        tp.circle(372, 136, r, fill=(255, 214, 90))
    tp.rect(24, 262, 456, 356, fill=P.lerp3((38, 60, 96), (74, 154, 206), u))
    for j in range(3):
        y = 280 + j * 26
        a = 10 - 8 * u
        tp.line([(30 + i * 14, y + a * math.sin(i * 0.8 + t * 4 + j * 2)) for i in range(31)], 4, P.lerp3((90, 120, 160), (190, 230, 250), u))
    tp.poly([(24, 268), (24, 214), (96, 196), (178, 222), (232, 268)], fill=P.lerp3((40, 70, 60), (96, 176, 96), u))
    x, y = 116, 204
    tp.rect(x - 26, y - 36, x + 26, y + 14, fill=(250, 246, 236), outline=TINTA, w=4)
    tp.poly([(x - 34, y - 34), (x, y - 62), (x + 34, y - 34)], fill=(200, 70, 60), outline=TINTA, w=4)
    tp.rect(x + 14, y - 92, x + 40, y + 14, fill=(250, 246, 236), outline=TINTA, w=4)
    tp.poly([(x + 9, y - 90), (x + 27, y - 116), (x + 45, y - 90)], fill=(200, 70, 60), outline=TINTA, w=4)
    q = 0.5 * math.sin(t * 6) * u
    tp.poly([(x + 27 + 9 * math.sin(q) - 7, y - 64), (x + 27, y - 82), (x + 27 + 9 * math.sin(q) + 7, y - 64)], fill=(255, 200, 60), outline=TINTA, w=2)
    if u < 0.5:
        for dx, dy, r in ((210, 124, 24), (246, 120, 32), (286, 122, 29), (322, 128, 22)):
            tp.circle(dx, dy, r, fill=(48, 56, 80))
        for i in range(26):
            k = (t * 2.4 + i * 0.137) % 1
            gx = 40 + (i * 47) % 400
            tp.line([(gx, 142 + 116 * k), (gx - 6, 156 + 116 * k)], 3, (170, 196, 230))
        if (t * 1.7) % 1 < 0.45:
            tp.poly([(276, 134), (250, 190), (272, 190), (246, 252), (306, 176), (280, 176), (300, 134)], fill=(255, 230, 110), outline=(255, 250, 220), w=3)
    else:
        P.notas(tp, t, 190, 320, 220, 128, 3, WHITE, 0.8)


SPEC = P.spec(
    342, "azul", "folk", ['UNA TORMENTA', 'INSPIRÓ ESTA', 'CANCIÓN'], 'En mil', 'tormenta', '¡CON TRUENOS!',
    fondos=[(None, 85), ('Cuando paro', 105), ('Esa noche', 101)],
    poses=[(None, 'señala'), ('tormenta', 'susto'), ('En mil', 'explica'), ('Cuando paro', 'explica'), ('Esa noche', 'festeja'), ('Que tormenta', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En mil', 'Cuando paro', 'CARL BOBERG,', 'SUECIA, 1885'), ('Cuando paro', 'Esa noche', 'CALMA, Y', 'CAMPANAS DE FONDO'), ('Esa noche', 'Que tormenta', 'CUÁN GRANDE', 'ES ÉL')],
    preg=('Que tormenta', '¿Qué tormenta', 'te hizo cantar?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Cuando paro'})
