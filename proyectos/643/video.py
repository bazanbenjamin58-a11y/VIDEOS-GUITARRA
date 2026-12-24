"""643 El dúo con un ruiseñor."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=643, nombre='El dúo con un ruiseñor', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 78),
           texto='¡Este dúo lo tocó una chelista con un pájaro! Beatrice Harrison practicaba de noche en su jardín, y un ruiseñor le contestaba. En mil novecientos veinticuatro, la radio inglesa lo pasó en vivo, y lo escuchó más de un millón de personas. ¿La sorpresa? En dos mil veintidós, la BBC admitió que esa primera noche el pájaro era… ¡un imitador! ¿Vos te hubieras dado cuenta?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "s"), 2.3)
    B = (20, 34, 70)
    P.tit(tp, w, ("CHELO Y RUISEÑOR", "¡EN VIVO!", "¡ERA UN SEÑOR!")[k], AC, m=46)
    s = math.sin(t * 2.2)

    def pajaro(x, y, e, d=1):
        tp.poly([(x - d * 20 * e, y + 2 * e), (x - d * 44 * e, y + 12 * e), (x - d * 40 * e, y + 20 * e), (x - d * 16 * e, y + 12 * e)], fill=(140, 90, 56), outline=B, w=3)
        tp.ellipse(x - 24 * e, y - 13 * e, x + 20 * e, y + 19 * e, fill=(170, 112, 70), outline=B, w=4)
        tp.ellipse(x - 12 * e, y, x + 16 * e, y + 16 * e, fill=(240, 220, 190))
        tp.circle(x + d * 17 * e, y - 13 * e, 14 * e, fill=(170, 112, 70), outline=B, w=4)
        tp.circle(x + d * 21 * e, y - 16 * e, 3 * e, fill=B)
        o = 5 * abs(math.sin(t * 7)) * e
        tp.poly([(x + d * 29 * e, y - 17 * e - o * 0.4), (x + d * 45 * e, y - 16 * e - o), (x + d * 30 * e, y - 11 * e)], fill=(255, 190, 60), outline=B, w=2)
        tp.poly([(x + d * 29 * e, y - 11 * e), (x + d * 43 * e, y - 10 * e + o), (x + d * 28 * e, y - 6 * e)], fill=(255, 190, 60), outline=B, w=2)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(28, 40, 92))
        tp.circle(72, 124, 24, fill=(255, 244, 200))
        for i in range(12):
            tp.circle(120 + (i * 71) % 300, 92 + (i * 37) % 70, 2, fill=WHITE)
        tp.rect(28, 326, 452, 360, fill=(40, 90, 70))
        tp.line([(452, 212), (374, 196), (300, 206)], 11, (90, 60, 50))
        for i in range(6):
            x, y = 316 + i * 25, 200 + 9 * math.sin(i * 2)
            tp.poly(P.suave([(x - 13, y - 12), (x, y - 25), (x + 13, y - 12), (x, y - 2)]), fill=(60, 130, 90), outline=B, w=2)
        pajaro(352, 164, 1.0, -1)
        P.figura(tp, 146, 350, 1.12, (220, 200, 240), pelo=(130, 80, 50), brazos=(20, 40), codos=(40, 30), boca=0.4, falda="larga", borde=B)
        z = P.giro(168, 284, 1, 14)
        for px_, py_, r in ((0, 28, 37), (0, -20, 28)):
            tp.circle(*z(px_, py_), r + 4, fill=B)
        for px_, py_, r in ((0, 28, 37), (0, -20, 28)):
            tp.circle(*z(px_, py_), r, fill=(176, 92, 46))
        tp.poly([z(-6, -44), z(6, -44), z(5, -128), z(-5, -128)], fill=(80, 46, 34), outline=B, w=3)
        tp.circle(*z(0, -134), 8, fill=(80, 46, 34), outline=B, w=3)
        for i in range(4):
            tp.line([z(-4.5 + i * 3, -122), z(-7 + i * 4.6, 32)], 1.6, (240, 230, 210))
        o = 26 * math.sin(t * 2.6)
        tp.line([z(-72 + o, 8), z(70 + o, -2)], 4, (250, 240, 220))
        P.notas(tp, t, 214, 280, 124, 220, 3, (255, 220, 130), 0.9)
        P.notas(tp, t + 1, 288, 330, 104, 150, 2, (160, 226, 250), 0.7)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 190))
        x, y = 240, 250
        tp.poly([(x - 76, y + 104), (x - 76, y - 40)] + [(x + 76 * math.cos(math.pi + i * math.pi / 16), y - 40 + 74 * math.sin(math.pi + i * math.pi / 16)) for i in range(17)] + [(x + 76, y + 104)], fill=(150, 90, 54), outline=B, w=6)
        tp.circle(x, y - 34, 50, fill=(226, 190, 130), outline=B, w=5)
        for i in range(-2, 3):
            tp.line([(x + i * 18, y - 34 - math.sqrt(48 ** 2 - (i * 18) ** 2)), (x + i * 18, y - 34 + math.sqrt(48 ** 2 - (i * 18) ** 2))], 4, B)
        tp.rect(x - 44, y + 30, x + 44, y + 56, fill=(255, 240, 180), outline=B, w=4, r=4)
        tp.line([(x + 24 * s, y + 32), (x + 24 * s, y + 54)], 4, (214, 50, 50))
        for d in (-1, 1):
            tp.circle(x + d * 34, y + 78, 12, fill=(255, 206, 110), outline=B, w=4)
            for i in range(3):
                u = (t * 0.5 + i / 3) % 1
                tp.arc(x + d * 92, y - 34, 14 + 44 * u, (-46 if d > 0 else 134), (46 if d > 0 else 226), 6, (60, 110, 200))
        tp.text(94, 330, "19-05-1924", "arialblack", 16, B)
        tp.text(386, 330, "+1.000.000", "arialblack", 16, B)
        P.nota(tp, 78, 152 + 5 * s, 1.0, (60, 110, 200))
        pajaro(396, 128 - 4 * s, 0.8, -1)
    else:
        tp.rect(28, 82, 452, 360, fill=(28, 40, 92))
        tp.circle(396, 122, 24, fill=(255, 244, 200))
        tp.rect(28, 330, 452, 360, fill=(40, 90, 70))
        P.figura(tp, 178, 352, 1.06, (110, 100, 90), pelo=(90, 70, 56), brazos=(26, 60), codos=(66, 124), boca=0.45, falda=None, largo=False, pant=(80, 80, 100), sombrero=(150, 120, 80), borde=B)
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            P.nota(tp, 222 + 100 * u, 172 - 30 * math.sin(u * 3), 0.8, (160, 226, 250))
        for i in range(8):
            x = 60 + i * 38
            tp.circle(x, 327 + 4 * math.sin(i * 1.7), 28, fill=((50, 120, 84), (62, 136, 94))[i % 2], outline=B, w=4)
        tp.rect(32, 340, 354, 360, fill=(50, 120, 84))
        pajaro(382, 236, 1.25, -1)
        tp.line([(330, 262), (452, 268)], 10, (90, 60, 50))
        tp.text(392, 178 + 4 * s, "¿¿EH??", "arialblack", 27, (255, 220, 120))


SPEC = P.spec(
    643, "azul", "vals", ['TOCÓ A DÚO', 'CON UN', 'RUISEÑOR'], 'Beatrice', 'un pajaro', '¿¡CON UN PÁJARO!?',
    fondos=[(None, 85), ('la radio', 117), ('La sorpresa', 124)],
    poses=[(None, 'señala'), ('un pajaro', 'susto'), ('Beatrice', 'explica'), ('la radio', 'explica'), ('un millon', 'festeja'), ('La sorpresa', 'susto'), ('un imitador', 'susto'), ('Vos te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Beatrice', 'En mil', 'BEATRICE HARRISON', 'EN SU JARDÍN'), ('En mil', 'La sorpresa', '1924: EN VIVO', 'POR LA BBC'), ('La sorpresa', 'Vos te', 'ERA UN SEÑOR', 'SILBANDO')],
    preg=('Vos te', '¿Te hubieras', 'dado cuenta?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'En mil', 's': 'La sorpresa'})
