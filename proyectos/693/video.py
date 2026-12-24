"""693 El instrumento de dieciocho mil años que volvió a sonar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=693, nombre='El instrumento de dieciocho mil años que volvió a sonar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 78),
           texto='¡Este instrumento estuvo mudo dieciocho mil años, y volvió a sonar! Es una caracola gigante. La encontraron en una cueva de Francia en mil novecientos treinta y uno, y creyeron que era un simple vaso. ¡Noventa años después se dieron cuenta! La punta estaba cortada a propósito, para soplar. Llamaron a un cornista, y dio tres notas clarísimas. ¿Qué tocarías vos ahí?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "l"), 2.3)
    B = (24, 60, 66)
    P.tit(tp, w, ("¿UN VASO?", "¡ESTÁ CORTADA!", "DO, DO#, RE")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def caracola(z, e, corte=False):
        C1, C2 = (246, 206, 160), (222, 150, 110)
        tp.poly(P.suave([z(-86, 4), z(-62, -30), z(-20, -52), z(34, -58), z(82, -34), z(104, 6), z(84, 44), z(30, 58), z(-24, 44), z(-62, 26)]), fill=C1, outline=B, w=6 * e)
        for i, (x, r) in enumerate(((-62, 21), (-36, 33), (-6, 45), (28, 53))):
            tp.line([z(x + 9 * math.sin(math.pi * j / 8), -r + 2 * r * j / 8) for j in range(9)], 5 * e, C2)
        for i in range(5):
            tp.circle(*z(-44 + i * 25, -46 - 9 * math.sin(math.pi * (i + 0.6) / 5)), 8 * e, fill=C2, outline=B, w=3 * e)
        tp.poly(P.suave([z(26, 48), z(40, 6), z(74, -16), z(98, 4), z(84, 38), z(54, 54)]), fill=(250, 160, 140), outline=B, w=5 * e)
        tp.poly(P.suave([z(50, 40), z(56, 14), z(76, 2), z(88, 10), z(78, 32)]), fill=(150, 60, 60))
        if corte:
            tp.ellipse(*[q for q in (z(-84, 6)[0] - 9 * e, z(-84, 6)[1] - 14 * e, z(-84, 6)[0] + 9 * e, z(-84, 6)[1] + 14 * e)], fill=(60, 30, 30), outline=(220, 60, 50), w=5 * e)
        for i in range(6):
            q = z(58 + (i % 3) * 13, -34 + (i // 3) * 9)
            tp.circle(q[0], q[1], 3.4 * e, fill=(200, 50, 40))
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(90, 76, 80))
        tp.poly([(44, 82), (446, 82), (446, 118), (404, 150), (376, 112), (330, 138), (290, 108), (236, 132), (190, 106), (140, 140), (102, 112), (70, 156), (44, 126)], fill=(60, 48, 54))
        tp.rect(44, 326, 446, 360, fill=(120, 100, 94))
        for x, y in ((70, 232), (420, 250)):
            for i in range(3):
                tp.circle(x + (i - 1) * 12, y - (i % 2) * 14, 7, fill=(170, 70, 50))
        P.figura(tp, 118, 354, 0.98, (190, 160, 110), pelo=(90, 60, 40), brazos=(24, 74), codos=(30, 40), boca=0.3, falda=None, largo=False, pant=(120, 100, 80), sombrero=(214, 180, 120), lentes=True, borde=B)
        caracola(P.giro(298, 272, 0.86, -5 + 2 * s), 0.86)
        for q in (4, 0):
            for x, y, r in ((214, 158, 21), (246, 148, 26), (278, 158, 21), (190, 194, 7)):
                tp.circle(x, y, r + q, fill=B if q else WHITE)
        tp.poly([(226, 136), (262, 136), (256, 172), (232, 172)], fill=(150, 210, 230), outline=B, w=4)
        tp.arc(264, 152, 9, 270, 450, 4, B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(214, 240, 240))
        caracola(P.giro(270, 236, 1.32, -6), 1.32, True)
        x, y = 158, 256
        tp.line([(x - 26, y + 34), (x - 74, y + 88)], 21, B)
        tp.line([(x - 26, y + 34), (x - 74, y + 88)], 12, (110, 70, 50))
        r = 45 + 2 * s
        tp.circle(x, y, r, outline=B, w=14)
        tp.circle(x, y, r, outline=(214, 170, 80), w=7)
        tp.line([(120, 130), (148, 196)], 8, (220, 60, 50))
        tp.poly([(136, 192), (162, 188), (154, 212)], fill=(220, 60, 50))
        tp.text(128, 112, "¡BOQUILLA!", "arialblack", 21, (200, 50, 40))
    else:
        tp.rect(44, 82, 446, 360, fill=(180, 230, 220))
        tp.rect(44, 330, 446, 360, fill=(120, 180, 160))
        P.figura(tp, 126, 354, 1.0, (60, 90, 130), pelo=(70, 50, 40), brazos=(40, 74), codos=(96, 70), boca=0.1, falda=None, largo=False, pant=(50, 60, 90), borde=B)
        z = P.giro(192, 206, 0.62, -5 + 2 * s)
        caracola(z, 0.62, False)
        tp.circle(172, 240, 11, fill=(244, 206, 170), outline=B, w=4)
        n = int(t * 1.6) % 3
        for i, tx in enumerate(("DO", "DO#", "RE")):
            on = i == n
            x, y = 336 + i * 32 - 22, 318 - i * 72
            tp.rect(x - 48, y - 26, x + 48, y + 26, fill=(255, 220, 110) if on else WHITE, outline=B, w=6 if on else 4, r=12)
            tp.text(x, y, tx, "arialblack", 28, B)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(248, 200, 12 + 40 * u, -40, 40, 5, (0, 130, 140))


SPEC = P.spec(
    693, "turquesa", "lofi", ['18.000 AÑOS', 'CALLADA, Y', 'VOLVIÓ A SONAR'], 'Es una', 'dieciocho mil', '¿¡18.000 AÑOS!?',
    fondos=[(None, 122), ('Noventa', 111), ('Llamaron', 133)],
    poses=[(None, 'señala'), ('dieciocho mil', 'susto'), ('Es una', 'explica'), ('creyeron', 'explica'), ('Noventa', 'susto'), ('La punta', 'explica'), ('tres notas', 'festeja'), ('Que tocarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es una', 'Noventa', 'CREYERON QUE', 'ERA UN VASO'), ('Noventa', 'Llamaron', 'LA PUNTA, CORTADA', 'A PROPÓSITO'), ('Llamaron', 'Que tocarias', 'UN CORNISTA,', 'TRES NOTAS')],
    preg=('Que tocarias', '¿Qué tocarías', 'vos ahí?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'Noventa', 'l': 'Llamaron'})
