"""525 Si ellos callaran, gritarían las piedras."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=525, nombre='Si ellos callaran, gritarían las piedras', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 68),
           texto='¡Quisieron callar a una multitud que cantaba, y mirá la respuesta! Jesús entraba a Jerusalén, y la gente alababa a los gritos. Unos fariseos le pidieron que los hiciera callar. Y él les dijo: si estos se callan, ¡van a gritar las piedras! Está en Lucas diecinueve. ¿Vos cantás fuerte, o bajito?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.35)
    B = (36, 40, 34)
    P.tit(tp, w, "¡GRITAN LAS PIEDRAS!" if c > 0.5 else "¡QUE SE CALLEN!", AC, m=33 if c > 0.5 else 42)
    tp.rect(28, 82, 452, 362, fill=(196, 230, 246))
    # ciudad
    tp.rect(28, 168, 452, 236, fill=(238, 208, 160))
    for i in range(12):
        tp.rect(30 + i * 36, 156, 48 + i * 36, 170, fill=(238, 208, 160))
    for x, h_ in ((96, 40), (212, 58), (326, 46), (410, 34)):
        tp.rect(x - 22, 168 - h_, x + 22, 236, fill=(250, 226, 184))
        tp.poly([(x - 22, 168 - h_)] + [(x - 22 * math.cos(math.pi * q / 8), 168 - h_ - 16 * math.sin(math.pi * q / 8)) for q in range(9)], fill=(224, 170, 110))
        tp.rect(x - 6, 184 - h_, x + 6, 202 - h_, fill=(150, 110, 80))
    tp.rect(28, 232, 452, 362, fill=(214, 188, 130))
    if c <= 0.5:
        for i in range(6):
            x = 60 + i * 47
            y = 300 + (i % 2) * 18
            q = 14 * math.sin(t * 5 + i)
            a = 150 + q
            P.monigote(tp, x, y, 0.82, ((200, 80, 70), (80, 130, 190), (230, 170, 70), (120, 90, 160), (90, 160, 110), (220, 120, 90))[i], pelo=((60, 40, 30), (34, 28, 30), (110, 74, 44))[i % 3], piel=((214, 160, 118), (236, 190, 150))[i % 2], brazos=(30, a), boca=0.3 + 0.7 * abs(math.sin(t * 6 + i)))
            r_ = math.radians(a)
            hx, hy = x + 0.82 * (18 + 36 * math.sin(r_)), y - 0.82 * 84 + 0.82 * 36 * math.cos(r_)
            f = P.giro(hx, hy, 0.62, 10 + q)
            tp.line([f(0, 6), f(0, -64)], 4, (90, 130, 60))
            for e in range(5):
                for d in (-1, 1):
                    tp.poly([f(0, -18 - e * 10), f(d * 26, -34 - e * 9), f(d * 24, -26 - e * 9)], fill=(100, 170, 80))
        P.notas(tp, t, 60, 290, 190, 111, 4, AC, 0.8)
        # el que pide silencio
        x, y = 388, 352
        tp.poly(P.suave([(x - 40, y), (x - 34, y - 88), (x - 10, y - 116), (x + 12, y - 116), (x + 34, y - 88), (x + 42, y)]), fill=(74, 84, 120), outline=B, w=5)
        for d in (-26, 26):
            tp.line([(x + d, y - 70), (x + d * 1.2, y - 4)], 4, (240, 240, 246))
        tp.circle(x, y - 142, 30, fill=(226, 176, 136), outline=B, w=4)
        tp.poly(P.suave([(x - 29, y - 140), (x - 22, y - 106), (x, y - 88), (x + 22, y - 106), (x + 29, y - 140), (x + 12, y - 124), (x - 12, y - 124)]), fill=(120, 116, 120), outline=B, w=3)
        tp.poly(P.suave([(x - 36, y - 146), (x - 30, y - 178), (x + 30, y - 178), (x + 36, y - 146), (x, y - 156)]), fill=(240, 240, 246), outline=B, w=4)
        for d in (-1, 1):
            tp.line([(x + d * 5, y - 146), (x + d * 19, y - 153)], 5, B)
            tp.circle(x + d * 11 - 3, y - 139, 3.4, fill=B)
        s = 3 * math.sin(t * 9)
        tp.line([(x - 30, y - 92), (x - 52, y - 82), (x - 12, y - 112 + s)], 20, B)
        tp.line([(x - 30, y - 92), (x - 52, y - 82), (x - 13, y - 111 + s)], 13, (74, 84, 120))
        tp.line([(x - 10, y - 112 + s), (x - 3, y - 134 + s)], 10, B)
        tp.line([(x - 10, y - 112 + s), (x - 3, y - 133 + s)], 6, (226, 176, 136))
        zz = 1 + 0.06 * math.sin(t * 8)
        tp.rect(236, 94, 348, 136, fill=WHITE, outline=B, w=4, r=12)
        tp.text(292, 115, "¡SHHH!", "arialblack", 22 * zz, (200, 50, 50))
    else:
        for i, (x, y, r) in enumerate(((92, 300, 44), (190, 322, 34), (286, 292, 50), (388, 316, 42), (142, 250, 26), (344, 246, 24), (238, 246, 20))):
            g = abs(math.sin(t * 7 + i * 1.3))
            j = 4 * abs(math.sin(t * 7 + i * 1.3))
            yy = y - j
            tp.ellipse(x - r * 0.95, y + r * 0.62, x + r * 0.95, y + r * 0.92, fill=(184, 156, 104))
            tp.poly(P.suave([(x - r, yy + r * 0.62), (x - r * 0.98, yy - r * 0.1), (x - r * 0.46, yy - r * 0.76), (x + r * 0.3, yy - r * 0.86), (x + r * 0.92, yy - r * 0.26), (x + r * 1.0, yy + r * 0.62)]), fill=((170, 172, 180), (150, 144, 140), (190, 178, 160))[i % 3], outline=B, w=4)
            tp.line([(x - r * 0.62, yy - r * 0.36), (x - r * 0.34, yy - r * 0.56)], 3, (220, 222, 226))
            for d in (-1, 1):
                tp.circle(x + d * r * 0.3, yy - r * 0.18, max(2.6, r * 0.09), fill=B)
            tp.ellipse(x - r * 0.24, yy + r * 0.24 - r * 0.2 * g, x + r * 0.24, yy + r * 0.26 + r * 0.24 * g, fill=(120, 30, 40), outline=B, w=2)
        P.notas(tp, t, 50, 430, 230, 96, 7, AC, 0.95)


SPEC = P.spec(
    525, "verde", "folk", ['LOS QUISIERON', 'CALLAR Y MIRÁ', 'LA RESPUESTA'], 'Jesus', 'callar', '¡SHHH!',
    fondos=[(None, 164), ('fariseos', 95), ('piedras', 159)],
    poses=[(None, 'señala'), ('callar', 'susto'), ('Jesus', 'explica'), ('fariseos', 'explica'), ('piedras', 'festeja'), ('cantas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jesus', 'fariseos', 'LA ENTRADA', 'A JERUSALÉN'), ('fariseos', 'si estos', 'PEDÍAN SILENCIO:', '¡QUE SE CALLEN!'), ('si estos', 'cantas', 'LUCAS 19:40,', '¡LAS PIEDRAS!')],
    preg=('cantas', '¿Cantás fuerte', 'o bajito?'),
    lado='der', transicion='barrido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'piedras'})
