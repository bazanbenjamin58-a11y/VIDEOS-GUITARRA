"""621 La ópera que se frenó en la última nota."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=621, nombre='La ópera que se frenó en la última nota', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 74),
           texto='¡El director frenó la ópera en la mitad, y se fue! Milán, mil novecientos veintiséis: se estrena Turandot, la última ópera de Puccini. Él había muerto antes de terminarla. Al llegar al punto donde quedó, Toscanini bajó la batuta y dijo: acá termina la obra, porque acá murió el maestro. Es la de Nessun dorma. ¿La cantaste en la ducha?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "n"), 2.3)
    B = (64, 26, 24)
    P.tit(tp, w, ("SIN TERMINAR", "SILENCIO TOTAL", "¡VINCERÒ!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(230, 214, 190))
        for j in range(4):
            y = 126 + j * 59
            tp.rect(56, y - 24, 424, y + 26, fill=(255, 250, 236), outline=B, w=3, r=3)
            for i in range(5):
                tp.line([(66, y - 16 + i * 8), (414, y - 16 + i * 8)], 2, (170, 150, 140))
            for i in range(10):
                n = j * 10 + i
                if n < 24:
                    P.nota(tp, 80 + i * 35, y + 14 - 8 * ((n * 5) % 4), 0.56, B)
        x, y = 80 + 4 * 35, 126 + 2 * 59
        tp.line([(x, y - 30), (x, y + 32)], 5, (210, 50, 50))
        z = P.giro(x + 40 + 5 * s, y + 36, 1, -36)
        tp.poly([z(-34, 0), z(-20, -9), z(60, -9), z(60, 9), z(-20, 9)], fill=(60, 90, 160), outline=B, w=4)
        tp.poly([z(-34, 0), z(-20, -9), z(-20, 9)], fill=(250, 226, 180), outline=B, w=3)
        for i in range(4):
            tp.text(232 + i * 48, y + 4 + 4 * math.sin(t * 3 + i), "?", "arialblack", 38, (210, 60, 50))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(110, 40, 44))
        for i in range(11):
            tp.line([(46 + i * 39, 84), (46 + i * 39, 220)], 4, (90, 28, 34))
        tp.rect(40, 214, 440, 360, fill=(70, 34, 34))
        tp.poly([(240, 84), (120, 330), (360, 330)], fill=(170, 100, 80))
        tp.rect(186, 312, 294, 346, fill=(150, 90, 54), outline=B, w=5, r=4)
        h = P.figura(tp, 240, 318, 1.0, (30, 28, 36), pelo=(150, 146, 150), brazos=(20, 16), codos=(4, 4), boca=-0.7, falda=None, largo=False, pant=(30, 28, 36), borde=B)
        tp.poly([(226, 190), (240, 206), (254, 190), (250, 232), (230, 232)], fill=WHITE, outline=B, w=3)
        x, y = h[1]
        tp.line([(x, y), (x + 36, y + 34)], 5, WHITE)
        for i in range(9):
            x = 62 + i * 44
            if abs(x - 240) > 40:
                tp.circle(x, 342, 18, fill=((60, 40, 36), (170, 160, 156), (100, 66, 46))[i % 3], outline=B, w=3)
        for i, x in enumerate((96, 384)):
            tp.text(x, 150, "…", "arialblack", 60, (255, 224, 180))
    else:
        tp.rect(40, 82, 440, 360, fill=(46, 44, 96))
        for i in range(16):
            tp.circle(52 + (i * 89) % 376, 92 + (i * 47) % 130, 2 + abs(math.sin(t * 2 + i)), fill=(255, 246, 200))
        tp.circle(372, 134, 34, fill=(255, 240, 190))
        for i in range(3):
            yy, a_ = 210 + i * 42, 92 - i * 16
            tp.poly(P.suave([(112 - a_ * 0.72, yy + 8), (112 - 34, yy - 18), (112 + 34, yy - 18), (112 + a_ * 0.72, yy + 8)]), fill=(200, 60, 54), outline=B, w=4)
            tp.rect(112 - 36, yy + 6, 112 + 36, yy + 28, fill=(236, 190, 110), outline=B, w=3)
        tp.rect(40, 330, 440, 360, fill=(120, 60, 60))
        P.figura(tp, 262, 350, 1.12, (40, 60, 150), pelo=(40, 28, 30), brazos=(112 + 8 * s, 112 - 8 * s), codos=(24, 24), boca=1.0 if s > -0.5 else 0.5, falda=None, largo=False, pant=(236, 220, 190), faja=(255, 206, 80), barba=(40, 28, 30), borde=B)
        P.notas(tp, t, 330, 430, 190, 320, 4, (255, 224, 130), 1.0)


SPEC = P.spec(
    621, "lacre", "epica", ['FRENÓ LA', 'ÓPERA EN LA', 'ÚLTIMA NOTA'], 'Milan', 'se fue', '¿¡POR QUÉ!?',
    fondos=[(None, 91), ('Al llegar', 108), ('Es la de', 91)],
    poses=[(None, 'señala'), ('se fue', 'susto'), ('Milan', 'explica'), ('El habia', 'explica'), ('bajo la batuta', 'susto'), ('Es la de', 'festeja'), ('ducha', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Milan', 'Al llegar', 'TURANDOT:', 'PUCCINI NO LA TERMINÓ'), ('Al llegar', 'Es la de', 'ACÁ MURIÓ', 'EL MAESTRO'), ('Es la de', 'La cantaste', 'NESSUN DORMA', 'ES DE AHÍ')],
    preg=('La cantaste', '¿La cantaste', 'en la ducha?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Al llegar', 'n': 'Es la de'})
