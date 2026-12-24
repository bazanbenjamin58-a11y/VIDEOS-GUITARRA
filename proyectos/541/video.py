"""541 El Ave María que nació en una cueva."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=541, nombre='El Ave María que nació en una cueva', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡El Ave María más famosa no nació para la iglesia! Schubert la escribió en mil ochocientos veinticinco, para un poema escocés de aventuras. Una chica, escondida en una cueva con su papá, le reza a la Virgen. Como empezaba con Ave María, después le pusieron la oración en latín. ¿En qué casamiento la escuchaste?')


def dibujo(tp, w, h, t, ki):
    B = (22, 12, 40)
    k = 1 if TT and t >= TT["x"] or not TT and t % 6 > 3 else 0
    P.tit(tp, w, "…Y LLEGÓ AL ALTAR" if k else "ELLEN, EN LA CUEVA", COLOR, m=36)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(48, 40, 92))
        tp.circle(312, 142, 28, fill=(250, 244, 214))
        for i in range(12):
            tp.circle(150 + (i * 53) % 250, 96 + (i * 31) % 80, 1.6 + 0.8 * abs(math.sin(t * 2 + i)), fill=WHITE)
        tp.poly([(120, 262), (190, 190), (240, 232), (306, 186), (400, 262)], fill=(70, 62, 124))
        tp.rect(100, 258, 420, 300, fill=(86, 104, 170))
        for i in range(5):
            a = 292 + 10 * math.sin(t * 2 + i)
            tp.line([(a - 24 + i * 5, 264 + i * 7), (a + 34 - i * 5, 264 + i * 7)], 3, (220, 220, 250))
        # boca de la cueva
        roca = (58, 42, 66)
        tp.poly([(34, 82), (446, 82), (446, 360), (404, 360), (418, 300), (396, 236), (408, 178), (372, 126), (300, 104), (236, 112), (176, 100), (124, 132), (98, 190), (108, 250), (88, 310), (92, 360), (34, 360)], fill=roca)
        tp.line([(404, 360), (418, 300), (396, 236), (408, 178), (372, 126), (300, 104), (236, 112), (176, 100), (124, 132), (98, 190), (108, 250), (88, 310), (92, 360)], 6, B)
        tp.poly([(34, 316), (120, 306), (240, 314), (360, 304), (446, 316), (446, 360), (34, 360)], fill=(80, 60, 84))
        fu = 1 + 0.12 * math.sin(t * 11)
        for r, c in ((58, (104, 74, 84)), (40, (150, 100, 80))):
            tp.circle(240, 318, r * fu * 0.8, fill=c)
        tp.line([(216, 340), (264, 326)], 9, (90, 56, 40))
        tp.line([(216, 326), (264, 340)], 9, (110, 70, 46))
        for a, h_ in ((-12, 26), (0, 42), (12, 28)):
            f = 4 * math.sin(t * 12 + a)
            tp.poly([(240 + a - 9, 332), (240 + a + f, 332 - h_ * fu), (240 + a + 9, 332)], fill=(255, 190, 80) if a else (255, 226, 130))
        # Ellen arrodillada, de perfil
        x, y = 156, 346
        s = 1.6 * math.sin(t * 2)
        tp.poly(P.suave([(x - 44, y), (x - 34, y - 36), (x - 14, y - 74 + s), (x + 8, y - 84 + s), (x + 20, y - 66 + s), (x + 18, y - 36), (x + 40, y - 22), (x + 44, y)]), fill=(110, 170, 150), outline=B, w=5)
        for i in range(3):
            tp.line([(x - 30 + i * 18, y - 6), (x - 18 + i * 12, y - 40)], 3, (240, 220, 130))
        tp.poly(P.suave([(x - 14, y - 66 + s), (x - 22, y - 104 + s), (x - 8, y - 132 + s), (x + 18, y - 134 + s), (x + 30, y - 112 + s), (x + 8, y - 84 + s)]), fill=(226, 130, 60), outline=B, w=4)
        tp.circle(x + 14, y - 106 + s, 20, fill=(244, 208, 178), outline=B, w=4)
        tp.poly(P.suave([(x - 10, y - 100 + s), (x - 6, y - 126 + s), (x + 14, y - 131 + s), (x + 32, y - 118 + s), (x + 14, y - 116 + s), (x + 4, y - 100 + s)]), fill=(226, 130, 60), outline=B, w=3)
        tp.arc(x + 23, y - 106 + s, 4, 10, 170, 3, B)
        tp.arc(x + 24, y - 96 + s, 5, 20, 140, 3, (190, 60, 80))
        tp.line([(x + 4, y - 70 + s), (x + 24, y - 52 + s), (x + 44, y - 82 + s)], 15, B)
        tp.line([(x + 4, y - 70 + s), (x + 24, y - 52 + s), (x + 43, y - 80 + s)], 8, (110, 170, 150))
        tp.poly([(x + 38, y - 78 + s), (x + 42, y - 100 + s), (x + 49, y - 100 + s), (x + 50, y - 76 + s)], fill=(244, 208, 178), outline=B, w=3)
        P.figura(tp, 334, 350, 0.82, (120, 90, 130), pelo=(222, 222, 230), piel=(236, 190, 160), brazos=(20, 20), codos=(-100, -100), falda="corta", largo=False, barba=(222, 222, 230), borde=B, ojos=False)
        P.notas(tp, t, 190, 226, 230, 130, 3, COLOR, 0.8)
    else:
        tp.rect(34, 82, 446, 360, fill=(70, 46, 104))
        for i, h_ in enumerate((70, 96, 124, 150, 124, 96, 70)):
            x = 240 + (i - 3) * 24
            on = int(t * 4) % 7 == (i * 3) % 7
            tp.rect(x - 10, 244 - h_, x + 10, 244, fill=(255, 226, 140) if on else (222, 180, 90), outline=B, w=3, r=4)
            tp.poly([(x - 6, 226), (x + 6, 226), (x, 238)], fill=B)
        for x in (92, 388):
            tp.poly(P.suave([(x - 30, 240), (x - 30, 150), (x, 104), (x + 30, 150), (x + 30, 240)]), fill=(120, 190, 220), outline=B, w=4)
            tp.line([(x, 112), (x, 238)], 4, B)
            tp.line([(x - 30, 176), (x + 30, 176)], 4, B)
            P.corazon(tp, x, 208, 9, (250, 130, 160))
        tp.rect(34, 244, 446, 360, fill=(120, 84, 120))
        tp.poly([(196, 244), (284, 244), (344, 360), (136, 360)], fill=(210, 70, 100))
        s = math.sin(t * 3)
        P.figura(tp, 200, 352, 0.94, (250, 248, 252), pelo=(90, 56, 40), brazos=(22, 34), codos=(0, 20), falda="larga", borde=B)
        tp.poly(P.suave([(172, 200), (178, 164), (200, 154), (222, 164), (228, 200), (222, 176), (200, 170), (178, 176)]), fill=(244, 240, 252), outline=B, w=3)
        P.figura(tp, 282, 352, 0.94, (40, 40, 58), pelo=(50, 34, 30), brazos=(34, 22), codos=(20, 0), falda=None, largo=False, pant=(40, 40, 58), borde=B)
        tp.poly([(274, 220), (290, 220), (282, 250)], fill=WHITE)
        tp.poly([(274, 222), (282, 227), (274, 232)], fill=(210, 70, 100))
        tp.poly([(290, 222), (282, 227), (290, 232)], fill=(210, 70, 100))
        for i in range(14):
            u = (t * 0.4 + i * 0.173) % 1
            tp.circle(60 + (i * 91) % 366, 90 + 260 * u, 4, fill=((250, 130, 160), (255, 226, 140), WHITE)[i % 3])
        tp.rect(34, 354, 446, 361, fill=(120, 84, 120))


SPEC = P.spec(
    541, "violeta", "vals", ['ESTE AVE MARÍA', 'NO NACIÓ PARA', 'LA IGLESIA'], 'Schubert', 'iglesia', '¿NO?',
    fondos=[(None, 108), ('escoces', 122), ('latin', 81)],
    poses=[(None, 'señala'), ('iglesia', 'susto'), ('Schubert', 'explica'), ('cueva', 'explica'), ('latin', 'festeja'), ('casamiento', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Schubert', 'Una chica', 'SCHUBERT, 1825:', 'UN POEMA ESCOCÉS'), ('Una chica', 'Como', 'ELLEN REZA', 'EN UNA CUEVA'), ('Como', 'casamiento', 'DESPUÉS LLEGÓ', 'LA LETRA EN LATÍN')],
    preg=('casamiento', '¿En qué casamiento', 'la escuchaste?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'en latin'})
