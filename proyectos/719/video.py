"""719 La loba marina con ritmo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=719, nombre='La loba marina con ritmo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 76),
           texto='¡Esta loba marina lleva el ritmo mejor que vos! Se llama Ronan y vive en California. En dos mil veinticinco la hicieron competir con diez estudiantes: todos tenían que seguir un metrónomo. Ellos, con el brazo; ella, con la cabeza. ¿Y quién fue más precisa? ¡Ronan, en todas las velocidades! Y si le ponés música disco, también baila. ¿Te animás a ganarle?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "g", "d"), 2.3)
    B = (20, 56, 64)
    P.tit(tp, w, ("¡TIC, TAC, TIC!", "¿QUIÉN GANA?", "¡GANÓ RONAN!", "¡A BAILAR!")[k], AC, m=46)
    c = math.sin(t * 5.2)

    def loba(x, y, e, b, feliz=False):
        q = lambda u, v_: (x + u * e, y + v_ * e)
        h = lambda u, v_: (x + (u + 5 * b) * e, y + (v_ + 9 * b) * e)
        G, L = (134, 108, 96), (196, 168, 146)
        for d in (-1, 1):
            tp.poly(P.suave([q(d * 36, -58), q(d * 70, -24), q(d * 92, -4), q(d * 62, -4), q(d * 34, -26)]), fill=G, outline=B, w=5 * e)
        tp.poly(P.suave([q(-56, -2), q(-54, -50), h(-34, -104), h(-33, -146), h(-18, -174), h(18, -174), h(33, -146), h(34, -104), q(54, -50), q(56, -2)]), fill=G, outline=B, w=6 * e)
        tp.poly(P.suave([q(-32, -6), q(-30, -48), h(0, -92), q(30, -48), q(32, -6)]), fill=(160, 132, 116))
        for d in (-1, 1):
            tp.ellipse(*h(d * 34 - 6, -152), *h(d * 34 + 6, -136), fill=G, outline=B, w=4 * e)
            tp.circle(*h(d * 14, -148), 7.5 * e, fill=(26, 24, 30))
            tp.circle(*h(d * 14 + 2.5, -151), 2.4 * e, fill=WHITE)
            for j in range(3):
                tp.line([h(d * 12, -126 + j * 4), h(d * 40, -132 + j * 9)], 2 * e, B)
        tp.ellipse(*h(-20, -138), *h(20, -112), fill=L, outline=B, w=4 * e)
        tp.ellipse(*h(-9, -142), *h(9, -128), fill=(26, 24, 30))
        if feliz:
            tp.ellipse(*h(-8, -124), *h(8, -108), fill=(200, 70, 80), outline=B, w=3 * e)
        else:
            tp.arc(*h(0, -126), 9 * e, 20, 160, 3 * e, B)

    def metronomo(x, y, e):
        tp.poly([(x - 34 * e, y), (x - 18 * e, y - 110 * e), (x + 18 * e, y - 110 * e), (x + 34 * e, y)], fill=(180, 110, 64), outline=B, w=5)
        tp.poly([(x - 22 * e, y - 20 * e), (x - 12 * e, y - 98 * e), (x + 12 * e, y - 98 * e), (x + 22 * e, y - 20 * e)], fill=(255, 238, 200), outline=B, w=3)
        z = P.giro(x, y - 22 * e, e, 26 * c)
        tp.line([z(0, 0), z(0, -92)], 6 * e, B)
        tp.poly([z(-10, -70), z(10, -70), z(7, -54), z(-7, -54)], fill=(230, 80, 70), outline=B, w=3)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(170, 226, 240))
        tp.rect(44, 250, 446, 360, fill=(70, 160, 200))
        tp.poly(P.suave([(60, 352), (70, 312), (130, 298), (250, 300), (300, 326), (306, 356), (180, 360)]), fill=(150, 146, 140), outline=B, w=5)
        loba(180, 330, 1.18, c)
        metronomo(376, 330, 1.12)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(250, 232, 190))
        tp.rect(44, 330, 446, 360, fill=(200, 160, 110))
        tp.rect(242, 82, 248, 330, fill=(220, 190, 140))
        loba(146, 350, 1.06, c)
        for i, x in enumerate((296, 356, 414)):
            f = (0.7, -0.9, 1.6)[i]
            P.figura(tp, x, 352, 0.76, ((230, 110, 80), (90, 140, 210), (120, 170, 90))[i], pelo=((60, 40, 30), (190, 130, 70), (36, 30, 32))[i], piel=((238, 194, 158), (238, 194, 158), (150, 104, 76))[i], brazos=(16, 86 + 40 * math.sin(t * 5.2 + f)), codos=(6, 10), boca=-0.3, falda=None, largo=i == 1, pant=(70, 80, 120), borde=B)
        tp.text(146, 118, "CABEZA", "arialblack", 24, B)
        tp.text(348, 118, "BRAZO", "arialblack", 24, B)
    elif k == 2:
        tp.rect(44, 82, 446, 360, fill=(255, 214, 120))
        P.rayos(tp, 245, 200, 130, 210, 0, WHITE, t)
        for i in range(12):
            q = i * math.pi / 6 + t * 0.4
            tp.poly([(min(446, max(44, 245 + r * math.cos(a))), min(360, max(82, 220 + r * math.sin(a)))) for r, a in ((0, 0), (330, q), (330, q + 0.24))], fill=(255, 232, 170))
        loba(245, 352, 1.32, c, True)
        tp.line([(214, 238), (245, 282), (276, 238)], 12, (60, 120, 210))
        tp.circle(245, 294, 25, fill=(255, 200, 60), outline=B, w=5)
        tp.text(245, 294, "1", "arialblack", 28, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(70, 50, 120))
        for i in range(4):
            for j in range(9):
                if (i + j + int(t * 3)) % 3 == 0:
                    tp.rect(44 + j * 44.6, 300 + i * 15, 88 + j * 44.6, 315 + i * 15, fill=((255, 120, 190), (110, 220, 255), (255, 220, 110))[(i + j) % 3])
        tp.line([(245, 82), (245, 100)], 4, (200, 200, 220))
        tp.circle(245, 128, 30, fill=(200, 214, 236), outline=(40, 30, 80), w=4)
        for i in range(-2, 3):
            tp.line([(245 + i * 11, 101 + abs(i) * 4), (245 + i * 11, 155 - abs(i) * 4)], 2, (120, 130, 170))
            tp.line([(218 + abs(i) * 4, 128 + i * 11), (272 - abs(i) * 4, 128 + i * 11)], 2, (120, 130, 170))
        loba(130, 350, 1.02, c, True)
        P.figura(tp, 350, 352, 1.02, (255, 180, 70), pelo=(60, 40, 30), brazos=(150 + 20 * c, 60 + 30 * c), codos=(10, 40), boca=1.0, falda=None, largo=True, pant=(230, 90, 150), borde=B)
        P.notas(tp, t, 190, 290, 290, 190, 3, (255, 230, 120), 0.8)


SPEC = P.spec(
    719, "turquesa", "pop", ['LLEVA EL RITMO', 'MEJOR QUE VOS', '¡Y ES UNA LOBA!'], 'Se llama', 'mejor que vos', '¡MARINA!',
    fondos=[(None, 92), ('la hicieron', 111), ('Y si le', 128)],
    poses=[(None, 'señala'), ('mejor que vos', 'susto'), ('Se llama', 'explica'), ('la hicieron', 'explica'), ('Y quien', 'susto'), ('en todas', 'festeja'), ('Y si le', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se llama', 'la hicieron', 'RONAN, DE', 'CALIFORNIA'), ('la hicieron', 'en todas', 'CONTRA DIEZ', 'ESTUDIANTES'), ('en todas', 'Te animas', '¡GANÓ EN TODAS', 'LAS VELOCIDADES!')],
    preg=('Te animas', '¿Te animás', 'a ganarle?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'la hicieron', 'g': 'en todas', 'd': 'Y si le'})
