"""551 Cantarle al de al lado."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=551, nombre='Cantarle al de al lado', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 74),
           texto='¡En la Biblia no se canta solo para arriba, también para el de al lado! San Pablo escribió: hablen entre ustedes con salmos, himnos y canciones. O sea, cantar juntos servía para darse ánimo y enseñarse cosas. ¡Nadie se quedaba de público! Está en la carta a los Efesios. ¿Vos cantás, o movés los labios?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (24, 14, 40)
    P.tit(tp, w, "ENTRE USTEDES" if k else "¿SOLO PARA ARRIBA?", AC, m=44)
    pi = ((236, 190, 150), (190, 134, 98), (222, 170, 130), (120, 80, 56), (246, 206, 170))
    if not k:
        tp.rect(34, 82, 446, 356, fill=(56, 40, 96))
        tp.poly([(196, 82), (284, 82), (338, 340), (142, 340)], fill=(96, 74, 150))
        tp.poly([(220, 82), (260, 82), (294, 340), (186, 340)], fill=(134, 108, 190))
        tp.rect(34, 326, 446, 356, fill=(40, 26, 70))
        s = math.sin(t * 3)
        P.figura(tp, 240, 350, 0.95, (240, 120, 160), pelo=(60, 36, 40), piel=pi[0], brazos=(146 + 7 * s, 146 - 7 * s), falda="larga", faja=(255, 210, 110), boca=0.5 + 0.5 * abs(math.sin(t * 5)), borde=B)
        for i in range(5):
            u = (t * 0.5 + i / 5) % 1
            P.nota(tp, 236 + 54 * math.sin(i * 2.1), 152 - 36 * u, 0.8 * min(1, u * 6, (1 - u) * 6 + 0.12), (255, 226, 130))
        for x in (92, 388):
            P.figura(tp, x, 346, 0.8, (78, 62, 122), pelo=(58, 44, 92), piel=(110, 92, 150), brazos=(14, 14), falda="larga", largo=x < 200, borde=(44, 32, 76), ojos=False)
            tp.text(x, 154, "?", "arialblack", 38 + 3 * math.sin(t * 5 + x), AC)
    else:
        tp.rect(34, 82, 446, 356, fill=(92, 56, 74))
        for i in range(8):
            tp.line([(34 + i * 59, 82), (34 + i * 59, 300)], 3, (106, 66, 84))
        for x in (112, 240, 368):
            tp.line([(x, 82), (x, 104)], 3, (40, 24, 40))
            tp.circle(x, 122, 23 + 2 * math.sin(t * 9 + x), fill=(150, 96, 84))
            tp.poly(P.suave([(x - 17, 112), (x + 17, 112), (x + 10, 124), (x - 10, 124)]), fill=(214, 150, 80), outline=B, w=3)
            tp.poly([(x - 5, 111), (x + 1.6 * math.sin(t * 11 + x), 94), (x + 5, 111)], fill=(255, 226, 120))
        tp.rect(34, 300, 446, 356, fill=(150, 92, 70))
        ps = ((92, 332, 0.74), (166, 312, 0.7), (240, 306, 0.68), (314, 312, 0.7), (388, 332, 0.74))
        ro = ((240, 120, 160), (90, 170, 190), (250, 190, 90), (130, 190, 120), (150, 120, 210))
        tp.ellipse(130, 316, 350, 354, fill=(196, 126, 78), outline=B, w=4)
        for i in (2, 1, 3, 0, 4):
            x, y, z = ps[i]
            q = 8 * math.sin(t * 5 + i)
            P.figura(tp, x, y + 12, z, ro[i], pelo=((60, 36, 40), (40, 28, 30), (230, 230, 236), (28, 22, 26), (110, 60, 40))[i], piel=pi[i], brazos=(28 + q, 28 - q), codos=(62, 62), falda="larga", largo=i in (0, 3), faja=(250, 230, 180), barba=(40, 28, 30) if i == 1 else (230, 230, 236) if i == 2 else None,
                     boca=0.3 + 0.7 * abs(math.sin(t * 5 + i * 1.3)), borde=B, gira=(1, 1, 0, -1, -1)[i])
        for i, (a, b) in enumerate(((0, 1), (1, 3), (3, 4), (4, 2), (2, 0))):
            u = (t * 0.55 + i * 0.2) % 1
            x0, y0, x1, y1 = ps[a][0], ps[a][1] - 126, ps[b][0], ps[b][1] - 126
            P.nota(tp, x0 + (x1 - x0) * u, max(150, y0 + (y1 - y0) * u - 62 * math.sin(math.pi * u)), 0.72 * min(1, u * 7, (1 - u) * 7 + 0.1), ((255, 226, 130), (150, 240, 250), (255, 160, 200))[i % 3])


SPEC = P.spec(
    551, "violeta", "pop", ['CANTAR NO ES', 'SOLO MIRAR', 'PARA ARRIBA'], 'San Pablo', 'al lado', '¡AL DE AL LADO!',
    fondos=[(None, 81), ('hablen', 162), ('Nadie', 108)],
    poses=[(None, 'señala'), ('al lado', 'susto'), ('San Pablo', 'explica'), ('O sea', 'explica'), ('Nadie', 'festeja'), ('Vos cantas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('San Pablo', 'O sea', 'HABLEN CON SALMOS,', 'HIMNOS Y CANCIONES'), ('O sea', 'Nadie', 'PARA DARSE ÁNIMO', 'Y ENSEÑARSE'), ('Nadie', 'Vos cantas', 'EFESIOS 5:19,', 'CANTAN TODOS')],
    preg=('Vos cantas', '¿Cantás o movés', 'los labios?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'hablen'})
