"""593 El himno de la hinchada salió del teatro."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=593, nombre='El himno de la hinchada salió del teatro', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 62),
           texto="¡El himno de esta hinchada salió de una obra de teatro! You'll Never Walk Alone es de Carousel, un musical de mil novecientos cuarenta y cinco. Una banda de Liverpool, Gerry and the Pacemakers, lo grabó en el sesenta y tres, y fue número uno. La cancha lo empezó a cantar… ¡y no paró más! ¿Qué canta tu hinchada?")


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("g", "c"), 2.3)
    B = (60, 20, 26)
    P.tit(tp, w, ("PRIMERO, EL MUSICAL", "DESPUÉS, EL DISCO", "¡Y LA TRIBUNA!")[k], AC, m=46)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(70, 60, 120))
        for i in range(14):
            tp.circle(60 + (i * 89) % 374, 94 + (i * 37) % 90, 2.6, fill=(255, 240, 190))
        tp.rect(96, 316, 394, 342, fill=(230, 90, 100), outline=B, w=5, r=6)
        tp.rect(120, 340, 370, 356, fill=(255, 214, 110), outline=B, w=4)
        tp.poly([(245, 96), (396, 170), (94, 170)], fill=(230, 70, 84), outline=B, w=5)
        for i in range(3):
            tp.poly([(245, 98), (124 + i * 100, 168), (166 + i * 100, 168)], fill=(255, 236, 200))
        for i in range(11):
            tp.circle(100 + i * 29, 172, 8, fill=(255, 236, 140) if (i + int(t * 5)) % 2 else (255, 150, 90), outline=B, w=2.4)
        for i in range(3):
            u = (i / 3 + t * 0.16) % 1
            x = 130 + 230 * u
            y = 256 + 15 * math.sin(t * 3 + i * 2)
            tp.line([(x, 180), (x, 316)], 8, B)
            tp.line([(x, 180), (x, 316)], 4, (255, 226, 130))
            c = ((250, 246, 240), (200, 140, 90), (150, 160, 190))[i]
            for dx in (-22, -10, 12, 24):
                tp.line([(x + dx, y + 8), (x + dx + (8 if dx > 0 else -8), y + 34)], 9, B)
                tp.line([(x + dx, y + 8), (x + dx + (8 if dx > 0 else -8), y + 33)], 5, c)
            tp.ellipse(x - 32, y - 14, x + 32, y + 16, fill=c, outline=B, w=4)
            tp.poly([(x + 18, y - 6), (x + 34, y - 38), (x + 58, y - 28), (x + 54, y - 18), (x + 40, y - 18), (x + 32, y + 6)], fill=c, outline=B, w=4)
            tp.circle(x + 43, y - 28, 2.6, fill=B)
            tp.rect(x - 14, y - 20, x + 14, y - 8, fill=(230, 70, 84), outline=B, w=3, r=4)
            tp.line([(x - 32, y - 2), (x - 46, y + 14 + 3 * s)], 7, B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(255, 196, 120))
        P.rayos(tp, 176, 222, 104, 126, 20, (255, 224, 170), t, 9)
        P.disco(tp, 176, 222, 92, (200, 50, 60), t, vueltas=0.7)
        tp.text(372, 164, "N.º", "arialblack", 40, B)
        z = P.giro(372, 238, 1 + 0.05 * s, -6)
        tp.text(*z(0, 0), "1", "arialblack", 128, (200, 40, 50))
        tp.text(372, 330, "1963", "arialblack", 30, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(60, 110, 80))
        for f_ in range(4):
            for i in range(9 - f_ % 2):
                x, y = 68 + (f_ % 2) * 22 + i * 44, 176 + f_ * 58
                P.monigote(tp, x, y + 2 * math.sin(t * 3 + i * 0.7), 0.6, (210, 40, 50) if (i + f_) % 3 else (250, 246, 240), pelo=((60, 40, 30), (200, 150, 80), (110, 70, 50))[(i + f_) % 3], brazos=(150, 150), boca=0.8, borde=B)
        for f_, y in enumerate((196, 282)):
            pts, ab = [], []
            for i in range(21):
                x = 44 + 402 * i / 20
                o = 7 * math.sin(t * 3 + i * 0.6 + f_)
                pts.append((x, y - 23 + o))
                ab.append((x, y + 21 + o))
            tp.poly(pts + ab[::-1], fill=(200, 30, 44) if f_ == 0 else (250, 246, 240), outline=B, w=4)
            txt = "NUNCA CAMINARÁS" if f_ == 0 else "SOLO"
            for j, ch in enumerate(txt):
                x = 245 + (j - (len(txt) - 1) / 2) * (24.5 if f_ == 0 else 44)
                tp.text(x, y + 7 * math.sin(t * 3 + (x - 44) / 402 * 12 + f_), ch, "arialblack", 26 if f_ == 0 else 34, WHITE if f_ == 0 else (200, 30, 44))


SPEC = P.spec(
    593, "rojo", "pop", ['EL HIMNO DE', 'LA HINCHADA', 'SALIÓ DEL TEATRO'], 'Carousel', 'teatro', '¿¡TEATRO!?',
    fondos=[(None, 103), ('Carousel', 91), ('la cancha', 103)],
    poses=[(None, 'señala'), ('teatro', 'susto'), ('Carousel', 'explica'), ('grabo', 'explica'), ('no paro mas', 'festeja'), ('tu hinchada', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Carousel', 'grabo', 'CAROUSEL, 1945:', 'UN MUSICAL'), ('grabo', 'la cancha', 'N.º 1 EN 1963,', 'EN LIVERPOOL'), ('la cancha', 'tu hinchada', 'TODO ANFIELD', 'CANTANDO')],
    preg=('tu hinchada', '¿Qué canta', 'tu hinchada?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'g': 'Gerry', 'c': 'la cancha'})
