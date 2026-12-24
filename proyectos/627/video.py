"""627 Merceditas dijo que no."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=627, nombre='Merceditas dijo que no', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 74),
           texto='¡Merceditas existió, y le dijo que no! Ramón Ríos la conoció en un baile de Humboldt, Santa Fe, en mil novecientos treinta y nueve. Se escribieron cartas durante años, y cuando él llegó con los anillos, ella lo rechazó. ¿Qué hizo Ramón? Este chamamé. Lo cantó medio mundo, y décadas después volvieron a encontrarse. ¿Le dedicaste una canción a alguien?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "h"), 2.3)
    B = (34, 56, 44)
    P.tit(tp, w, ("SE CONOCIERON BAILANDO", "¿TE CASÁS CONMIGO?", "MERCEDITAS")[k], AC, m=44)
    s = math.sin(t * 2.2)

    def ella(x, y, e, br, co, boca, pz=0):
        P.figura(tp, x, y, e, (250, 214, 90), pelo=(236, 190, 100), brazos=br, codos=co, boca=boca, paso_=pz, borde=B)
        tp.circle(x + 24 * e, y - 194 * e, 8 * e, fill=(240, 90, 110), outline=B, w=3)

    def el(x, y, e, br, co, boca, pz=0, g=None):
        P.figura(tp, x, y, e, (240, 244, 240), pelo=(50, 36, 34), brazos=br, codos=co, boca=boca, falda=None, largo=False, pant=(70, 80, 110), paso_=pz, faja=(200, 60, 60), guita=g, borde=B)
        tp.poly([(x - 10 * e, y - 146 * e), (x + 10 * e, y - 146 * e), (x, y - 126 * e)], fill=(210, 60, 60), outline=B, w=3)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(60, 70, 110))
        for i in range(15):
            tp.circle(40 + (i * 79) % 400, 92 + (i * 31) % 80, 2, fill=(255, 246, 200))
        tp.line([(29, 118)] + [(52 + i * 54, 118 + 8 * math.sin(i * 1.5)) for i in range(8)] + [(451, 112)], 3, B)
        for i in range(8):
            x = 52 + i * 54
            tp.circle(x, 124 + 8 * math.sin(i * 1.5), 8, fill=((255, 224, 120), (255, 150, 120), (150, 220, 160))[i % 3], outline=B, w=2)
        tp.rect(28, 300, 452, 360, fill=(190, 140, 90))
        q = 9 * math.sin(t * 4)
        el(196 + q * 0.4, 346, 1.0, (24, 86), (10, -4), 0.5, q)
        ella(292 + q * 0.4, 346, 0.98, (86, 30), (-4, 20), 0.5, -q)
        P.notas(tp, t, 50, 140, 160, 280, 3, (255, 224, 120), 0.8)
        P.notas(tp, t + 1, 350, 440, 160, 280, 3, (255, 224, 120), 0.8)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 244))
        tp.poly([(28, 290)] + [(28 + i * 42.4, 288 - 6 * (i % 2)) for i in range(11)] + [(452, 360), (28, 360)], fill=(240, 206, 100))
        for i in range(16):
            x = 40 + i * 27
            tp.line([(x, 356), (x + 4 * s, 318 - (i % 3) * 5)], 3, (200, 150, 60))
            tp.ellipse(x + 4 * s - 5, 300 - (i % 3) * 5, x + 4 * s + 5, 322 - (i % 3) * 5, fill=(230, 180, 70), outline=B, w=2)
        el(128, 350, 1.02, (22, 74), (14, 12), -0.6)
        tp.rect(186, 228, 222, 250, fill=(90, 60, 130), outline=B, w=4, r=4)
        for d in (-1, 1):
            tp.circle(204 + d * 7, 220, 8, outline=(240, 190, 70), w=4)
        ella(352, 350, 1.02, (76, 76), (100, 100), -0.4)
        tp.ellipse(196, 100, 306, 164, fill=WHITE, outline=B, w=5)
        tp.poly([(290, 146), (318, 172), (300, 134)], fill=WHITE)
        tp.text(251, 132, "NO…", "arialblack", 34, (200, 60, 60))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 170))
        P.rayos(tp, 150, 226, 116, 134, 16, (255, 240, 200), t, 8)
        el(142, 350, 1.06, (18, 18), (0, 0), 0.8 if s > -0.3 else 0.3, 0, "criolla")
        x, y = 348, 222
        for i in range(12):
            a = i * 0.5236
            tp.circle(x + 82 * math.cos(a), y + 92 * math.sin(a), 13, fill=((240, 110, 120), (250, 214, 90))[i % 2], outline=B, w=3)
        tp.ellipse(x - 74, y - 84, x + 74, y + 84, fill=(200, 230, 214), outline=B, w=5)
        tp.poly(P.suave([(x - 40, y + 30), (x - 48, y - 30), (x - 26, y - 62), (x + 26, y - 62), (x + 48, y - 30), (x + 40, y + 30)]), fill=(236, 190, 100), outline=B, w=4)
        tp.poly(P.suave([(x - 52, y + 70), (x - 30, y + 38), (x + 30, y + 38), (x + 52, y + 70)]), fill=(250, 214, 90), outline=B, w=4)
        tp.circle(x, y - 12, 34, fill=(244, 206, 170), outline=B, w=4)
        tp.poly(P.suave([(x - 35, y - 8), (x - 34, y - 34), (x - 10, y - 52), (x + 18, y - 50), (x + 35, y - 30), (x + 35, y - 8), (x + 18, y - 30), (x - 12, y - 32)]), fill=(236, 190, 100), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 12, y - 8, 4, fill=B)
        tp.arc(x, y + 2, 12, 20, 160, 4, B)
        P.notas(tp, t, 208, 262, 110, 200, 3, (60, 130, 90), 0.9)


SPEC = P.spec(
    627, "verde", "folk", ['MERCEDITAS', 'EXISTIÓ… Y LE', 'DIJO QUE NO'], 'Ramon', 'que no', '¡AY, RAMÓN!',
    fondos=[(None, 121), ('Se escribieron', 110), ('Este chamame', 93)],
    poses=[(None, 'señala'), ('que no', 'susto'), ('Ramon', 'explica'), ('anillos', 'susto'), ('Este chamame', 'festeja'), ('decadas', 'explica'), ('Le dedicaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Ramon', 'Se escribieron', 'HUMBOLDT, 1939:', 'UN BAILE'), ('Se escribieron', 'Que hizo', 'CARTAS, ANILLOS', 'Y UN NO'), ('Que hizo', 'Le dedicaste', 'NACIÓ', 'MERCEDITAS')],
    preg=('Le dedicaste', '¿Le dedicaste', 'una a alguien?'),
    lado='der', transicion='barrido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'anillos', 'h': 'Este chamam'})
