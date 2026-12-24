"""644 El tenor que se fue en la mitad."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=644, nombre='El tenor que se fue en la mitad', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡Lo abuchearon, y se fue en la mitad de la ópera! Milán, dos mil seis. Roberto Alagna canta Aida en La Scala, vestido de guerrero egipcio. Termina su primera aria, y desde arriba lo silban. Mira al público… ¡y se va! La orquesta sigue sola. ¿Y ahora quién canta? Empujaron al suplente, ¡que salió de camisa y jean! ¿Vos te hubieras quedado?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("s", "e"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("CELESTE AIDA", "¡BUUUUU!", "¡SALÍ VOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def escena():
        tp.rect(44, 82, 446, 360, fill=(250, 206, 130))
        for x, h in ((160, 130), (300, 170), (404, 110)):
            tp.poly([(x - h * 0.7, 312), (x, 312 - h), (x + h * 0.7, 312)] if x + h * 0.7 < 446 else [(x - h * 0.7, 312), (x, 312 - h), (446, 262), (446, 312)], fill=(230, 170, 90))
            tp.poly([(x, 312 - h), (x + min(h * 0.7, 446 - x), 312 if x + h * 0.7 < 446 else 262), (x + h * 0.16, 312)], fill=(210, 146, 74))
        tp.rect(44, 310, 446, 360, fill=(150, 90, 60))
        for d in (0, 1):
            x0, x1 = ((44, 84), (406, 446))[d]
            tp.rect(x0, 82, x1, 326, fill=(190, 40, 50), outline=B, w=4)
            for i in range(3):
                tp.line([(x0 + 8 + i * 12, 86), (x0 + 8 + i * 12, 322)], 3, (150, 26, 40))

    def egipcio(x, y, e, **q):
        P.figura(tp, x, y, e, (246, 240, 224), pelo=(40, 28, 30), falda="corta", largo=False, faja=(255, 206, 70), borde=B, **q)
        yy = y - 176 * e
        tp.poly([(x - 34 * e, yy + 30 * e), (x - 38 * e, yy - 10 * e), (x - 22 * e, yy - 34 * e), (x + 22 * e, yy - 34 * e), (x + 38 * e, yy - 10 * e), (x + 34 * e, yy + 30 * e), (x + 25 * e, yy + 26 * e), (x + 25 * e, yy - 10 * e), (x - 25 * e, yy - 10 * e), (x - 25 * e, yy + 26 * e)], fill=(60, 120, 200), outline=B, w=4)
        for i in range(3):
            tp.line([(x - (30 - i * 3) * e, yy - (18 + i * 6) * e), (x + (30 - i * 3) * e, yy - (18 + i * 6) * e)], 3, (255, 206, 70))
    if k == 0:
        escena()
        egipcio(245, 352, 1.12, brazos=(60 + 6 * s, 60 + 6 * s), codos=(20, 20), boca=0.95 if s > -0.3 else 0.5)
        P.notas(tp, t, 100, 190, 120, 190, 3, (200, 50, 60), 0.9)
        P.notas(tp, t + 1, 310, 390, 120, 190, 3, (200, 50, 60), 0.9)
    elif k == 1:
        escena()
        u = min(1, P.tramo(t, TT, "s", 2.8, 3.0) * 1.15)
        x = 230 + 150 * max(0, u - 0.35) / 0.65
        egipcio(x, 352, 1.0, brazos=(40, 40) if u < 0.35 else (30, 150), codos=(30, 30) if u < 0.35 else (10, 0), boca=-0.7, paso_=9 * math.sin(t * 8) if u >= 0.35 else 0)
        for i, (xx, yy, z) in enumerate(((128, 112, 28), (250, 102, 22), (346, 122, 26))):
            tp.text(xx, yy + 4 * math.sin(t * 5 + i), "¡BUU!", "arialblack", z, (200, 30, 50))
        for i in range(6):
            x_ = 112 + i * 52
            tp.poly([(x_ - 23, 360)] + [(x_ + 23 * math.cos(math.pi + j * math.pi / 10), 360 + 18 * math.sin(math.pi + j * math.pi / 10)) for j in range(11)], fill=(80, 34, 44))
            tp.circle(x_, 332, 12, fill=(80, 34, 44))
            tp.line([(x_ + 16, 352), (x_ + 23, 316 + 5 * math.sin(t * 6 + i))], 8, (80, 34, 44))
    else:
        escena()
        P.figura(tp, 310, 352, 1.02, (120, 200, 200), pelo=(30, 22, 26), brazos=(70, 30), codos=(20, 20), boca=0.7, falda="larga", faja=(255, 206, 70), corona=(255, 206, 70), borde=B)
        P.figura(tp, 180, 352, 1.12, (36, 36, 44), pelo=(70, 50, 40), brazos=(50 + 6 * s, 66), codos=(30, 20), boca=0.95 if s > -0.4 else 0.5, falda=None, largo=False, pant=(70, 110, 180), borde=B)
        for i in range(3):
            tp.line([(98, 190 + i * 28), (128 + 4 * s, 190 + i * 28)], 5, (200, 50, 60))
        tp.text(180, 104, "¿¡YO!?", "arialblack", 27, (200, 30, 50))


SPEC = P.spec(
    644, "rojo", "epica", ['LO ABUCHEARON', 'Y SE FUE EN PLENA', 'ÓPERA'], 'Milan', 'la mitad', '¿¡Y LA ÓPERA!?',
    fondos=[(None, 91), ('vestido', 118), ('Empujaron', 91)],
    poses=[(None, 'señala'), ('la mitad', 'susto'), ('Milan', 'explica'), ('lo silban', 'susto'), ('se va', 'susto'), ('quien canta', 'explica'), ('Empujaron', 'festeja'), ('Vos te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Milan', 'Termina', 'ALAGNA EN', 'LA SCALA, 2006'), ('Termina', 'Empujaron', 'SILBIDOS…', '¡Y SE VA!'), ('Empujaron', 'Vos te', 'EL SUPLENTE,', '¡DE JEAN!')],
    preg=('Vos te', '¿Vos te', 'hubieras quedado?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'Termina', 'e': 'Empujaron'})
