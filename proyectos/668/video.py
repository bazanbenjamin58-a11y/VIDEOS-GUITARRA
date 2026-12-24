"""668 Cinco notas cada cinco minutos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=668, nombre='Cinco notas cada cinco minutos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 78),
           texto='¡Estas cinco notas suenan en algún lugar cada cinco minutos! Eso calcula Intel, la de los procesadores. En mil novecientos noventa y cuatro le pidieron un sonido a Walter Werzowa, un músico austríaco. ¡Y tenía que durar tres segundos! ¿De dónde lo sacó? Leyó el eslogan, y las sílabas le cantaron solas la melodía. ¿Lo podés tararear?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("s", "e"), 2.3)
    B = (10, 34, 56)
    P.tit(tp, w, ("¡TAN, TAN-TAN-TAN-TAN!", "¡CORTITO!", "SALIÓ DEL ESLOGAN")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(16, 30, 64))
        for i in range(12):
            tp.circle(46 + (i * 83) % 392, 94 + (i * 47) % 256, 2, fill=WHITE)
        x, y = 158, 226
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            tp.circle(x, y, 82 + 38 * u, outline=(90, 220, 255), w=5 * (1 - u) + 1)
        tp.circle(x, y, 80, fill=(60, 140, 220), outline=B, w=5)
        o = 8 * math.sin(t * 0.8)
        for P0 in (((-54, -30), (-30, -56), (0, -50), (-8, -26), (-26, -14), (-20, 6), (-40, 4)), ((-14, 10), (8, 8), (18, 26), (4, 56), (-8, 46)), ((26, -46), (52, -30), (60, -4), (44, 10), (34, -8), (22, -20))):
            tp.poly([(x + a + o, y + b) for a, b in P0], fill=(90, 190, 110), outline=B, w=3)
        h = int(t * 2.4) % 6
        for i in range(5):
            xx = 280 + i * 35
            yy = 210 - (0, 0, 24, 0, 36)[i]
            P.nota(tp, xx, yy + (0 if i != h else -8), 0.8, (255, 206, 90) if i == h else (90, 220, 255))
        tp.rect(276, 268, 432, 322, fill=(230, 246, 255), outline=B, w=4, r=10)
        tp.text(354, 295, "CADA 5 MIN", "arialblack", 20, (20, 80, 160))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(230, 240, 250))
        P.figura(tp, 124, 354, 1.08, (50, 60, 80), pelo=(90, 60, 40), brazos=(30, 62), codos=(50, 40), boca=0.3, falda=None, largo=False, pant=(60, 70, 110), lentes=True, borde=B)
        tp.rect(170, 292, 430, 316, fill=(40, 50, 70), outline=B, w=4, r=5)
        P.teclado(tp, 178, 266, 422, 294, 14, [int(t * 6) % 14], (90, 220, 255), B)
        for x in (196, 404):
            tp.line([(x, 316), (x, 356)], 8, B)
        r_ = P.tramo(t, TT, "s", 1.6, 2.6)
        n = min(3.0, 3.6 * r_)
        x, y = 304, 176
        tp.rect(x - 11, y - 82, x + 11, y - 62, fill=B)
        tp.circle(x, y, 66, fill=WHITE, outline=B, w=7)
        a = 2 * math.pi * n / 3
        tp.poly([(x, y)] + [(x + 56 * math.sin(a * j / 24), y - 56 * math.cos(a * j / 24)) for j in range(25)], fill=(255, 206, 90))
        tp.text(x, y, ("%.1f" % n).replace(".", ","), "arialblack", 40, B)
        if n >= 3:
            tp.text(400, 114, "¡LISTO!", "arialblack", 18, (220, 60, 50))
    else:
        tp.rect(34, 82, 446, 360, fill=(20, 60, 100))
        h = int(t * 2.6) % 5
        S = ("IN", "TEL", "IN", "SIDE")
        Y = (222, 176, 222, 150)
        tp.line([(84 + i * 104, Y[i] - 34) for i in range(4)], 4, (90, 150, 200))
        for i in range(4):
            x, y = 84 + i * 104, Y[i]
            on = i == h
            e = 1.1 if on else 1.0
            tp.rect(x - 44 * e, y - 27 * e, x + 44 * e, y + 27 * e, fill=(255, 206, 90) if on else (230, 246, 255), outline=B, w=5, r=10)
            tp.text(x, y, S[i], "arialblack", 29 * e, B)
            P.nota(tp, x - 4, y + 70, 0.95 if on else 0.75, (255, 206, 90) if on else (90, 220, 255))
        for i in range(5):
            tp.line([(48, 300 + i * 11), (432, 300 + i * 11)], 2, (120, 180, 220))
        for i in range(4):
            x = 84 + i * 104
            y = 338 - (0, 22, 0, 33)[i]
            tp.ellipse(x - 10, y - 7, x + 10, y + 7, fill=(255, 206, 90) if i == h else WHITE)


SPEC = P.spec(
    668, "cian", "pop", ['CINCO NOTAS', 'CADA CINCO', 'MINUTOS'], 'Eso calcula', 'cinco minutos', '¿¡CADA CUÁNTO!?',
    fondos=[(None, 99), ('En mil nov', 87), ('De donde', 111)],
    poses=[(None, 'señala'), ('cinco minutos', 'susto'), ('Eso calcula', 'explica'), ('En mil nov', 'explica'), ('tres segundos', 'susto'), ('De donde', 'explica'), ('melodia', 'festeja'), ('Lo podes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eso calcula', 'En mil nov', 'EL SONIDO', 'DE INTEL'), ('En mil nov', 'De donde', 'WERZOWA, 1994:', '3 SEGUNDOS'), ('De donde', 'Lo podes', 'LAS SÍLABAS', 'HICIERON LA MÚSICA')],
    preg=('Lo podes', '¿Lo podés', 'tararear?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'Y tenía que', 'e': 'De dónde lo'})
