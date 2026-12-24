"""585 Se enteró por el diario."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=585, nombre='Se enteró por el diario', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 62),
           texto='¡Gershwin se enteró por el diario de que estaba componiendo un concierto! Faltaban unas cinco semanas. Se subió a un tren a Boston, y con el ruido de las ruedas lo empezó a imaginar. ¿Y ese clarinete del principio? Fue la broma de un músico en un ensayo, ¡y le encantó! Es Rapsodia en azul. ¿Vos trabajás mejor apurado?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "c"), 2.3)
    B = (12, 18, 30)
    P.tit(tp, w, ("¿QUE ESTOY HACIENDO QUÉ?", "TACA TACA, TACA TACA", "¡DEJALO ASÍ!")[k], AC, m=31 if k == 0 else 34)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(230, 190, 140))
        s = 2 * math.sin(t * 3)
        P.figura(tp, 116, 352, 1.04, (60, 66, 90), pelo=(40, 30, 30), brazos=(54, 54), codos=(50, 50), boca=-0.7, falda=None, largo=False, pant=(50, 52, 70), borde=B)
        z = P.giro(296, 222, 1, -4 + s)
        tp.poly([z(-124, -112), z(124, -112), z(124, 116), z(-124, 116)], fill=(246, 242, 230), outline=B, w=5)
        tp.text(*z(0, -88), "EL DIARIO", "arialblack", 27, B)
        tp.line([z(-112, -68), z(112, -68)], 4, B)
        tp.text(*z(0, -48), "GERSHWIN COMPONE", "arialblack", 18, (190, 50, 50))
        tp.text(*z(0, -25), "UN CONCIERTO", "arialblack", 18, (190, 50, 50))
        tp.poly([z(-108, 0), z(-6, 0), z(-6, 84), z(-108, 84)], fill=(200, 206, 214), outline=B, w=3)
        tp.circle(*z(-57, 32), 17, fill=(238, 194, 158), outline=B, w=3)
        tp.arc(*z(-57, 29), 15, 180, 360, 8, (40, 30, 30))
        tp.poly([z(-84, 84), z(-76, 56), z(-38, 56), z(-30, 84)], fill=(60, 66, 90), outline=B, w=3)
        for i in range(7):
            tp.line([z(8, 6 + i * 13), z(108 - (i % 3) * 14, 6 + i * 13)], 4, (180, 176, 166))
        tp.text(128, 140, "!", "arialblack", 40, (206, 50, 50)) if math.sin(t * 6) > 0 else None
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(40, 60, 110))
        for i in range(7):
            x = 34 + (i * 80 - t * 60) % 480 - 40
            a, b_ = max(34, x), min(446, x + 64)
            if b_ - a > 6:
                tp.rect(a, 236 - 36 - (i * 31) % 50, b_, 270, fill=(56, 80, 140))
        tp.rect(34, 306, 446, 360, fill=(90, 76, 70))
        for i in range(14):
            x = 34 + (i * 38 - t * 210) % 532 - 60
            if 40 < x < 420:
                tp.line([(x, 326), (x - 8 if x > 48 else x, 346)], 9, (130, 96, 70))
        for y in (318, 344):
            tp.line([(36, y), (444, y)], 4, (190, 196, 206))
        b = 1.6 * abs(math.sin(t * 13))
        y = 306 - b
        tp.rect(44, y - 96, 210, y - 12, fill=(150, 50, 56), outline=B, w=5, r=6)
        for i in range(3):
            tp.rect(58 + i * 50, y - 82, 96 + i * 50, y - 46, fill=(255, 232, 160), outline=B, w=4, r=4)
        tp.circle(127, y - 62, 11, fill=(238, 194, 158), outline=B, w=2.6)
        tp.arc(127, y - 64, 9, 180, 360, 6, (40, 30, 30))
        tp.rect(226, y - 62, 400, y - 12, fill=(40, 46, 60), outline=B, w=5, r=12)
        tp.rect(222, y - 104, 280, y - 12, fill=(40, 46, 60), outline=B, w=5, r=5)
        tp.rect(234, y - 92, 268, y - 60, fill=(255, 232, 160), outline=B, w=3)
        tp.rect(346, y - 98, 368, y - 60, fill=(40, 46, 60), outline=B, w=4)
        tp.circle(400, y - 38, 11, fill=(255, 236, 150), outline=B, w=3)
        a = t * 9
        for x in (72, 178, 250, 306, 362):
            tp.circle(x, y - 6, 17, fill=(170, 176, 190), outline=B, w=4)
            tp.line([(x - 11 * math.cos(a), y - 6 - 11 * math.sin(a)), (x + 11 * math.cos(a), y - 6 + 11 * math.sin(a))], 4, B)
        for i in range(5):
            u = (t * 0.5 + i / 5) % 1
            x, yy = 356 - 190 * u, y - 106 - 64 * u
            if yy > 100:
                P.nota(tp, x, yy + 12, 0.7 + 0.5 * u, (120, 220, 255) if i % 2 else (255, 226, 120))
    else:
        tp.rect(34, 82, 446, 360, fill=(24, 46, 120))
        s = math.sin(t * 3)
        P.figura(tp, 118, 352, 1.06, (52, 58, 84), pelo=(110, 74, 46), brazos=(-20, 25), codos=(-75, -47), falda=None, largo=False, pant=(52, 58, 84), borde=B)
        z = P.giro(122, 186, 1, 75 + 2 * s)
        tp.line([z(0, 0), z(128, 0)], 17, B)
        tp.line([z(0, 0), z(126, 0)], 11, (46, 44, 56))
        tp.poly([z(122, -9), z(150, -21), z(150, 21), z(122, 9)], fill=(46, 44, 56), outline=B, w=4)
        for i in range(6):
            tp.circle(*z(28 + i * 16, 0), 4, fill=(220, 226, 236))
        q = (t * 0.55) % 1
        pts = []
        for i in range(61):
            u = i / 60
            if u > q * 1.25:
                break
            x = 196 + 226 * u
            pts.append((x, 330 - 214 * u ** 1.7 + 5 * math.sin(u * 46)))
        if len(pts) > 2:
            tp.line(pts, 15, B)
            tp.line(pts, 8, (120, 220, 255))
            P.nota(tp, pts[-1][0] - 6, max(134, pts[-1][1] + 4), 1.1, (255, 226, 120))
        tp.text(330, 344, "¡JUAAAAAAP!", "arialblack", 18, (255, 226, 120))


SPEC = P.spec(
    585, "cian", "lofi", ['SE ENTERÓ', 'POR EL DIARIO', 'DE SU CONCIERTO'], 'Faltaban', 'diario', '¿¡YO!?',
    fondos=[(None, 102), ('Boston', 97), ('clarinete', 91)],
    poses=[(None, 'señala'), ('diario', 'susto'), ('Faltaban', 'explica'), ('Boston', 'explica'), ('encanto', 'festeja'), ('apurado', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Faltaban', 'clarinete', 'GERSHWIN, 1924:', '5 SEMANAS'), ('clarinete', 'Es Rapsodia', 'EL CLARINETE', 'ERA UNA BROMA'), ('Es Rapsodia', 'trabajas', 'RAPSODIA', 'EN AZUL')],
    preg=('trabajas', '¿Trabajás mejor', 'apurado?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Boston', 'c': 'clarinete'})
