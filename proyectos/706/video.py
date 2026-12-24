"""706 El alquimista de los platillos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=706, nombre='El alquimista de los platillos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 80),
           texto='¡Los platillos más famosos los descubrió uno que quería fabricar oro! Constantinopla, hace cuatrocientos años. Avedis era alquimista y se la pasaba mezclando metales. Oro no le salió… pero una mezcla sonaba fortísimo y no se rompía. El sultán le puso apellido: Zildjian, el hijo del que hace platillos. La familia los sigue fabricando, y la receta es secreta. ¿Los reconocés de tu batería?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "f"), 2.3)
    B = (40, 26, 14)
    P.tit(tp, w, ("¡QUE SEA ORO!", "¡TSSSSSS!", "RECETA SECRETA")[k], AC, m=46)
    s = math.sin(t * 2.4)
    oro = (255, 204, 70)

    def platillo(x, y, rx, ry, ang, c=oro):
        z = P.giro(x, y, 1, ang)
        def el(a, b, dy=0):
            return [z(a * math.cos(i * math.pi / 14), dy + b * math.sin(i * math.pi / 14)) for i in range(28)]
        tp.poly(el(rx, ry), fill=c, outline=B, w=5)
        tp.poly(el(rx * 0.72, ry * 0.7), outline=(200, 140, 40), w=3)
        tp.poly(el(rx * 0.26, ry * 0.55, -ry * 0.3), fill=(255, 226, 130), outline=B, w=4)

    def avedis(x, y, e, **o):
        man = P.figura(tp, x, y, e, (130, 80, 150), pelo=(120, 110, 104), falda="larga", largo=False, barba=(120, 110, 104), faja=(230, 180, 70), borde=B, **o)
        h = y - 200 * e
        tp.poly(P.suave([(x - 36 * e, h + 20 * e), (x - 38 * e, h - 4 * e), (x, h - 22 * e), (x + 38 * e, h - 4 * e), (x + 36 * e, h + 20 * e), (x, h + 12 * e)]), fill=(240, 236, 224), outline=B, w=4 * e)
        tp.circle(x, h + 2 * e, 7 * e, fill=(210, 60, 60), outline=B, w=3 * e)
        return man
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(90, 60, 80))
        for i in range(3):
            tp.rect(286, 128 + i * 50, 440, 134 + i * 50, fill=(150, 96, 60), outline=B, w=3)
            for j in range(4):
                x = 306 + j * 36
                tp.poly([(x - 10, 127 + i * 50), (x - 10, 110 + i * 50), (x - 4, 104 + i * 50), (x - 4, 97 + i * 50), (x + 4, 97 + i * 50), (x + 4, 104 + i * 50), (x + 10, 110 + i * 50), (x + 10, 127 + i * 50)], fill=((120, 200, 220), (230, 120, 110), (160, 210, 120), (240, 200, 100))[(i + j) % 4], outline=B, w=3)
        for i in range(7):
            f = 16 + 9 * math.sin(t * 9 + i * 1.7)
            tp.poly([(176 + i * 20, 356), (186 + i * 20, 340 - f), (196 + i * 20, 356)], fill=((255, 150, 50), (255, 210, 80))[i % 2])
        tp.poly(P.suave([(166, 262), (166, 312), (196, 338), (300, 338), (322, 312), (322, 262)]), fill=(70, 70, 86), outline=B, w=6)
        tp.ellipse(160, 244, 328, 278, fill=(255, 190, 60), outline=B, w=6)
        for i in range(4):
            u = (t * 0.6 + i / 4) % 1
            tp.circle(196 + i * 32, 256 - 34 * u, 9 * (1 - u) + 2, fill=(255, 226, 130), outline=B, w=2)
        avedis(104, 354, 1.0, brazos=(24, 76), codos=(30, 30 + 14 * s), boca=0.4)
        tp.line([(184 + 10 * s, 218), (226 + 16 * s, 256)], 11, B)
        tp.line([(184 + 10 * s, 218), (226 + 16 * s, 256)], 5, (200, 140, 90))
        tp.poly([(212, 158), (224, 134), (266, 134), (278, 158)], fill=oro, outline=B, w=4)
        tp.text(245, 147, "ORO", "arialblack", 14, B)
        tp.text(245, 182, "¿?", "arialblack", 26, (255, 220, 110))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(60, 110, 130))
        for i in range(3):
            x = 104 + i * 136
            tp.poly([(x - 56, 330), (x - 56, 190)] + [(x + 56 * math.cos(q), 190 - 74 * math.sin(q)) for q in [math.pi - j * math.pi / 12 for j in range(13)]] + [(x + 56, 330)], fill=(90, 150, 170), outline=(40, 80, 96), w=5)
        tp.rect(34, 326, 446, 360, fill=(170, 60, 70))
        a = abs(math.sin(t * 5))
        man = avedis(166, 356, 0.96, brazos=(36 + 22 * a, 36 + 22 * a), codos=(-84 + 30 * a, -84 + 30 * a), boca=1.0)
        if a < 0.4:
            P.rayos(tp, 166, man[0][1], 58, 80, 12, (255, 240, 170), t, 6)
        for d, m_ in zip((-1, 1), sorted(man)):
            platillo(m_[0], m_[1], 48, 14, 90 + d * 5)
            tp.circle(m_[0] + d * 15, m_[1], 11, fill=(238, 194, 158), outline=B, w=4)
        P.figura(tp, 350, 354, 1.0, (200, 50, 60), pelo=(40, 30, 28), brazos=(150, 150), codos=(20, 20), boca=1.0, falda="larga", largo=False, barba=(40, 30, 28), faja=oro, borde=B)
        tp.poly(P.suave([(308, 168), (300, 140), (322, 116), (350, 108), (378, 116), (400, 140), (392, 168), (350, 158)]), fill=(250, 246, 236), outline=B, w=5)
        tp.poly([(350, 118), (341, 134), (350, 148), (359, 134)], fill=(60, 180, 130), outline=B, w=3)
        tp.text(344, 98, "¡ME ENCANTA!", "arialblack", 20, (255, 240, 190))
    else:
        tp.rect(34, 82, 446, 360, fill=(50, 44, 70))
        tp.poly([(150, 82), (330, 82), (420, 352), (60, 352)], fill=(80, 70, 110))
        for x, y, a in ((104, 150, -12), (376, 150, 12)):
            q = 7 * math.sin(t * 6 + x)
            tp.line([(x, y), (x, 350)], 7, (190, 196, 210))
            platillo(x, y, 60, 13, a + q)
        for x, y, g, h in ((190, 236, 32, 40), (290, 236, 32, 40), (138, 278, 34, 62), (342, 266, 36, 30)):
            tp.rect(x - g, y, x + g, y + h, fill=(210, 50, 60), outline=B, w=5, r=4)
            tp.ellipse(x - g, y - 11, x + g, y + 11, fill=(244, 238, 226), outline=B, w=5)
        tp.circle(240, 300, 55, fill=(210, 50, 60), outline=B, w=6)
        tp.circle(240, 300, 45, fill=(244, 238, 226), outline=B, w=3)
        z = P.giro(240, 152, 0.94, 3 * s)
        tp.poly([z(-54, -56), z(54, -56), z(54, 40), z(-54, 40)], fill=(255, 240, 200), outline=B, w=5)
        tp.text(*z(0, -38), "RECETA", "arialblack", 18, B)
        for i in range(3):
            tp.rect(*z(-40, -20 + i * 15), *z(40 - i * 14, -11 + i * 15), fill=(60, 50, 50))
        tp.circle(*z(0, 34), 0.1, fill=B)
        q = z(34, 20)
        tp.arc(q[0], q[1] - 8, 9, 180, 360, 6, B)
        tp.rect(q[0] - 15, q[1] - 8, q[0] + 15, q[1] + 16, fill=oro, outline=B, w=4, r=4)
        tp.circle(q[0], q[1] + 4, 4, fill=B)
        tp.text(240, 300, "¡SHHH!", "arialblack", 18, B)


SPEC = P.spec(
    706, "oro", "rock", ['QUERÍA HACER', 'ORO… Y LE SALIÓ', 'UN PLATILLO'], 'Constantinopla', 'fabricar oro', '¡TSSSSS!',
    fondos=[(None, 118), ('Oro no', 91), ('La familia', 96)],
    poses=[(None, 'señala'), ('fabricar oro', 'susto'), ('Constantinopla', 'explica'), ('Oro no', 'susto'), ('una mezcla', 'festeja'), ('El sultan', 'explica'), ('La familia', 'explica'), ('Los reconoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Constantinopla', 'El sultan', 'AVEDIS, UN', 'ALQUIMISTA DE 1618'), ('El sultan', 'La familia', 'ZILDJIAN: HIJO DEL', 'QUE HACE PLATILLOS'), ('La familia', 'Los reconoces', '400 AÑOS DE', 'RECETA SECRETA')],
    preg=('Los reconoces', '¿Los reconocés de', 'tu batería?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'una mezcla', 'f': 'La familia'})
