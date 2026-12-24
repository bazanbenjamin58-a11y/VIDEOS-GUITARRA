"""713 El violín de Einstein."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=713, nombre='El violín de Einstein', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 78),
           texto='¡Este violín se vendió en más de un millón de dólares, y no es un Stradivarius! Era de Einstein. Lo bautizó Lina, como a todos los que tuvo. En mil novecientos treinta y dos, poco antes de dejar Alemania, se lo regaló a un amigo. Decía que, si no fuera físico, sería músico. Y que muchas veces pensaba en música. ¿Qué hubieras elegido vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "r", "d"), 2.3)
    B = (24, 40, 80)
    P.tit(tp, w, ("¿QUIÉN DA MÁS?", "¡SE LLAMA LINA!", "UN REGALO", "¿FÍSICO O MÚSICO?")[k], AC, m=46)
    s = math.sin(t * 2.4)
    SK = (238, 194, 158)
    CA = (240, 238, 232)

    def violin(x, y, e, ang):
        z = P.giro(x, y, e, ang)
        tp.line([z(0, -56), z(0, -146)], 17 * e, B)
        tp.circle(*z(0, -156), 11 * e, fill=(150, 80, 40), outline=B, w=4 * e)
        tp.poly(P.suave([z(-34, -52), z(0, -64), z(34, -52), z(38, -28), z(24, -6), z(40, 20), z(44, 44), z(0, 64), z(-44, 44), z(-40, 20), z(-24, -6), z(-38, -28)]), fill=(200, 106, 50), outline=B, w=5 * e)
        for d in (-1, 1):
            tp.line([z(d * 15, -14), z(d * 19, 0), z(d * 15, 14)], 4 * e, B)
        tp.line([z(0, -144), z(0, -4)], 10 * e, (60, 40, 36))
        tp.poly([z(-9, 30), z(9, 30), z(5, 56), z(-5, 56)], fill=(60, 40, 36))
        for j in (-1.5, -0.5, 0.5, 1.5):
            tp.line([z(j * 3, -144), z(j * 4, 40)], 1.6, (244, 240, 230))
        tp.line([z(-13, 16), z(13, 16)], 5 * e, (244, 214, 160))

    def einstein(x, y, e, **o):
        h = y - 178 * e
        for i in range(9):
            q = math.radians(200 + i * 17.5)
            tp.circle(x + 34 * e * math.cos(q), h + 6 * e + 34 * e * math.sin(q), (13 + 3 * (i % 2)) * e, fill=CA, outline=B, w=4 * e)
        man = P.figura(tp, x, y, e, (120, 90, 70), pelo=CA, falda=None, largo=False, pant=(70, 74, 96), borde=B, **o)
        for i in range(7):
            q = math.radians(205 + i * 21.5)
            tp.circle(x + 27 * e * math.cos(q), h + 4 * e + 27 * e * math.sin(q), 11 * e, fill=CA)
        tp.poly(P.suave([(x - 15 * e, y - 156 * e), (x - 6 * e, y - 166 * e), (x, y - 163 * e), (x + 6 * e, y - 166 * e), (x + 15 * e, y - 156 * e), (x, y - 158 * e)]), fill=CA, outline=B, w=2.5 * e)
        return man
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(200, 60, 70))
        for i in range(9):
            tp.rect(28 + i * 48, 82, 50 + i * 48, 300, fill=(176, 44, 56))
        tp.rect(120, 300, 316, 360, fill=(150, 96, 60), outline=B, w=5)
        P.rayos(tp, 218, 214, 92, 108, 14, (255, 220, 120), t, 5)
        violin(218, 238, 0.86, 0)
        v_ = ("300.000", "600.000", "900.000", "1.100.000")[int(t * 2.2) % 4]
        tp.rect(300, 98, 444, 146, fill=WHITE, outline=B, w=5, r=8)
        tp.text(372, 122, "$ " + v_, "arialblack", 19, (200, 50, 60))
        a = abs(math.sin(t * 4))
        z = P.giro(424, 318, 1, -50 * a)
        tp.line([z(0, 0), z(-62, -14)], 9, B)
        tp.rect(340, 324, 392, 338, fill=(150, 96, 60), outline=B, w=4)
        q = z(-62, -14)
        z2 = P.giro(q[0], q[1], 1, -50 * a + 12)
        tp.poly([z2(-14, -22), z2(14, -22), z2(14, 22), z2(-14, 22)], fill=(150, 96, 60), outline=B, w=5)
        for i, x in enumerate((60, 100)):
            y = 316 - 30 * max(0, math.sin(t * 3 + i * 2))
            tp.rect(x - 7, y, x + 7, 360, fill=SK, outline=B, w=3)
            tp.circle(x, y - 22, 22, fill=WHITE, outline=B, w=5)
            tp.text(x, y - 22, str(7 + i * 5), "arialblack", 18, B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(150, 200, 230))
        tp.rect(28, 330, 452, 360, fill=(180, 130, 90))
        tp.rect(54, 104, 146, 214, fill=(220, 240, 250), outline=WHITE, w=8)
        man = einstein(214, 354, 1.16, brazos=(-60, 60), codos=(-30, 60), boca=0.0)
        violin(258, 206, 0.62, 74)
        q = 14 * math.sin(t * 5)
        tp.line([(268 + q, 158), (240 + q, 262)], 5, (110, 60, 40))
        for m_ in (man[1], (241 + q, 258)):
            tp.circle(m_[0], m_[1], 10, fill=SK, outline=B, w=4)
        P.corazon(tp, 386, 150 + 3 * s, 42 + 3 * s, (230, 70, 90))
        tp.text(386, 146 + 3 * s, "LINA", "arialblack", 22, WHITE)
        P.notas(tp, t, 330, 430, 330, 226, 3, (40, 90, 180), 0.9)
    elif k == 2:
        tp.rect(28, 82, 452, 360, fill=(176, 190, 214))
        tp.rect(28, 118, 452, 268, fill=(50, 110, 100), outline=B, w=5)
        tp.rect(28, 224, 452, 236, fill=(240, 210, 120))
        for i in range(4):
            tp.rect(46 + i * 106, 138, 122 + i * 106, 206, fill=(255, 236, 170), outline=B, w=5, r=6)
        tp.rect(28, 300, 452, 360, fill=(150, 150, 164))
        for i in range(16):
            x = 34 + (i * 157.3 + (i * i * 31.7) % 97) % 412
            y = 88 + (i * 61.3 + t * 46) % 262
            tp.circle(x, y, 3.4, fill=WHITE)
        einstein(142, 354, 1.02, brazos=(20, 66), codos=(20, 26 + 5 * s), boca=0.3)
        P.figura(tp, 340, 354, 1.02, (60, 70, 100), pelo=(90, 70, 56), brazos=(66, 20), codos=(26 - 5 * s, 20), boca=1.0, falda=None, largo=False, pant=(50, 54, 74), lentes=True, borde=B)
        z = P.giro(241, 240 + 4 * s, 1, 4 * s)
        tp.poly(P.suave([z(-54, -10), z(-30, -20), z(4, -13), z(34, -22), z(52, 0), z(34, 22), z(4, 13), z(-30, 20), z(-54, 10)]), fill=(70, 44, 40), outline=B, w=5)
        tp.poly([z(-14, -16), z(0, -30), z(14, -30), z(26, -17)], outline=B, w=5)
        P.corazon(tp, 241, 122 + 2 * s, 17, (230, 70, 90))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 236, 190))
        einstein(240, 356, 1.0, brazos=(20, 152), codos=(20, 52), boca=0.2)
        for d, x in ((-1, 104), (1, 376)):
            y = 156 + 4 * math.sin(t * 2 + d)
            for j, r in ((0, 7), (1, 11)):
                tp.circle(240 + d * (52 + j * 22), 190 - j * 14, r, fill=WHITE, outline=B, w=4)
            tp.ellipse(x - 72, y - 50, x + 72, y + 50, fill=WHITE, outline=B, w=5)
            if d < 0:
                tp.text(x, y, "E = mc²", "arialblack", 27, (40, 90, 180))
            else:
                P.nota(tp, x - 30, y + 24, 0.95, (230, 70, 90))
                P.nota(tp, x + 14, y + 18, 0.95, (230, 70, 90))
        tp.text(104, 290, "¿FÍSICO?", "arialblack", 23, (40, 90, 180))
        tp.text(376, 290, "¿MÚSICO?", "arialblack", 23, (230, 70, 90))


SPEC = P.spec(
    713, "azul", "vals", ['¿DE QUIÉN ERA', 'ESTE VIOLÍN DE', 'UN MILLÓN?'], 'Era de', 'un millon', '¡UN MILLÓN!',
    fondos=[(None, 107), ('En mil', 97), ('Decia', 113)],
    poses=[(None, 'señala'), ('un millon', 'susto'), ('Era de', 'festeja'), ('Lo bautizo', 'explica'), ('En mil', 'explica'), ('Decia', 'explica'), ('pensaba', 'festeja'), ('Que hubieras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Era de', 'En mil', 'ALBERT EINSTEIN', 'LE DECÍA LINA'), ('En mil', 'Decia', '1932: SE LO REGALÓ', 'A UN AMIGO'), ('Decia', 'Que hubieras', '«SI NO FUERA FÍSICO,', 'SERÍA MÚSICO»')],
    preg=('Que hubieras', '¿Qué hubieras', 'elegido vos?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'Einstein', 'r': 'En mil', 'd': 'Decía'})
