"""673 El kazoo no se sopla."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=673, nombre='El kazoo no se sopla', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 80),
           texto='¡El kazoo no se sopla: se canta! Si soplás, no suena nada. Hay que tararear, y una membranita hace vibrar tu voz como la de un pato. ¿Quién lo inventó? Durante años se contó que fue Alabama Vest, con un relojero alemán, en mil ochocientos cincuenta y dos. ¡Pero nadie encontró pruebas! La primera patente es de mil ochocientos ochenta y tres. ¿Tuviste uno?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("i", "d"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("¡DU DU DUUU!", "ESO CUENTAN…", "¡SIN PRUEBAS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def kazoo(x, y, e, a, c=(230, 70, 60)):
        z = P.giro(x, y, e, a)
        tp.poly([z(-88, -13), z(-60, -20), z(40, -20), z(88, -9), z(88, 9), z(40, 20), z(-60, 20), z(-88, 13)], fill=c, outline=B, w=6 * e)
        tp.poly([z(-14, -20), z(-10, -40), z(30, -40), z(34, -20)], fill=(255, 206, 70), outline=B, w=5 * e)
        q = 2.4 * math.sin(t * 40)
        tp.line([z(-6, -31 + q), z(26, -31 - q)], 4 * e, WHITE)
        return z
    if k == 0:
        for i, (y0, c) in enumerate(((82, (216, 222, 230)), (221, (255, 230, 160)))):
            tp.rect(44, y0, 446, y0 + 139, fill=c)
            x, y = 118, y0 + 74
            tp.circle(x, y, 44, fill=((244, 206, 170), (190, 134, 96))[i], outline=B, w=5)
            tp.poly([(x - 44, y - 4), (x - 38, y - 38), (x, y - 56), (x + 38, y - 38), (x + 44, y - 4), (x + 26, y - 26), (x - 26, y - 26)], fill=((110, 70, 44), (40, 28, 30))[i], outline=B, w=4)
            for d in (-1, 1):
                tp.circle(x + d * 14, y - 6, 4.6, fill=B)
            if i == 0:
                for d in (-1, 1):
                    tp.circle(x + d * 26, y + 14, 11, fill=(250, 170, 150))
            else:
                for d in (-1, 1):
                    tp.arc(x + d * 14, y - 6, 7, 180, 360, 4, B)
            tp.circle(x + 6, y + 20, 7, fill=(150, 40, 50), outline=B, w=3)
            kazoo(222, y + 18, 0.92, 0)
            if i == 0:
                for j in range(3):
                    tp.line([(314, y + 6 + j * 12), (314 + 26 + 8 * math.sin(t * 6 + j), y + 6 + j * 12)], 4, (150, 160, 180))
                tp.text(398, y + 18, "NADA", "arialblack", 23, (110, 120, 140))
            else:
                for j in range(3):
                    P.nota(tp, 326 + j * 42, y + 24 - 20 * abs(math.sin(t * 4 + j)), 0.9, (220, 60, 50))
        tp.line([(44, 221), (446, 221)], 5, WHITE)
        tp.text(330, 108, "SOPLAR", "arialblack", 22, B)
        tp.text(330, 246, "TARAREAR", "arialblack", 22, B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(240, 214, 170))
        tp.rect(44, 328, 446, 360, fill=(190, 140, 90))
        for i in range(6):
            tp.poly([(62 + i * 61, 150), (123 + i * 61, 150), (106 + i * 46 + 30, 92), (106 + i * 46 - 16, 92)], fill=((220, 70, 60), WHITE)[i % 2], outline=B, w=3)
        P.figura(tp, 142, 354, 0.86, (90, 130, 190), pelo=(40, 28, 30), piel=(120, 78, 56), brazos=(26, 70), codos=(24, 30), boca=0.7, falda=None, largo=False, pant=(110, 80, 60), borde=B)
        P.figura(tp, 350, 354, 0.86, (110, 90, 70), pelo=(214, 210, 204), barba=(214, 210, 204), brazos=(70, 26), codos=(30, 24), boca=0.4, falda=None, largo=False, pant=(70, 60, 60), lentes=True, borde=B)
        kazoo(246, 250, 0.6, -8 + 4 * s)
        x, y = 246, 312
        for i in range(8):
            a = t * 0.8 + i * math.pi / 4
            tp.line([(x, y), (x + 27 * math.cos(a), y + 27 * math.sin(a))], 9, B)
        tp.circle(x, y, 20, fill=(214, 180, 90), outline=B, w=5)
        tp.circle(x, y, 7, fill=B)
        z = P.giro(246, 188, 1, -9)
        tp.text(246, 190 + 3 * s, "¿?", "arialblack", 40, (200, 50, 40))
    else:
        tp.rect(44, 82, 446, 360, fill=(120, 150, 160))
        z = P.giro(142, 222, 1, -5)
        tp.poly([z(-74, -112), z(74, -112), z(74, 112), z(-74, 112)], fill=(250, 244, 226), outline=B, w=5)
        tp.text(*z(0, -88), "LEYENDA", "arialblack", 21, B)
        for i in range(6):
            tp.line([z(-54, -56 + i * 24), z(54 - (i * 37) % 50, -56 + i * 24)], 5, (190, 180, 160))
        q = (142 + 26 * math.sin(t * 1.4), 222 + 34 * math.cos(t * 1.1))
        tp.line([(q[0] + 24, q[1] + 24), (q[0] + 60, q[1] + 60)], 17, B)
        tp.line([(q[0] + 24, q[1] + 24), (q[0] + 60, q[1] + 60)], 9, (170, 100, 60))
        tp.circle(q[0], q[1], 35, fill=(206, 232, 246), outline=B, w=7)
        tp.text(q[0], q[1], "¿?", "arialblack", 28, (200, 50, 40))
        z = P.giro(340, 222, 1, 4)
        tp.poly([z(-80, -112), z(80, -112), z(80, 112), z(-80, 112)], fill=(255, 252, 240), outline=B, w=5)
        tp.text(*z(0, -88), "PATENTE", "arialblack", 22, B)
        kazoo(*z(0, -34), 0.68, 4)
        for i in range(2):
            tp.line([z(-58, 12 + i * 17), z(58 - i * 30, 12 + i * 17)], 5, (190, 180, 160))
        tp.circle(*z(0, 74), 31, fill=(200, 50, 40), outline=B, w=4)
        tp.text(*z(0, 74), "1883", "arialblack", 21, WHITE)


SPEC = P.spec(
    673, "turquesa", "reggae", ['EL KAZOO', 'NO SE SOPLA:', 'SE CANTA'], 'Si soplas', 'no se sopla', '¿¡NO SE SOPLA!?',
    fondos=[(None, 128), ('Quien lo', 130), ('Pero nadie', 107)],
    poses=[(None, 'señala'), ('no se sopla', 'susto'), ('Si soplas', 'explica'), ('un pato', 'festeja'), ('Quien lo', 'explica'), ('Pero nadie', 'susto'), ('La primera', 'explica'), ('Tuviste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Si soplas', 'Quien lo', 'NO SOPLES:', '¡TARAREÁ!'), ('Quien lo', 'Pero nadie', '¿ALABAMA VEST,', 'AÑO 1852?'), ('Pero nadie', 'Tuviste', 'PRIMERA PATENTE:', 'AÑO 1883')],
    preg=('Tuviste', '¿Tuviste', 'uno?'),
    lado='izq', transicion='persiana', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'i': 'Quién lo inv', 'd': 'Pero nadie'})
