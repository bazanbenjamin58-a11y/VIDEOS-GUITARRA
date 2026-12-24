"""324 La guitarra que se derrite."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=324, nombre='La guitarra que se derrite', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 70),
           texto='¡Esta guitarra es de hielo, y se desafina con tu aliento! En el norte de Suecia, Tim Linhart arma instrumentos de hielo, y los hacen sonar adentro de un iglú. Con el calor del público, la afinación se va moviendo. Y cuando llega la primavera, ¡se derriten! ¿La tocarías con guantes?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡SE DERRITE!", AC)
    hielo, claro, osc = (150, 212, 244), (226, 246, 255), (78, 146, 196)
    x, y = 236, 262
    tp.rect(x - 15, 92, x + 15, 206, fill=hielo, outline=claro, w=4, r=5)
    tp.poly([(x - 24, 78), (x + 24, 78), (x + 18, 114), (x - 18, 114)], fill=hielo, outline=claro, w=4)
    for r2, c in ((5, claro), (0, hielo)):
        tp.circle(x, y + 26, 66 + r2, fill=c)
        tp.circle(x, y - 38, 49 + r2, fill=c)
    tp.circle(x, y + 26, 66, fill=hielo)
    tp.circle(x, y - 38, 49, fill=hielo)
    tp.circle(x, y - 14, 24, fill=osc, outline=claro, w=4)
    tp.rect(x - 32, y + 38, x + 32, y + 52, fill=osc, outline=claro, w=3, r=4)
    for i in range(6):
        tp.line([(x - 11 + i * 4.4 + 1.6 * math.sin(t * 46 + i + k) * math.sin(math.pi * k / 10), 100 + 200 * k / 10) for k in range(11)], 2, WHITE)
    for a, b, c, d in ((-48, 6, -30, 34), (-40, -52, -26, -30), (34, 54, 50, 32)):
        tp.line([(x + a, y + b), (x + c, y + d)], 6, claro)
    for j in range(7):
        gx = x - 54 + j * 18
        borde = y + 26 + math.sqrt(max(0, 66 ** 2 - (gx - x) ** 2))
        u = (t * 0.7 + j * 0.37) % 1
        largo = 10 + 12 * math.sin(math.pi * min(1, u * 2))
        if borde + largo < 352:
            tp.line([(gx, borde - 4), (gx, borde + largo)], 7, hielo)
    for j in range(5):
        u = (t * 0.9 + j / 5) % 1
        gx = 96 + (j * 71) % 290
        if u < 0.9:
            tp.circle(gx, 300 + 50 * u * u, 5, fill=hielo)
    tp.ellipse(x - 120, 344, x + 120, 362, fill=osc)
    for j in range(9):
        u = (t * 0.16 + j * 0.23) % 1
        fx, fy = 46 + (j * 113) % 392 + 10 * math.sin(t * 1.4 + j), 82 + 250 * u
        if abs(fx - x) > 78:
            for k in range(3):
                q = k * math.pi / 3 + t * 0.6 + j
                tp.line([(fx - 9 * math.cos(q), fy - 9 * math.sin(q)), (fx + 9 * math.cos(q), fy + 9 * math.sin(q))], 3, claro)


SPEC = P.spec(
    324, "violeta", "epica", ['ESTA GUITARRA', 'ES DE HIELO', 'DE VERDAD'], 'En el norte', 'aliento', '¡DE HIELO!',
    fondos=[(None, 135), ('Con el calor', 101), ('Y cuando', 133)],
    poses=[(None, 'señala'), ('aliento', 'susto'), ('En el norte', 'explica'), ('Con el calor', 'explica'), ('se derriten', 'susto'), ('La tocarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En el norte', 'Con el calor', 'TIM LINHART,', 'SUECIA'), ('Con el calor', 'Y cuando', 'EL PÚBLICO', 'LA DESAFINA'), ('Y cuando', 'La tocarias', 'EN PRIMAVERA', 'SE DERRITE')],
    preg=('La tocarias', '¿La tocarías', 'con guantes?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
