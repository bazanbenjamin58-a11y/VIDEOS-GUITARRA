"""532 El himno que no tiene letra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=532, nombre='El himno que no tiene letra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 70),
           texto='¡El himno de España no tiene letra! Es la Marcha Real, y suena sin palabras hace más de dos siglos y medio. En dos mil siete hicieron un concurso para ponerle una. Eligieron la ganadora… ¡y a los pocos días la retiraron! Por eso, en la cancha, la gente canta: ¡lo, lo, lo! ¿Qué letra le pondrías vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("con", "can"), 1.8)
    B = (52, 32, 20)
    P.tit(tp, w, ("¿Y LA LETRA?", "EL CONCURSO", "¡LO, LO, LO!")[k], AC, m=44)
    if k < 2:
        tp.rect(28, 82, 452, 362, fill=(255, 232, 196))
        g = P.giro(226, 222, 1, -3 + 1.2 * math.sin(t * 2))
        tp.poly([g(-164, -122), g(164, -122), g(164, 122), g(-164, 122)], fill=(255, 253, 244), outline=B, w=5)
        tp.text(*g(0, -98), "MARCHA REAL", "arialblack", 22, B)
        for f in range(2):
            y0 = -66 + f * 96
            for i in range(5):
                tp.line([g(-146, y0 + i * 9), g(146, y0 + i * 9)], 2, (150, 130, 110))
            for i in range(7):
                yy = y0 + (36, 27, 18, 27, 9, 18, 0)[(i + f * 2) % 7]
                on = int(t * 3.2) % 14 == i + 7 * f
                co = AC if on else B
                a, b = g(-120 + i * 40, yy)
                tp.ellipse(a - 8, b - 6, a + 8, b + 6, fill=co)
                tp.line([(a + 7, b), (a + 7, b - 30)], 3.4, co)
            if k == 0:
                for i in range(5):
                    tp.line([g(-138 + i * 58, y0 + 58), g(-98 + i * 58, y0 + 58)], 5, (220, 200, 176))
            else:
                e = (t - TT["con"]) if TT else (t % 1.8)
                for i in range(5):
                    u = max(0, min(1, e * 2.4 - i * 0.5 - f * 1.6))
                    if u > 0:
                        pts = [g(-138 + i * 58 + 42 * q / 8 * u, y0 + 58 + 4 * math.sin(q * 1.9 + i)) for q in range(9)]
                        tp.line(pts, 4, (60, 90, 190))
        r_ = P.paso(t, TT, "ret", dur=0.18) if TT else (1 if (t % 1.8) > 1.1 and k == 1 else 0)
        if r_ > 0.05 and k == 1:
            z = P.giro(232, 226, 2.2 - 1.2 * r_, -14)
            tp.poly([z(-132, -36), z(132, -36), z(132, 36), z(-132, 36)], fill=(255, 253, 244), outline=(214, 40, 50), w=8)
            tp.text(*z(0, 0), "RETIRADA", "arialblack", 40 * (2.2 - 1.2 * r_), (214, 40, 50))
        else:
            f = P.giro(414, 316 + 3 * math.sin(t * 6), 1, 34)
            tp.poly([f(-7, -56), f(7, -56), f(7, 10), f(0, 28), f(-7, 10)], fill=(250, 200, 70), outline=B, w=4)
            tp.poly([f(-3, 20), f(3, 20), f(0, 28)], fill=B)
    else:
        tp.rect(28, 82, 452, 362, fill=(170, 212, 240))
        for f in range(4):
            y = 118 + f * 24
            tp.rect(28, y, 452, y + 26, fill=((130, 60, 60), (150, 70, 66))[f % 2])
            for i in range(17):
                x = 40 + i * 25
                o = abs(math.sin(t * 3.4 + i * 0.3 + f))
                tp.circle(x, y + 8 - 4 * o, 8, fill=((230, 180, 60), (206, 50, 50), (250, 236, 210))[(i + f) % 3])
                tp.circle(x, y - 1 - 4 * o, 5, fill=((236, 190, 150), (200, 146, 106))[(i * 3 + f) % 2])
        tp.rect(28, 214, 452, 362, fill=(96, 176, 92))
        for i in range(4):
            tp.rect(28 + i * 106, 214, 81 + i * 106, 362, fill=(108, 190, 102))
        for i in range(5):
            x = 80 + i * 80
            P.monigote(tp, x, 350, 0.98, (206, 40, 48), pelo=((60, 40, 30), (30, 24, 26), (190, 150, 80), (90, 56, 34), (40, 30, 30))[i], piel=((236, 190, 150), (170, 114, 78), (240, 204, 172), (224, 172, 130), (120, 78, 52))[i], brazos=(18, 34), boca=0.35 + 0.65 * abs(math.sin(t * 5.4 + i * 0.5)), pant=(44, 60, 130))
            tp.circle(x + 7, 350 - 76, 5, fill=(250, 210, 70), outline=B, w=1)
        n = int(t * 2.6) % 4
        for i in range(3):
            if i < n:
                x = 122 + i * 118
                z = 1 + 0.1 * math.sin(t * 9 + i)
                tp.rect(x - 42, 150 - 6 * (i % 2), x + 42, 200 - 6 * (i % 2), fill=WHITE, outline=B, w=4, r=14)
                tp.text(x, 175 - 6 * (i % 2), "¡LO!", "arialblack", 30 * z, AC)


SPEC = P.spec(
    532, "naranja", "epica", ['ESTE HIMNO', 'NO TIENE', 'LETRA'], 'Marcha', 'letra', '¿Y LA LETRA?',
    fondos=[(None, 103), ('concurso', 107), ('cancha', 103)],
    poses=[(None, 'señala'), ('letra', 'susto'), ('Marcha', 'explica'), ('concurso', 'explica'), ('cancha', 'festeja'), ('pondrias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Marcha', 'concurso', 'LA MARCHA REAL,', 'DE 1770'), ('concurso', 'Por eso', 'UN CONCURSO PARA', 'PONERLE LETRA'), ('Por eso', 'pondrias', 'LA GENTE LA', 'TARAREA')],
    preg=('pondrias', '¿Qué letra', 'le pondrías?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'con': 'concurso', 'ret': 'retiraron', 'can': 'cancha'})
