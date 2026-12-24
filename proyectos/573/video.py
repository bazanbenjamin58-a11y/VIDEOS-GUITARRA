"""573 La música que ningún humano puede tocar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=573, nombre='La música que ningún humano puede tocar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='¡Esta música no la puede tocar ningún ser humano! Conlon Nancarrow componía ritmos tan enredados que los pianistas se rendían. Entonces se consiguió una pianola, y en la Ciudad de México perforó los rollos de papel a mano, agujerito por agujerito. ¡Más de cincuenta estudios para un piano que toca solo! ¿Vos te animarías a intentarlo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "s"), 2.3)
    B = (26, 32, 50)
    P.tit(tp, w, ("¡ME RINDO!", "AGUJERITO x AGUJERITO", "¡TOCA SOLO!")[k], AC, m=36)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 180))
        tp.rect(28, 326, 452, 360, fill=(170, 110, 74))
        s = math.sin(t * 7)
        P.figura(tp, 240, 350, 0.94, (60, 66, 96), pelo=(120, 80, 50), brazos=(134 + 8 * s, 134 - 8 * s), codos=(10, 10), boca=-1.0, falda=None, largo=False, pant=(50, 50, 70), borde=B)
        tp.rect(48, 292, 432, 356, fill=(60, 44, 44), outline=B, w=5, r=6)
        P.teclado(tp, 58, 300, 422, 350, 16, [int(t * 9) % 16, int(t * 13 + 5) % 16, int(t * 7 + 9) % 16], AC, B)
        for i in range(12):
            a = t * 2.4 + i * math.pi / 6
            r = 62 + 26 * math.sin(i * 2.4)
            P.nota(tp, 240 + (r + 56) * 1.25 * math.cos(a), min(276, max(146, 206 + r * 0.72 * math.sin(a))), 0.72, ((236, 90, 70), (70, 130, 200), (60, 160, 110))[i % 3])
        for d in (-1, 1):
            u = (t * 1.3 + d * 0.25) % 1
            tp.ellipse(240 + d * (34 + 20 * u) - 4, 178 + 24 * u, 240 + d * (34 + 20 * u) + 4, 190 + 24 * u, fill=(110, 190, 240), outline=B, w=2)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(190, 150, 110))
        for i in range(6):
            tp.line([(28, 110 + i * 46), (452, 112 + i * 46)], 2.5, (172, 130, 92))
        tp.rect(44, 116, 436, 316, fill=(252, 244, 222), outline=B, w=4)
        for x in (52, 428):
            for i in range(9):
                tp.circle(x, 126 + i * 23, 3.4, fill=(190, 150, 110))
        c = t * 2.6
        n = int(c)
        f = c - n
        for i in range(max(0, n - 60), n + 1):
            q = i % 60
            gx, gy = q % 12, (q * 7) % 9
            x, y = 76 + gx * 28, 132 + gy * 21
            if i < n or f > 0.5:
                tp.rect(x - 9, y - 4, x + 9, y + 4, fill=(120, 80, 54), r=4)
        q = n % 60
        x, y = 76 + (q % 12) * 28, 132 + ((q * 7) % 9) * 21
        h = 26 * abs(math.cos(math.pi * f))
        tp.line([(x, y - h), (x + 12, y - h - 44)], 13, B)
        tp.line([(x, y - h), (x + 12, y - h - 44)], 7, (200, 206, 216))
        tp.line([(x + 14, max(96, y - h - 52)), (min(440, x + 62), max(100, y - h - 26))], 24, B)
        tp.line([(x + 14, max(96, y - h - 52)), (min(440, x + 62), max(100, y - h - 26))], 17, (238, 194, 158))
        tp.text(240, 339, "UN SOLO ROLLO = MESES DE TRABAJO" if False else "CADA AGUJERO ES UNA NOTA", "arialblack", 16.5, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(120, 200, 190))
        tp.rect(28, 334, 452, 360, fill=(160, 110, 80))
        tp.rect(82, 98, 398, 346, fill=(142, 84, 54), outline=B, w=5, r=8)
        tp.rect(70, 250, 410, 292, fill=(120, 68, 44), outline=B, w=5, r=5)
        tp.rect(172, 112, 308, 232, fill=(60, 40, 34), outline=B, w=4, r=5)
        tp.rect(186, 124, 294, 220, fill=(252, 244, 222))
        for i in range(34):
            y = 126 + (i * 37 + t * 70) % 92
            x = 194 + (i * 29) % 88
            tp.rect(x, y, x + 5, min(219, y + 6 + (i * 5) % 12), fill=(120, 80, 54))
        for y in (124, 220):
            tp.rect(180, y - 6, 300, y + 6, fill=(200, 206, 216), outline=B, w=3, r=5)
        P.teclado(tp, 82, 256, 398, 290, 18, [int(t * f_ + i * 3) % 18 for i, f_ in enumerate((9, 13, 7, 17, 11, 5))], AC, B)
        for x in (100, 380):
            tp.line([(x, 294), (x, 344)], 12, B)
        for d in (-1, 1):
            P.notas(tp, t * 1.6 + d, 240 + d * 120 - 30, 240 + d * 120 + 40, 122, 236, 4, WHITE if d > 0 else (255, 226, 120), 0.95)


SPEC = P.spec(
    573, "azul", "pop", ['ESTA MÚSICA', 'NO LA PUEDE', 'TOCAR NADIE'], 'Conlon', 'humano', '¡NINGUNO!',
    fondos=[(None, 91), ('Mexico', 116), ('cincuenta', 80)],
    poses=[(None, 'señala'), ('humano', 'susto'), ('Conlon', 'explica'), ('Entonces', 'explica'), ('cincuenta', 'festeja'), ('animarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Conlon', 'Entonces', 'CONLON NANCARROW:', 'PIANISTAS RENDIDOS'), ('Entonces', 'Mas de', 'PERFORÓ LOS ROLLOS', 'UNO POR UNO'), ('Mas de', 'Vos te', 'MÁS DE 50 ESTUDIOS', 'PARA PIANOLA')],
    preg=('Vos te', '¿Te animarías', 'a intentarlo?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'pianola', 's': 'Mas de'})
