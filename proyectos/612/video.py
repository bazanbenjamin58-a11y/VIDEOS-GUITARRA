"""612 Murió sin saber que era un éxito."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=612, nombre='Murió sin saber que era un éxito', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 72),
           texto='¡Murió creyendo que su obra era un fracaso, y hoy la canta el mundo! En mil ochocientos setenta y cinco, Georges Bizet estrenó Carmen en París. El público quedó helado, y la prensa la destrozó. Tres meses después, Bizet murió con treinta y seis años. A los pocos meses, Viena la ovacionó, y no paró más. ¿Qué aria reconocés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("m", "v"), 2.3)
    B = (64, 24, 24)
    P.tit(tp, w, ("PARÍS, 1875", "NUNCA LO SUPO", "¡TORERO, AH, TORERO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def carmen(x, y, e, boca):
        for i in range(4):
            a = 26 * math.sin(t * 2.4 + i * 0.4)
            tp.ellipse(x - (64 - i * 9) * e + a * 0.3, y - (30 + i * 22) * e, x + (64 - i * 9) * e + a * 0.3, y - (2 + i * 22) * e, fill=(214, 40, 50) if i % 2 == 0 else (40, 30, 40), outline=B, w=4)
        P.figura(tp, x, y, e, (214, 40, 50), pelo=(40, 26, 28), brazos=(150 + 8 * s, 64), codos=(24, 74), boca=boca, falda=None, pant=(214, 40, 50), borde=B)
        for i in range(4):
            tp.ellipse(x - (60 - i * 9) * e + 6 * s, y - (28 + i * 21) * e, x + (60 - i * 9) * e + 6 * s, y - (2 + i * 21) * e, fill=(214, 40, 50) if i % 2 == 0 else (54, 34, 44), outline=B, w=4)
        for j in range(5):
            q = j * 1.257
            tp.circle(x + 25 * e + 8 * e * math.cos(q), y - 193 * e + 8 * e * math.sin(q), 7 * e, fill=(240, 60, 70), outline=B, w=2)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(96, 40, 46))
        tp.poly([(240, 90), (150, 330), (330, 330)], fill=(180, 110, 90))
        carmen(240, 316, 0.98, 0.7)
        tp.rect(40, 312, 440, 360, fill=(50, 26, 32))
        for i in range(7):
            x = 66 + i * 58
            tp.circle(x, 334, 20, fill=((90, 60, 50), (170, 160, 150), (60, 44, 44))[i % 3], outline=B, w=4)
        for i, (x, y, tx) in enumerate(((96, 122, "¡MALA!"), (384, 122, "PUAJ"), (92, 214, "…"), (392, 214, "¡NO!"))):
            tp.rect(x - 48, y - 20, x + 48, y + 20, fill=(250, 240, 220), outline=B, w=4, r=8)
            tp.text(x, y, tx, "arialblack", 21, (170, 40, 40))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(206, 196, 190))
        tp.rect(76, 104, 262, 322, fill=(140, 92, 54), outline=B, w=6, r=4)
        tp.rect(94, 122, 244, 304, fill=(236, 220, 190), outline=B, w=4)
        P.monigote(tp, 169, 340, 1.5, (50, 46, 60), pelo=(110, 70, 40), brazos=(14, 14), borde=B) if False else None
        tp.poly(P.suave([(112, 304), (122, 252), (169, 236), (216, 252), (226, 304)]), fill=(50, 46, 60), outline=B, w=4)
        tp.circle(169, 200, 42, fill=(240, 200, 166), outline=B, w=4)
        tp.poly(P.suave([(126, 206), (140, 256), (169, 270), (198, 256), (212, 206), (190, 222), (148, 222)]), fill=(120, 76, 44), outline=B, w=4)
        tp.poly(P.suave([(124, 196), (128, 158), (169, 146), (210, 158), (214, 196), (196, 176), (142, 176)]), fill=(120, 76, 44), outline=B, w=4)
        for d in (-1, 1):
            tp.circle(169 + d * 15, 198, 11, outline=B, w=4)
            tp.circle(169 + d * 15, 198, 3.6, fill=B)
        tp.line([(165, 198), (173, 198)], 3, B)
        tp.poly([(244, 104), (262, 104), (262, 170), (190, 104)], fill=(40, 36, 44))
        tp.text(352, 140, "GEORGES", "arialblack", 24, B)
        tp.text(352, 172, "BIZET", "arialblack", 34, (170, 40, 40))
        tp.text(352, 222, "1838", "arialblack", 26, B)
        tp.line([(320, 244), (384, 244)], 4, B)
        tp.text(352, 266, "1875", "arialblack", 26, B)
        P.notas(tp, t * 0.6, 292, 412, 300, 340, 4, (150, 120, 110), 0.8)
    else:
        tp.rect(40, 82, 440, 360, fill=(240, 170, 90))
        P.rayos(tp, 240, 226, 104, 126, 18, (255, 224, 140), t, 9)
        carmen(240, 340, 1.12, 0.9)
        for i in range(10):
            u = (t * 0.5 + i / 10) % 1
            x, y = 54 + (i * 43) % 380, 104 + 226 * u
            if abs(x - 240) > 60:
                for j in range(4):
                    q = j * 1.57 + t
                    tp.circle(x + 6 * math.cos(q), y + 6 * math.sin(q), 6, fill=(230, 40, 60), outline=B, w=1.6)
        for x in (92, 388):
            tp.text(x, 346, "¡BRAVO!", "arialblack", 20 + 2 * s, B)


SPEC = P.spec(
    612, "lacre", "milonga", ['MURIÓ', 'CREYENDO QUE', 'HABÍA FRACASADO'], 'En mil', 'fracaso', '¡QUÉ INJUSTO!',
    fondos=[(None, 142), ('Tres meses', 101), ('Viena', 91)],
    poses=[(None, 'señala'), ('fracaso', 'susto'), ('En mil', 'explica'), ('Tres meses', 'explica'), ('Viena', 'festeja'), ('Que aria', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En mil', 'Tres meses', 'CARMEN, 1875:', 'SILENCIO Y CRÍTICAS'), ('Tres meses', 'Viena', 'BIZET MURIÓ', 'A LOS 36'), ('Viena', 'Que aria', '¡OVACIÓN!', 'Y NO PARÓ MÁS')],
    preg=('Que aria', '¿Qué aria', 'reconocés?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'Tres meses', 'v': 'Viena'})
