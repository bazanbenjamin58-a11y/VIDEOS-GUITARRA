"""478 La canción de cuna que calma a los más chiquitos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=478, nombre='La canción de cuna que calma a los más chiquitos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 62),
           texto='¡Una canción de cuna ayuda a los bebés que nacen antes de tiempo! En once hospitales, musicoterapeutas les cantaron en vivo, bien bajito, la canción que elegían los papás. El corazón de los bebés bajó de ritmo, ¡y los papás también se calmaron! ¿Qué canción te cantaban a vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BAJITO, BAJITO…", AC, m=38)
    B = (30, 40, 56)
    c = (t % 8) / 8
    tp.rect(44, 82, 450, 362, fill=(222, 240, 246))
    tp.rect(44, 322, 450, 362, fill=(180, 208, 216))
    tp.rect(214, 274, 432, 298, fill=(236, 240, 246), outline=B, w=4, r=5)
    for x in (232, 414):
        tp.line([(x, 298), (x, 340)], 8, (150, 160, 176))
        tp.circle(x, 344, 8, fill=(70, 80, 96), outline=B, w=3)
    re = 2.4 * math.sin(t * 1.7)
    tp.poly([(226, 274), (226, 190)] + [(226 + 97 * (1 - math.cos(math.pi * k / 12)), 190 - 44 * math.sin(math.pi * k / 12)) for k in range(13)] + [(420, 274)], fill=(244, 252, 255), outline=(120, 170, 196), w=6)
    tp.rect(238, 256, 408, 273, fill=(255, 224, 170), outline=B, w=3, r=6)
    tp.poly(P.suave([(292, 258), (296, 234 - re), (340, 224 - re), (386, 236 - re * 0.5), (398, 258)], 5), fill=(150, 210, 190), outline=B, w=4)
    for i in range(3):
        P.corazon(tp, 322 + i * 24, 244 - re * 0.6 + (i % 2) * 4, 5, WHITE)
    tp.circle(270, 236, 25, fill=(246, 206, 176), outline=B, w=4)
    tp.poly(P.suave([(245, 234), (248, 212), (270, 206), (292, 214), (294, 232), (270, 222)]), fill=(120, 190, 230), outline=B, w=3)
    tp.circle(270, 205, 6, fill=WHITE, outline=B, w=2)
    for d in (-8, 8):
        tp.arc(270 + d, 236, 4.5, 20, 160, 3, B)
    tp.arc(270, 246, 5, 20, 160, 3, B)
    for d in (-16, 16):
        tp.circle(270 + d, 244, 4, fill=(250, 170, 160))
    tp.circle(354, 206, 15, fill=(222, 240, 246), outline=(120, 170, 196), w=4)
    tp.rect(306, 90, 440, 136, fill=(24, 40, 56), outline=B, w=4, r=8)
    f = 1.5 - 0.55 * c
    pts = []
    for i in range(44):
        q = ((t * 1.1 * f) - (43 - i) * 0.045 * f) % 1
        pts.append((314 + i * 1.9, 113 - 15 * math.exp(-((q - 0.3) / 0.06) ** 2) + 6 * math.exp(-((q - 0.43) / 0.06) ** 2)))
    tp.line(pts, 3, (110, 240, 170))
    e = 1 + 0.2 * math.exp(-((((t * 1.1 * f) % 1) - 0.3) / 0.12) ** 2)
    P.corazon(tp, 418, 113, 10 * e, (255, 100, 120))
    x, y = 122, 190 + 1.5 * math.sin(t * 2)
    for d in (-14, 14):
        tp.line([(x + d, 316), (x + d, 354)], 19, B)
        tp.line([(x + d, 316), (x + d, 352)], 13, (60, 80, 120))
    tp.poly(P.suave([(x - 34, y + 32), (x + 34, y + 32), (x + 36, 326), (x - 36, 326)], 4), fill=(240, 130, 110), outline=B, w=5)
    tp.circle(x, y, 32, fill=(240, 196, 160), outline=B, w=4)
    tp.poly(P.suave([(x - 34, y + 18), (x - 34, y - 14), (x - 12, y - 38), (x + 18, y - 36), (x + 34, y - 12), (x + 20, y - 18), (x - 14, y - 16), (x - 24, y + 20)]), fill=(100, 60, 42), outline=B, w=3)
    for d in (-8, 14):
        tp.arc(x + d, y + 1, 5, 200, 340, 3, B)
    tp.ellipse(x - 2, y + 11, x + 9, y + 15 + 4 * abs(math.sin(t * 2.4)), fill=(160, 60, 60), outline=B, w=2)
    guitar(tp, x + 2, y + 92, 0.27, 36, "criolla")
    m = 6 * math.sin(t * 5)
    L = [(x - 32, y + 48), (x - 38, y + 84), (x + 2, y + 86 + m)]
    tp.line(L, 17, B)
    tp.line(L, 11, (240, 130, 110))
    tp.circle(*L[2], 9, fill=(240, 196, 160), outline=B, w=3)
    for i in range(4):
        u = (t * 0.28 + i / 4) % 1
        e = min(1, u * 6, (1 - u) * 4)
        if e > 0.2:
            P.nota(tp, 172 + 74 * u, 176 - 34 * math.sin(math.pi * u) + 14 * u, 0.62 * e, (240, 130, 110))


SPEC = P.spec(
    478, "turquesa", "bossa", ['ESTA CANCIÓN', 'CALMA AL BEBÉ', 'MÁS CHIQUITO'], 'hospitales', 'cuna', '¡SHHH!',
    fondos=[(None, 102), ('papás', 120), ('calmaron', 101)],
    poses=[(None, 'señala'), ('cuna', 'festeja'), ('hospitales', 'explica'), ('papas', 'explica'), ('calmaron', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('hospitales', 'corazon', 'MÚSICA EN VIVO', 'EN 11 HOSPITALES'), ('corazon', 'papas tambien', 'EL CORAZÓN', 'SE CALMA'), ('papas tambien', 'Que cancion', '¡Y LOS PAPÁS', 'TAMBIÉN!')],
    preg=('Que cancion', '¿Qué canción', 'te cantaban?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
