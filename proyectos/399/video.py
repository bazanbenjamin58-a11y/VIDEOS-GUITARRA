"""399 El himno que se llama como un desodorante."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=399, nombre='El himno que se llama como un desodorante', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 66),
           texto='¡El himno de Nirvana se llama como un desodorante! Una amiga de Kurt Cobain escribió en su pared: Kurt huele a Teen Spirit. Él pensó que era una frase rebelde, y la usó de título. Meses después se enteró: ¡era el desodorante de su novia! ¿Vos lo sabías?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¿FRASE REBELDE?" if u < 0.5 else "¡ERA UNA MARCA!", AC, m=40)
    B = (22, 20, 26)
    tp.rect(28, 78, 452, 362, fill=(74, 48, 48))
    for r in range(8):
        y = 82 + r * 35
        for j in range(7):
            x0 = 28 + j * 72 - (36 if r % 2 else 0)
            a, b = max(31, x0 + 3), min(449, x0 + 69)
            if b - a > 8:
                c = 8 * ((r * 5 + j * 3) % 4)
                tp.rect(a, y, b, min(y + 31, 359), fill=(150 - c, 84 - c, 72 - c // 2), r=3)
    col = (240, 244, 236)
    for i, (s, x, y, m) in enumerate((("KURT", 126, 132, 62), ("HUELE A", 158, 206, 52), ("TEEN SPIRIT", 188, 280, 44))):
        n = len(s) if t > 0.2 else 0
        tp.text(x + 3, y + 4, s[:n], "arialblack", m, B)
        tp.text(x, y, s[:n], "arialblack", m, col)
        for j in range(3):
            xx = x - 60 + j * 52
            L = 12 + 10 * ((i + j) % 3) + 5 * math.sin(t + i + j)
            tp.line([(xx, y + m * 0.34), (xx, y + m * 0.34 + L)], 5, col)
    if u > 0.05:
        X, Y = 366, 216
        f = P.giro(X, Y, u, -8 + 4 * math.sin(t * 5))

        def R(a, b, c, d, fill, r=0):
            tp.poly(P.suave([f(a, b), f(c, b), f(c, d), f(a, d)], 4) if r else [f(a, b), f(c, b), f(c, d), f(a, d)], fill=fill, outline=B, w=4)
        R(-38, -96, 38, -30, (250, 250, 244), 1)
        R(-46, -46, 46, 96, (255, 130, 190))
        R(-46, 96, 46, 116, (120, 60, 160))
        R(-46, -14, 46, 58, (250, 250, 250))
        if u > 0.6:
            tp.text(X, Y + 12 * u, "TEEN", "arialblack", 24 * u, (120, 60, 160))
            tp.text(X, Y + 36 * u, "SPIRIT", "arialblack", 20 * u, (214, 50, 130))
            for j in range(3):
                q = (t * 0.8 + j / 3) % 1
                tp.circle(X - 30 + j * 30 + 8 * math.sin(q * 6), Y - 98 - 26 * q, 5 + 5 * q, fill=P.lerp3((255, 214, 236), (150, 84, 72), q))


SPEC = P.spec(
    399, "lima", "rock", ['EL HIMNO DE', 'NIRVANA ES… ¡UN', 'DESODORANTE!'], 'amiga', 'desodorante', '¡DESODORANTE!',
    fondos=[(None, 141), ('penso', 96), ('Meses', 103)],
    poses=[(None, 'señala'), ('desodorante', 'susto'), ('amiga', 'explica'), ('penso', 'explica'), ('Meses', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('amiga', 'penso', 'EN SU PARED DECÍA:', 'KURT HUELE A…'), ('penso', 'Meses', 'ÉL CREYÓ QUE ERA', 'UNA FRASE REBELDE'), ('Meses', 'Vos', 'ERA EL DESODORANTE', 'DE SU NOVIA')],
    preg=('Vos', '¿Vos', 'lo sabías?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'era el desodorante'})
