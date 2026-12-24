"""672 El grito que vendió un millón."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=672, nombre='El grito que vendió un millón', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 80),
           texto='¡El grito de un vendedor de maní vendió un millón de discos! La Habana, hacia mil novecientos veintiocho: los maniseros cantaban por la calle para vender cucuruchos, y Moisés Simons hizo de eso una canción. En mil novecientos treinta, Don Azpiazú la grabó en Nueva York, ¡y explotó! El mundo entero bailó El manisero. ¿Qué vendedor cantaba en tu barrio?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("m", "g"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("¡MANÍ, MANÍ!", "DE LA CALLE AL PAPEL", "¡UN MILLÓN!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cucu(x, y, e, a=0):
        z = P.giro(x, y, e, a)
        for i, (p_, q_) in enumerate(((-9, -24), (3, -28), (12, -22), (-2, -20))):
            tp.ellipse(*z(p_ - 7, q_ - 5), *z(p_ + 7, q_ + 5), fill=(224, 170, 100), outline=B, w=2 * e) if abs(a) < 1 else tp.circle(*z(p_, q_), 6 * e, fill=(224, 170, 100), outline=B, w=2 * e)
        tp.poly([z(-19, -20), z(19, -20), z(0, 28)], fill=WHITE, outline=B, w=4 * e)
        tp.line([z(-11, -10), z(8, 6)], 3 * e, (230, 110, 60))
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 180))
        for i, (x0, c) in enumerate(((28, (240, 150, 130)), (134, (150, 206, 190)), (240, (250, 206, 110)), (346, (170, 180, 226)))):
            tp.rect(x0, 98 + (i % 2) * 14, x0 + 106, 318, fill=c)
            for j in range(2):
                tp.rect(x0 + 20 + j * 42, 122 + (i % 2) * 14, x0 + 44 + j * 42, 162 + (i % 2) * 14, fill=(250, 246, 236), outline=B, w=3, r=8)
        tp.rect(28, 318, 452, 360, fill=(190, 160, 130))
        P.figura(tp, 178, 354, 1.08, WHITE, pelo=(40, 30, 30), piel=(150, 98, 70), brazos=(152, 62), codos=(40, 40), boca=1.0, falda=None, largo=False, pant=(240, 236, 226), sombrero=(236, 206, 140), faja=(220, 60, 50), borde=B)
        tp.rect(232, 250, 336, 284, fill=(200, 140, 80), outline=B, w=5, r=5)
        for i in range(3):
            cucu(252 + i * 32, 236 + 2 * math.sin(t * 5 + i), 0.86)
        cucu(110, 134, 0.8)
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            P.nota(tp, 236 + 130 * u + i * 12, 178 - 50 * u, 0.7 + 0.4 * u, (220, 60, 50))
        tp.text(392, 226 + 4 * s, "¡MANÍ!", "arialblack", 25, (190, 50, 40))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(240, 214, 180))
        tp.rect(28, 326, 452, 360, fill=(190, 130, 90))
        P.figura(tp, 124, 354, 1.06, (240, 236, 224), pelo=(50, 36, 30), brazos=(30, 60), codos=(60, 30), boca=0.7, falda=None, largo=False, pant=(80, 60, 60), faja=None, borde=B)
        tp.ellipse(176, 266, 436, 296, fill=(160, 100, 60), outline=B, w=5)
        tp.line([(306, 294), (306, 356)], 14, B)
        z = P.giro(310, 218, 1, -5)
        tp.poly([z(-74, -72), z(74, -72), z(74, 54), z(-74, 54)], fill=WHITE, outline=B, w=5)
        r_ = min(1, P.tramo(t, TT, "m", 2.2, 2.8) * 1.2)
        for j in range(2):
            for i in range(5):
                tp.line([z(-62, -52 + j * 54 + i * 8), z(62, -52 + j * 54 + i * 8)], 1.8, (150, 130, 120))
        for i in range(10):
            if i < r_ * 10:
                q = z(-50 + (i % 5) * 25, -44 + (i // 5) * 54 + ((i * 7) % 5) * 6)
                tp.ellipse(q[0] - 7, q[1] - 5, q[0] + 7, q[1] + 5, fill=B)
                tp.line([(q[0] + 6, q[1]), (q[0] + 6, q[1] - 22)], 3, B)
        tp.line([z(30, 40), z(66, -8 + 6 * s)], 7, B)
        tp.rect(398, 236, 424, 268, fill=WHITE, outline=B, w=4, r=5)
        tp.arc(426, 252, 9, -90, 90, 4, B)
        for i in range(2):
            tp.line([(406 + i * 10 + 3 * math.sin(t * 4 + i + j * 0.6), 226 - j * 6) for j in range(5)], 3, (200, 180, 160))
        cucu(208, 254, 0.9)
    else:
        tp.rect(28, 82, 452, 360, fill=(50, 40, 90))
        for i, (x, h) in enumerate(((34, 120), (84, 170), (140, 100), (300, 110), (352, 190), (404, 140))):
            tp.rect(x, 360 - h, x + 46, 360, fill=(80, 66, 130))
            if h > 160:
                tp.poly([(x + 6, 360 - h), (x + 23, 330 - h), (x + 40, 360 - h)], fill=(80, 66, 130))
                tp.line([(x + 23, 332 - h), (x + 23, 314 - h)], 4, (80, 66, 130))
            for a in range(int(h / 24)):
                for b in range(3):
                    if (a * 3 + b + i) % 4:
                        tp.rect(x + 7 + b * 12, 368 - h + a * 24, x + 14 + b * 12, 380 - h + a * 24, fill=(255, 220, 120))
        P.rayos(tp, 240, 200, 92, 114, 14, (255, 206, 90), t)
        P.disco(tp, 240, 200, 84, (220, 70, 50), t, 0.7)
        n = int(1000000 * min(1, P.tramo(t, TT, "g", 2.2, 2.8) * 1.25))
        tp.rect(122, 300, 358, 346, fill=WHITE, outline=B, w=5, r=9)
        tp.text(240, 323, f"{n:,}".replace(",", "."), "arialblack", 35, (200, 50, 40))


SPEC = P.spec(
    672, "naranja", "bossa", ['UN GRITO', 'DE ¡MANÍ!', 'VENDIÓ MILLONES'], 'La Habana', 'un millon', '¿¡CON MANÍ!?',
    fondos=[(None, 98), ('y Moises', 102), ('En mil novecientos tre', 89)],
    poses=[(None, 'señala'), ('un millon', 'susto'), ('La Habana', 'explica'), ('y Moises', 'explica'), ('En mil novecientos tre', 'explica'), ('exploto', 'festeja'), ('El mundo', 'festeja'), ('Que vendedor', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La Habana', 'y Moises', 'LOS PREGONES', 'DE LA HABANA'), ('y Moises', 'En mil novecientos tre', 'MOISÉS SIMONS', 'LO HIZO CANCIÓN'), ('En mil novecientos tre', 'Que vendedor', 'NUEVA YORK, 1930:', '¡EXPLOTÓ!')],
    preg=('Que vendedor', '¿Qué vendedor cantaba', 'en tu barrio?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'Moisés Si', 'g': 'En mil novecientos treint'})
