"""711 La isla donde se habla silbando."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=711, nombre='La isla donde se habla silbando', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 78),
           texto='¡Hay una isla donde se habla silbando! Es La Gomera, en las Canarias. Como hay barrancos enormes entre las montañas, los pastores se mandaban mensajes con un silbido que llega a varios kilómetros. No es una clave: es español, silbado. Dos silbidos hacen las vocales y cuatro, las consonantes. ¡Y los chicos lo aprenden en la escuela! ¿Qué dirías vos silbando?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "c"), 2.3)
    B = (20, 60, 66)
    P.tit(tp, w, ("¡FIUUU, FIUUU!", "ASÍ FUNCIONA", "¡HOY, SILBIDO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def silba(x, y, e, d, **o):
        P.figura(tp, x, y, e, brazos=((8, 24) if d > 0 else (24, 8)), codos=((0, 20) if d > 0 else (20, 0)), boca=0.0, borde=B, **o)
        c = [(x - d * 26 * e, y - 128 * e), (x - d * 56 * e, y - 122 * e), (x + d * 6 * e, y - 154 * e)]
        tp.line(c, 18 * e, B)
        tp.line(c, 11 * e, o["ropa"])
        tp.circle(c[2][0], c[2][1], 8 * e, fill=o.get("piel", (238, 194, 158)), outline=B, w=3 * e)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(196, 236, 242))
        tp.poly([(130, 360), (190, 236), (222, 262), (258, 214), (300, 262), (350, 360)], fill=(150, 196, 190))
        tp.poly([(44, 360), (44, 224), (92, 216), (150, 224), (166, 262), (182, 290), (196, 360)], fill=(120, 160, 90), outline=B, w=5)
        tp.poly([(446, 360), (446, 224), (398, 216), (340, 224), (324, 262), (308, 290), (294, 360)], fill=(120, 160, 90), outline=B, w=5)
        tp.poly([(196, 360), (182, 330), (240, 344), (308, 330), (294, 360)], fill=(80, 170, 200))
        silba(100, 222, 0.58, 1, ropa=(210, 90, 60), sombrero=(230, 200, 130), falda=None, largo=False, pant=(80, 70, 60))
        silba(390, 222, 0.58, -1, ropa=(80, 110, 190), sombrero=(230, 200, 130), falda=None, largo=False, pant=(80, 70, 60))
        for i in range(4):
            u = (t * 0.45 + i / 4) % 1
            x = 142 + 200 * u
            tp.arc(x, 136, 16 + 8 * math.sin(math.pi * u), -55, 55, 6, (230, 110, 60))
        tp.line([(176, 300), (314, 300)], 6, B)
        for d in (-1, 1):
            tp.poly([(245 + d * 82, 300), (245 + d * 64, 289), (245 + d * 64, 311)], fill=B)
        tp.text(245, 274, "KILÓMETROS", "arialblack", 17, B)
    elif k == 1:
        n = int(t * 1.6) % 6
        cur = ([(0, .22), (1, .22)], [(0, .78), (1, .78)], [(0, .8), (.5, .3), (1, .25)], [(0, .25), (.5, .7), (1, .75)], [(0, .3), (.5, .85), (1, .3)], [(0, .8), (.5, .2), (1, .8)])
        for f, (y, tx, ini, c) in enumerate(((104, "VOCALES: 2 SILBIDOS", 0, (230, 110, 60)), (232, "CONSONANTES: 4 SILBIDOS", 2, (40, 130, 170)))):
            tp.text(245, y, tx, "arialblack", 24, c)
            m = 2 if f == 0 else 4
            for i in range(m):
                on = n == ini + i
                an = 116 if f == 0 else 86
                x = 245 + (i - (m - 1) / 2) * (an + 14)
                tp.rect(x - an / 2, y + 22, x + an / 2, y + 100, fill=c if on else (236, 246, 244), outline=B, w=5, r=10)
                pts = [(x - an * 0.34 + an * 0.68 * a, y + 32 + 58 * b) for a, b in cur[ini + i]]
                if len(pts) == 3:
                    pts = [(pts[0][0] * (1 - u) ** 2 + 2 * u * (1 - u) * pts[1][0] + u * u * pts[2][0], pts[0][1] * (1 - u) ** 2 + 2 * u * (1 - u) * (2 * pts[1][1] - (pts[0][1] + pts[2][1]) / 2) + u * u * pts[2][1]) for u in [j / 12 for j in range(13)]]
                tp.line(pts, 8, WHITE if on else c)
                tp.circle(pts[-1][0], pts[-1][1], 7, fill=WHITE if on else c)
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 236, 200))
        tp.rect(44, 338, 446, 360, fill=(210, 160, 110))
        tp.rect(176, 98, 436, 210, fill=(40, 100, 84), outline=(140, 90, 56), w=9)
        tp.text(306, 128, "FIU = HOLA", "arialblack", 23, (236, 246, 236))
        P.onda(tp, 206, 406, 174, 13, t * 0.5, (255, 220, 120), 5, 0.07)
        silba(106, 354, 1.02, 1, ropa=(90, 70, 160), pelo=(110, 70, 44), falda="larga", largo=True)
        for i, x in enumerate((220, 306, 392)):
            silba(x, 354 - 4 * abs(math.sin(t * 5 + i)), 0.62, 1 if i < 2 else -1, ropa=((230, 100, 70), (60, 150, 200), (240, 180, 60))[i], pelo=((50, 36, 30), (150, 90, 50), (30, 26, 28))[i], piel=((238, 194, 158), (214, 164, 124), (238, 194, 158))[i], falda="corta" if i == 1 else None, largo=i == 1, pant=(70, 80, 120))


SPEC = P.spec(
    711, "turquesa", "folk", ['UNA ISLA DONDE', 'SE HABLA', 'SILBANDO'], 'Es La Gomera', 'habla silbando', '¿¡SILBANDO!?',
    fondos=[(None, 92), ('Como hay', 160), ('los chicos', 98)],
    poses=[(None, 'señala'), ('habla silbando', 'susto'), ('Es La Gomera', 'explica'), ('Como hay', 'explica'), ('No es', 'explica'), ('Dos silbidos', 'explica'), ('los chicos', 'festeja'), ('Que dirias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es La Gomera', 'No es', 'LA GOMERA,', 'ISLAS CANARIAS'), ('No es', 'los chicos', 'ES ESPAÑOL,', 'PERO SILBADO'), ('los chicos', 'Que dirias', '¡LO ENSEÑAN', 'EN LA ESCUELA!')],
    preg=('Que dirias', '¿Qué dirías vos', 'silbando?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'Dos silbidos', 'c': 'los chicos'})
