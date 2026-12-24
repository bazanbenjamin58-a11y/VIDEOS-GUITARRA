"""576 Blackbird salió de un tema de Bach."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=576, nombre='Blackbird salió de un tema de Bach', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 60),
           texto='¡Blackbird salió de una pieza de Bach que a los Beatles no les salía! De chicos, Paul McCartney y George Harrison querían lucirse con una bourrée, y siempre se trababan. Años después, Paul tomó esa idea de tocar el bajo y la melodía juntos, y nació Blackbird. La escribió pensando en la lucha por los derechos civiles. ¿Vos la intentaste?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "l"), 2.3)
    P.tit(tp, w, ("¡PIFIADA!", "DOS COSAS A LA VEZ", "TOMÁ TUS ALAS")[k], AC, m=38)
    if k == 0:
        s = math.sin(t * 5)
        for x, ro, pe, d in ((116, (190, 110, 90), (90, 60, 44), 0), (302, (110, 150, 190), (60, 44, 38), 1.4)):
            P.figura(tp, x, 356, 0.98, ro, pelo=pe, brazos=(0, 0), boca=-0.8, falda=None, largo=False, pant=(80, 86, 100), guita="criolla" if d else "acustica", gira=2 * math.sin(t * 3 + d), borde=(20, 32, 30))
        for i in range(6):
            u = (t * 0.7 + i / 6) % 1
            x, y = 210 + 26 * math.sin(i * 2.1), 200 - 74 * u
            if i % 2:
                tp.line([(x - 9, y - 9), (x + 9, y + 9)], 5, (255, 130, 110))
                tp.line([(x - 9, y + 9), (x + 9, y - 9)], 5, (255, 130, 110))
            else:
                P.nota(tp, x, y + 10, 0.8, TIZA)
        tp.rect(162, 268, 256, 352, fill=(244, 238, 220), outline=(20, 32, 30), w=4)
        tp.text(209, 284, "BACH", "arialblack", 17, (60, 50, 44))
        for i in range(4):
            tp.line([(172, 300 + i * 13), (246, 300 + i * 13)], 2.5, (150, 140, 124))
    elif k == 1:
        x0, x1 = 44, 436
        for i in range(6):
            g = 2 + i * 0.9
            on = i in (1, 4)
            am = 6 * math.exp(-3.2 * ((t * 2.2) % 1)) if on else 0
            pts = [(x0 + (x1 - x0) * q / 40, 130 + i * 26 + am * math.sin(math.pi * q / 40) * math.sin(t * 70)) for q in range(41)]
            tp.line(pts, g + (2 if on else 0), (AC if i == 1 else (140, 220, 255)) if on else (120, 140, 134))
        for f_ in range(6):
            tp.line([(76 + f_ * 72, 124), (76 + f_ * 72, 266)], 4, (150, 170, 160))
        c = int(t * 2.2) % 4
        for col, y, xs in (((140, 220, 255), 234, (112, 184, 256, 328)), (AC, 156, (112, 184, 256, 328))):
            x = xs[c]
            tp.circle(x, y, 15, fill=col, outline=(20, 32, 30), w=4)
        tp.line([(112 + 72 * c, 170), (112 + 72 * c, 219)], 3, TIZA)
        tp.text(130, 298, "MELODÍA", "arialblack", 22, AC)
        tp.text(130, 332, "BAJO", "arialblack", 22, (140, 220, 255))
        P.notas(tp, t, 230, 420, 292, 350, 4, TIZA, 0.9)
    else:
        for i in range(9):
            a = math.pi + math.pi * i / 8
            r = 66 + 8 * math.sin(t * 3 + i)
            tp.line([(240 + 70 * math.cos(a), 330 + 70 * math.sin(a)), (240 + (76 + r) * math.cos(a), 330 + (76 + r) * math.sin(a))], 6, (255, 206, 110))
        tp.arc(240, 330, 58, 180, 360, 9, (255, 206, 110))
        tp.line([(40, 334), (440, 334)], 5, TIZA)
        al = math.sin(t * 6)
        x, y = 240 + 14 * math.sin(t * 1.2), 196 + 8 * math.sin(t * 2)
        for d in (-1, 1):
            tp.poly(P.suave([(x + d * 12, y - 10), (x + d * 54, y - 44 - 30 * al), (x + d * 128, y - 34 - 52 * al), (x + d * 104, y - 6 - 34 * al), (x + d * 88, y + 6 - 24 * al), (x + d * 62, y + 12 - 12 * al), (x + d * 14, y + 20)]), fill=(24, 28, 34), outline=TIZA, w=4)
        tp.poly(P.suave([(x - 17, y - 14), (x, y - 34), (x + 17, y - 14), (x + 15, y + 22), (x + 22, y + 56), (x, y + 48), (x - 22, y + 56), (x - 15, y + 22)]), fill=(24, 28, 34), outline=TIZA, w=4)
        tp.circle(x, y - 32, 16, fill=(24, 28, 34), outline=TIZA, w=4)
        tp.poly([(x - 5, y - 30), (x + 5, y - 30), (x, y - 16)], fill=(255, 190, 70), outline=(20, 32, 30), w=2)
        for d in (-1, 1):
            tp.circle(x + d * 6, y - 36, 2.8, fill=WHITE)
        P.notas(tp, t, 60, 130, 260, 320, 2, TIZA, 0.9)
        P.notas(tp, t + 1, 350, 420, 260, 320, 2, TIZA, 0.9)


SPEC = P.spec(
    576, "pizarra", "folk", ['BLACKBIRD ES', 'UN TEMA DE BACH', 'QUE NO LES SALÍA'], 'De chicos', 'Bach', '¿¡DE BACH!?',
    fondos=[(None, 99), ('Anos', 101), ('lucha', 119)],
    poses=[(None, 'señala'), ('Bach', 'susto'), ('De chicos', 'explica'), ('bajo', 'explica'), ('nacio', 'festeja'), ('intentaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('De chicos', 'Anos', 'PAUL Y GEORGE:', '«¡OTRA VEZ!»'), ('Anos', 'La escribio', 'BAJO Y MELODÍA', 'A LA VEZ'), ('La escribio', 'Vos la', 'POR LOS DERECHOS', 'CIVILES')],
    preg=('Vos la', '¿Vos la', 'intentaste?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Anos', 'l': 'La escribio'})
