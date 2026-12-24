"""696 El himno de ciento cincuenta y ocho estrofas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=696, nombre='El himno de ciento cincuenta y ocho estrofas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 74),
           texto='¡El himno de Grecia tiene ciento cincuenta y ocho estrofas! Si lo cantaran entero, el partido no empezaría nunca. Lo escribió Dionisio Solomós en mil ochocientos veintitrés, como un poema a la libertad. ¿Y cuántas se cantan? ¡Solo dos! Otra rareza: Chipre usa el mismo himno, letra y música incluidas. Dos países, una sola canción. ¿Te sabés entero el tuyo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "o"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("ESTROFA %d…" % (2 + int(t * 9) % 157), "¡CON DOS ALCANZA!", "DOS PAÍSES, UN HIMNO")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def grecia(x, y, e):
        n = 10
        yy = [y + 4 * e * math.sin(t * 5 + j * 0.7) for j in range(n + 1)]
        for i in range(9):
            a = [(x + j * 15 * e, yy[j] + i * 10.6 * e) for j in range(n + 1)]
            b = [(q, r + 10.8 * e) for q, r in a]
            tp.poly(a + b[::-1], fill=(40, 110, 200) if i % 2 == 0 else WHITE)
        tp.poly([(x + j * 15 * e, yy[j]) for j in range(5)] + [(x + j * 15 * e, yy[j] + 53 * e) for j in range(4, -1, -1)], fill=(40, 110, 200))
        tp.line([(x + 30 * e, yy[2]), (x + 30 * e, yy[2] + 53 * e)], 10 * e, WHITE)
        tp.line([(x + j * 15 * e, yy[j] + 26 * e) for j in range(5)], 10 * e, WHITE)
        a = [(x + j * 15 * e, yy[j]) for j in range(n + 1)]
        tp.poly(a + [(q, r + 95.6 * e) for q, r in a[::-1]], outline=B, w=5 * e)
        tp.line([(x, y - 14 * e), (x, y + 200 * e)], 8 * e, B)

    def chipre(x, y, e):
        n = 10
        yy = [y + 4 * e * math.sin(t * 5 + 2 + j * 0.7) for j in range(n + 1)]
        a = [(x + j * 15 * e, yy[j]) for j in range(n + 1)]
        tp.poly(a + [(q, r + 95.6 * e) for q, r in a[::-1]], fill=WHITE, outline=B, w=5 * e)
        cx, cy = x + 78 * e, yy[5] + 38 * e
        tp.poly(P.suave([(cx - 36 * e, cy + 8 * e), (cx - 22 * e, cy - 8 * e), (cx + 6 * e, cy - 9 * e), (cx + 42 * e, cy - 26 * e), (cx + 20 * e, cy - 2 * e), (cx + 14 * e, cy + 12 * e), (cx - 10 * e, cy + 17 * e)]), fill=(230, 150, 50))
        for d in (-1, 1):
            tp.line([(cx + d * 4 * e, cy + 40 * e), (cx + d * 24 * e, cy + 28 * e)], 5 * e, (90, 140, 70))
            for i in range(3):
                tp.ellipse(cx + d * (9 + i * 7) * e - 4 * e, cy + (28 - i * 4) * e - 3 * e, cx + d * (9 + i * 7) * e + 4 * e, cy + (28 - i * 4) * e + 4 * e, fill=(90, 140, 70))
        tp.line([(x, y - 14 * e), (x, y + 200 * e)], 8 * e, B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(150, 210, 250))
        tp.rect(28, 262, 452, 360, fill=(100, 180, 90))
        for i in range(6):
            tp.rect(28 + i * 71, 262, 63 + i * 71, 360, fill=(116, 196, 104))
        tp.line([(28, 270), (452, 270)], 4, WHITE)
        y = 86
        for i in range(5):
            x0 = 262 + (i % 2) * 4
            tp.rect(x0, y + i * 48, x0 + 118, y + (i + 1) * 48 + 2, fill=(255, 250, 236))
        tp.line([(262, 86), (262, 326)], 5, B)
        tp.line([(380, 86), (380, 326)], 5, B)
        for i in range(17):
            yy = 92 + (i * 14.4 + t * 60) % 230
            tp.line([(278, yy), (278 + (88 if i % 4 != 3 else 50), yy)], 4, (120, 130, 160))
        tp.poly(P.suave([(256, 322), (386, 322), (392, 344), (330, 352), (250, 344)]), fill=(240, 230, 210), outline=B, w=5)
        for i, x in enumerate((78, 146, 214)):
            P.figura(tp, x, 354, 0.86, (40, 110, 200), pelo=((60, 44, 36), (110, 70, 50), (40, 30, 34))[i], barba=(60, 44, 36) if i == 0 else None, brazos=(20, -40), codos=(20, -84), boca=0.2, falda=None, largo=False, pant=WHITE, borde=B)
            q = (t * 0.7 + i * 0.3) % 1
            tp.text(x + 26, 172 - 20 * q, "Z", "arialblack", 15 + 6 * q, B)
        tp.circle(420, 340, 15, fill=WHITE, outline=B, w=4)
        tp.poly([(420 + 6 * math.cos(q), 340 + 6 * math.sin(q)) for q in [i * 1.257 for i in range(5)]], fill=B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(214, 230, 250))
        for i in range(158):
            x, y = 46 + (i % 20) * 20.4, 114 + (i // 20) * 27
            on = i < 2
            e = 8 + (3 * abs(math.sin(t * 5)) if on else 0)
            tp.rect(x - e, y - e * 1.1, x + e, y + e * 1.1, fill=(40, 110, 200) if on else (246, 248, 252), outline=B if on else (150, 170, 200), w=4 if on else 2, r=3)
        P.rayos(tp, 56, 114, 27, 36, 10, (240, 150, 40), t, 4)
        tp.text(240, 340, "2 DE 158", "arialblack", 26, (30, 90, 190))
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 180))
        tp.rect(28, 334, 452, 360, fill=(190, 160, 120))
        grecia(56, 118, 1.06)
        chipre(262, 118, 1.06)
        tp.text(136, 258, "GRECIA", "arialblack", 24, (30, 90, 190))
        tp.text(346, 258, "CHIPRE", "arialblack", 24, (200, 110, 20))
        for i, x in enumerate((104, 176, 312, 384)):
            P.monigote(tp, x, 352 - 3 * abs(math.sin(t * 4 + i)), 0.42, ((40, 110, 200), WHITE, (230, 150, 50), WHITE)[i], ((60, 44, 36), (150, 100, 60))[i % 2], (244, 206, 170), brazos=(30, 30), boca=1, borde=B, pant=(60, 70, 110))
        P.nota(tp, 240, 300 + 4 * s, 0.9, (30, 90, 190))


SPEC = P.spec(
    696, "azul", "epica", ['¡UN HIMNO DE', '158 ESTROFAS!', '¿QUIÉN AGUANTA?'], 'Si lo', 'ciento cincuenta', '¿¡158!?',
    fondos=[(None, 129), ('Lo escribio', 107), ('Otra rareza', 92)],
    poses=[(None, 'señala'), ('ciento cincuenta', 'susto'), ('Si lo', 'festeja'), ('Lo escribio', 'explica'), ('Y cuantas', 'susto'), ('Solo dos', 'festeja'), ('Otra rareza', 'explica'), ('Te sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Si lo', 'Y cuantas', 'SOLOMÓS LO', 'ESCRIBIÓ EN 1823'), ('Y cuantas', 'Otra rareza', 'SE CANTAN SOLO', 'DOS ESTROFAS'), ('Otra rareza', 'Te sabes', 'GRECIA Y CHIPRE:', 'EL MISMO HIMNO')],
    preg=('Te sabes', '¿Te sabés', 'entero el tuyo?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'Y cuántas', 'o': 'Otra rareza'})
