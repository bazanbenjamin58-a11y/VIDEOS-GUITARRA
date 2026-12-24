"""630 El Adagio de Albinoni no es de Albinoni."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=630, nombre='El Adagio de Albinoni no es de Albinoni', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 70),
           texto='¡El Adagio de Albinoni no es de Albinoni! Lo escribió un musicólogo italiano, Remo Giazotto, y lo publicó en mil novecientos cincuenta y ocho, cuando Albinoni llevaba doscientos años muerto. Decía que lo había armado con un pedacito de partitura encontrado en Dresde. ¿Dónde está ese pedacito? ¡Nadie lo vio jamás! ¿Vos le creés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "n"), 2.3)
    B = (70, 34, 24)
    P.tit(tp, w, ("DOS SIGLOS DESPUÉS", "SOLO UN PEDACITO", "¿Y DÓNDE ESTÁ?")[k], AC, m=44)
    s = math.sin(t * 2.2)
    tp.rect(40, 82, 440, 360, fill=(236, 218, 190))
    if k == 0:
        for d, x, nom, fe, c in ((0, 132, "ALBINONI", "MURIÓ EN 1751", (90, 120, 170)), (1, 348, "GIAZOTTO", "PUBLICÓ EN 1958", (70, 70, 80))):
            tp.rect(x - 74, 96, x + 74, 268, fill=(170, 116, 66), outline=B, w=5, r=4)
            tp.rect(x - 60, 110, x + 60, 254, fill=(214, 226, 226) if d else (226, 206, 170), outline=B, w=4)
            tp.poly(P.suave([(x - 52, 252), (x - 44, 218), (x, 204), (x + 44, 218), (x + 52, 252)]), fill=c, outline=B, w=4)
            if not d:
                for q in (-1, 1):
                    for j in range(4):
                        tp.circle(x + q * (30 + (j % 2) * 4), 150 + j * 17, 12, fill=(250, 246, 238), outline=B, w=3)
            tp.circle(x, 172, 31, fill=(244, 206, 170), outline=B, w=4)
            if d:
                tp.poly(P.suave([(x - 32, 168), (x - 30, 146), (x, 134), (x + 30, 146), (x + 32, 168), (x + 14, 152), (x - 14, 152)]), fill=(60, 44, 40), outline=B, w=3)
                for q in (-1, 1):
                    tp.circle(x + q * 11, 172, 9, outline=B, w=3)
            else:
                tp.poly(P.suave([(x - 34, 166), (x - 34, 142), (x, 128), (x + 34, 142), (x + 34, 166), (x + 14, 150), (x - 14, 150)]), fill=(250, 246, 238), outline=B, w=3)
            for q in (-1, 1):
                tp.circle(x + q * 11, 172, 3.4, fill=B)
            tp.arc(x, 180, 9, 20, 160, 3, B)
            tp.text(x, 292, nom, "arialblack", 23, AC)
            tp.text(x, 318, fe, "arialblack", 15.5, B)
        tp.line([(216, 182), (262, 182)], 7, AC)
        tp.poly([(258, 170), (276, 182), (258, 194)], fill=AC)
        tp.text(240, 342, "+ 207 AÑOS", "arialblack", 20, B)
    elif k == 1:
        x, y = 170, 218
        z = P.giro(x, y, 1, -5 + 2 * s)
        tp.poly([z(-92, -70), z(60, -76), z(74, -40), z(58, -14), z(80, 16), z(62, 44), z(70, 66), z(-20, 74), z(-44, 60), z(-90, 72)], fill=(255, 244, 214), outline=B, w=5)
        for i in range(5):
            tp.line([z(-78, -26 + i * 11), z(54, -26 + i * 11)], 2, (170, 140, 120))
        for i in range(5):
            a, b = z(-62 + i * 27, 8 - (i % 3) * 9)
            P.nota(tp, a, b, 0.72, B)
        X, Y = 330 + 8 * s, 230
        tp.line([(X + 44, Y + 46), (X + 86, Y + 94)], 18, B)
        tp.line([(X + 44, Y + 46), (X + 85, Y + 93)], 10, (170, 100, 60))
        tp.circle(X, Y, 62, fill=(226, 244, 250), outline=B, w=9)
        for i in range(5):
            tp.line([(X - 46, Y - 18 + i * 10), (X + 46, Y - 18 + i * 10)], 2.4, (170, 140, 120))
        P.nota(tp, X - 10, Y + 18, 1.2, B)
        tp.text(240, 336, "¿DRESDE, 1945?", "arialblack", 24, AC)
        P.notas(tp, t, 250, 420, 118, 152, 3, (190, 90, 60), 0.7)
    else:
        tp.rect(66, 118, 262, 318, fill=(190, 140, 84), outline=B, w=6, r=5)
        for j in range(3):
            y = 128 + j * 62
            ab = 26 if j == 1 else 0
            tp.rect(80 - ab * 0.3, y + ab * 0.3, 248 + ab * 0.3, y + 52 + ab * 0.3, fill=(214, 164, 104), outline=B, w=5, r=4)
            tp.rect(148, y + 22 + ab * 0.3, 180, y + 32 + ab * 0.3, fill=(250, 214, 110), outline=B, w=3, r=3)
        P.figura(tp, 350, 352, 1.08, (70, 70, 80), pelo=(60, 44, 40), brazos=(62 + 4 * s, 62 + 4 * s), codos=(82, 82), boca=0.0, falda=None, largo=False, pant=(60, 56, 66), lentes=True, borde=B)
        for i, (x, y) in enumerate(((290, 130), (416, 124))):
            tp.text(x, y + 6 * math.sin(t * 3 + i), "?", "arialblack", 54, AC)
        for i in range(4):
            u = (t * 0.3 + i / 4) % 1
            tp.circle(90 + i * 48 + 8 * math.sin(t + i), 114 - 24 * u, 3, fill=(170, 140, 110))


SPEC = P.spec(
    630, "lacre", "vals", ['EL ADAGIO', 'DE ALBINONI NO', 'ES DE ALBINONI'], 'Lo escribio', 'de Albinoni', '¿¡Y DE QUIÉN ES!?',
    fondos=[(None, 90), ('Decia que', 107), ('Donde esta', 114)],
    poses=[(None, 'señala'), ('de Albinoni', 'susto'), ('Lo escribio', 'explica'), ('muerto', 'susto'), ('Decia que', 'explica'), ('Nadie lo vio', 'susto'), ('Vos le', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lo escribio', 'Decia que', 'REMO GIAZOTTO,', 'AÑO 1958'), ('Decia que', 'Donde esta', '¿UN PEDACITO', 'DE PARTITURA?'), ('Donde esta', 'Vos le', 'JAMÁS LO', 'MOSTRÓ')],
    preg=('Vos le', '¿Vos le', 'creés?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'Decía que', 'n': 'Dónde está'})
