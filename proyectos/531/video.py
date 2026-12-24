"""531 La canción que avisaba del peligro."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=531, nombre='La canción que avisaba del peligro', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡Cuentan que esta canción avisaba si había peligro! Harriet Tubman escapó de la esclavitud, y volvió muchas veces para rescatar a otros. Según su primera biografía, cantaba Go Down, Moses, y los que estaban escondidos entendían la señal. ¡Por eso a ella le decían Moisés! ¿Qué canción usarías vos como clave?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.8)
    B = (10, 12, 22)
    P.tit(tp, w, "¡CAMINO LIBRE!" if c > 0.5 else "ESCONDIDOS…", AC, m=43)
    tp.rect(34, 82, 446, 360, fill=(26, 34, 66))
    for i in range(20):
        tp.circle(40 + (i * 83) % 398, 88 + (i * 41) % 110, 1.6 + (i + int(t * 3)) % 3 * 0.5, fill=(220, 226, 250))
    # la estrella del norte
    z = 1 + 0.18 * math.sin(t * 4)
    x, y = 366, 118
    tp.poly([(x, y - 22 * z), (x + 5, y - 5), (x + 22 * z, y), (x + 5, y + 5), (x, y + 22 * z), (x - 5, y + 5), (x - 22 * z, y), (x - 5, y - 5)], fill=(255, 236, 150))
    tp.poly([(34, 260)] + [(34 + i * 10.3, 246 - 16 * math.sin(i * 0.3 + 1)) for i in range(41)] + [(446, 260), (446, 360), (34, 360)], fill=(26, 60, 58))
    tp.rect(34, 306, 446, 360, fill=(36, 78, 62))
    for i, (x, h_) in enumerate(((56, 170), (118, 130), (428, 160), (300, 112), (244, 96))):
        tp.rect(x - 7, 306 - h_ * 0.4, x + 7, 312, fill=(50, 38, 42))
        for q in range(3):
            r = h_ * (0.34 - q * 0.07)
            yy = 306 - h_ * (0.34 + q * 0.22)
            tp.poly([(max(34, x - r), yy), (min(446, x + r), yy), (x, yy - h_ * 0.34)], fill=((20, 54, 50), (26, 66, 58))[i % 2])
    # Harriet con el farol
    x, y = 150 + (26 * min(1, max(0, (t - TT["x"]) / 4)) if TT else 0), 348
    s = math.sin(t * 4)
    lx, ly = x + 54, y - 76 + 3 * s
    for r, col in ((62, (52, 62, 70)), (44, (92, 86, 70)), (28, (160, 132, 74))):
        tp.circle(lx, ly, r + 2 * s, fill=col)
    tp.poly(P.suave([(x - 42, y), (x - 30, y - 62), (x - 24, y - 100), (x - 8, y - 114), (x + 10, y - 114), (x + 24, y - 100), (x + 28, y - 62), (x + 40, y)]), fill=(110, 74, 96), outline=B, w=5)
    tp.poly([(x - 21, y - 108), (x + 22, y - 108), (x + 30, y - 78), (x, y - 62), (x - 30, y - 78)], fill=(196, 160, 110), outline=B, w=4)
    tp.line([(x + 20, y - 92), (x + 42, y - 88), (lx, ly - 22)], 17, B)
    tp.line([(x + 20, y - 92), (x + 42, y - 88), (lx, ly - 21)], 10, (110, 74, 96))
    tp.circle(lx, ly - 24, 7, fill=(120, 76, 50), outline=B, w=3)
    tp.rect(lx - 11, ly - 14, lx + 11, ly + 16, fill=(255, 226, 120), outline=B, w=4, r=4)
    tp.line([(lx - 13, ly + 16), (lx + 13, ly + 16)], 6, B)
    tp.circle(x, y - 136, 25, fill=(120, 76, 50), outline=B, w=4)
    tp.poly(P.suave([(x - 28, y - 132), (x - 26, y - 158), (x, y - 168), (x + 26, y - 158), (x + 28, y - 132), (x + 12, y - 148), (x - 12, y - 148)]), fill=(200, 70, 60), outline=B, w=4)
    tp.circle(x + 25, y - 128, 7, fill=(200, 70, 60), outline=B, w=3)
    for d in (-1, 1):
        tp.circle(x + d * 9 + 2, y - 137, 3, fill=B)
    g = abs(math.sin(t * 4.4))
    tp.ellipse(x - 5, y - 124 - 2 * g, x + 7, y - 122 + 4 * g, fill=(170, 50, 50))
    for i in range(4):
        u = (t * 0.42 + i * 0.25) % 1
        P.nota(tp, x + 40 + 210 * u, y - 168 - 20 * math.sin(u * 7), 0.82, P.lerp3(AC, (120, 110, 90), u * 0.7))
    # los que esperan entre los arbustos
    for i, x in enumerate((276, 340, 404)):
        sub = c * (1 if i != 1 else 0.86)
        y = 352 - 56 * sub
        pi = ((120, 76, 50), (150, 98, 66), (104, 64, 44))[i]
        ro = ((90, 130, 170), (210, 150, 70), (150, 80, 80))[i]
        if sub > 0.05:
            tp.poly([(x - 19, 352), (x - 16, y + 24), (x + 16, y + 24), (x + 19, 352)], fill=ro, outline=B, w=4)
        tp.circle(x, y + 6 - 8 * (1 - sub), 17, fill=pi, outline=B, w=4)
        tp.poly(P.suave([(x - 18, y + 2 - 8 * (1 - sub)), (x - 14, y - 12 - 8 * (1 - sub)), (x, y - 17 - 8 * (1 - sub)), (x + 14, y - 12 - 8 * (1 - sub)), (x + 18, y + 2 - 8 * (1 - sub)), (x, y - 5 - 8 * (1 - sub))]), fill=(24, 20, 24))
        par = (t + i * 0.9) % 2.6 > 2.4
        for d in (-1, 1):
            if par:
                tp.line([(x + d * 7 - 3, y + 5 - 8 * (1 - sub)), (x + d * 7 + 3, y + 5 - 8 * (1 - sub))], 3, B)
            else:
                tp.circle(x + d * 7, y + 5 - 8 * (1 - sub), 4.4, fill=WHITE)
                tp.circle(x + d * 7 - 1.4, y + 5 - 8 * (1 - sub), 2.2, fill=B)
        if sub > 0.6:
            tp.arc(x, y + 9, 6, 20, 160, 3, B)
        for a, b, r in ((-22, 0, 17), (0, -4, 20), (22, 0, 17)):
            tp.circle(max(34 + r, min(446 - r, x + a)), 352 + b + 6, r * 0.9, fill=((40, 104, 76), (48, 118, 84))[(i + (a > 0)) % 2], outline=(18, 50, 42), w=3)
    tp.rect(34, 356, 446, 360, fill=(36, 78, 62))


SPEC = P.spec(
    531, "oro", "folk", ['ESTA CANCIÓN', 'AVISABA SI', 'HABÍA PELIGRO'], 'Harriet', 'peligro', '¡SHHH!',
    fondos=[(None, 124), ('biografia', 107), ('Moises', 85)],
    poses=[(None, 'señala'), ('peligro', 'susto'), ('Harriet', 'explica'), ('cantaba', 'explica'), ('Moises', 'festeja'), ('clave', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Harriet', 'biografia', 'HARRIET TUBMAN,', 'SIGLO DIECINUEVE'), ('biografia', 'Por eso', 'GO DOWN, MOSES,', 'COMO SEÑAL'), ('Por eso', 'clave', 'LE DECÍAN', 'MOISÉS')],
    preg=('clave', '¿Qué canción', 'de clave?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'entendian'})
