"""690 El chelo frente al Muro de Berlín."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=690, nombre='El chelo frente al Muro de Berlín', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 80),
           texto='¡Cayó el Muro de Berlín, y él fue con su chelo a tocarle! Noviembre de mil novecientos ochenta y nueve. Mstislav Rostropóvich, que había perdido la nacionalidad soviética, voló desde París, consiguió una silla prestada y se puso a tocar Bach frente al muro. Primero, para festejar. Y después, por todos los que murieron tratando de cruzarlo. ¿Qué tocarías vos ahí?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("s", "p"), 2.3)
    B = (20, 40, 56)
    P.tit(tp, w, ("¡ME VOY A BERLÍN!", "¿ME PRESTA UNA?", "PARA TODOS")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def chelo(z, e, c=(200, 104, 50)):
        tp.line([z(0, 92), z(0, 122)], 5 * e, (150, 156, 170))
        tp.poly([z(-6, -60), z(6, -60), z(5, -150), z(-5, -150)], fill=(60, 36, 30), outline=B, w=4 * e)
        tp.circle(*z(0, -158), 9 * e, fill=(120, 66, 40), outline=B, w=4 * e)
        for d in (-1, 1):
            tp.line([z(0, -140), z(d * 15, -144)], 5 * e, B)
        tp.poly(P.suave([z(0, 92), z(38, 82), z(50, 48), z(34, 18), z(24, 4), z(34, -18), z(28, -52), z(0, -62), z(-28, -52), z(-34, -18), z(-24, 4), z(-34, 18), z(-50, 48), z(-38, 82)]), fill=c, outline=B, w=5 * e)
        for d in (-1, 1):
            tp.line([z(d * 17, -4), z(d * 14, 12), z(d * 20, 28)], 3.4 * e, B)
        tp.line([z(-11, 26), z(11, 26)], 6 * e, (246, 226, 190))
        for i in range(4):
            tp.line([z(-6 + i * 4, 62), z(-3 + i * 2, -150)], 1.6 * e, (250, 244, 230))

    def muro(x0, x1, y0, y1):
        tp.rect(x0, y0, x1, y1, fill=(180, 186, 196), outline=B, w=5)
        tp.rect(x0 - 4 if x0 > 40 else x0, y0 - 16, x1, y0 + 4, fill=(206, 210, 218), outline=B, w=5, r=8)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(120, 190, 230))
        for x, y, r in ((90, 150, 22), (118, 142, 28), (150, 152, 22), (346, 300, 24), (378, 290, 30), (412, 302, 24)):
            tp.circle(x + 6 * s, y, r, fill=WHITE)
        y = 224 + 6 * math.sin(t * 2)
        z = P.giro(236, y, 1, -8)
        tp.poly([z(-150, -2), z(-186, -62), z(-154, -62), z(-112, -10)], fill=(230, 80, 80), outline=B, w=5)
        tp.poly(P.suave([z(-170, 0), z(-120, -30), z(90, -36), z(150, -20), z(176, 6), z(140, 28), z(-110, 26)]), fill=(240, 244, 250), outline=B, w=6)
        tp.poly([z(-20, 14), z(44, 14), z(-26, 84), z(-60, 84)], fill=(230, 80, 80), outline=B, w=5)
        for i in range(5):
            q = z(-70 + i * 40, -10)
            tp.circle(q[0], q[1], 13, fill=(90, 130, 170), outline=B, w=4)
        q = z(90, -10)
        tp.circle(q[0], q[1], 9, fill=(244, 206, 170))
        q = z(50, -10)
        tp.poly([(q[0] - 3, q[1] + 11), (q[0] + 3, q[1] + 11), (q[0] + 2, q[1] - 8), (q[0] - 2, q[1] - 8)], fill=(200, 104, 50))
        tp.text(330, 126, "PARÍS → BERLÍN", "arialblack", 19, B)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(170, 190, 214))
        muro(34, 446, 150, 336)
        for i in range(5):
            tp.line([(34 + (i + 1) * 70, 168), (34 + (i + 1) * 70, 334)], 4, (140, 146, 160))
        tp.rect(34, 332, 446, 360, fill=(130, 134, 146))
        tp.text(266, 196, "¡LIBRES!", "arialblack", 22, (210, 50, 80))
        P.figura(tp, 150, 356, 0.96, (70, 80, 110), pelo=(196, 192, 188), brazos=(24, 74), codos=(30, 24), boca=0.7, falda=None, largo=False, pant=(50, 56, 80), lentes=True, borde=B)
        P.figura(tp, 380, 356, 0.96, (90, 130, 100), pelo=(90, 60, 40), brazos=(74, 24), codos=(24, 30), boca=0.7, falda=None, largo=False, pant=(60, 80, 70), sombrero=(70, 110, 84), borde=B)
        x, y = 266, 296 + 4 * s
        tp.poly([(x - 30, y), (x + 30, y), (x + 36, y + 13), (x - 36, y + 13)], fill=(214, 150, 80), outline=B, w=5)
        for d in (-1, 1):
            tp.line([(x + d * 28, y + 12), (x + d * 32, y + 50)], 8, B)
            tp.line([(x + d * 28, y), (x + d * 28, y - 62)], 8, B)
        tp.rect(x - 32, y - 66, x + 32, y - 42, fill=(214, 150, 80), outline=B, w=5)
        P.nota(tp, 262, 134 + 4 * s, 0.7, (20, 90, 130))
    else:
        tp.rect(34, 82, 446, 360, fill=(60, 80, 130))
        muro(34, 446, 170, 336)
        for i in range(5):
            tp.line([(34 + (i + 1) * 70, 188), (34 + (i + 1) * 70, 334)], 4, (140, 146, 160))
        tp.poly([(296, 154), (330, 176), (318, 214), (344, 250), (326, 336), (446, 336), (446, 154)], fill=(255, 214, 130), outline=B, w=5)
        tp.rect(34, 332, 446, 360, fill=(100, 104, 126))
        P.monigote(tp, 366, 350, 0.62, (220, 80, 90), (90, 60, 40), (244, 206, 170), brazos=(150, 150), boca=1, borde=B, pant=(60, 60, 90))
        P.monigote(tp, 412, 350, 0.62, (80, 160, 120), (60, 40, 30), (244, 206, 170), brazos=(150, 150), boca=1, borde=B, pant=(60, 60, 90))
        P.figura(tp, 176, 350, 0.98, (50, 60, 90), pelo=(196, 192, 188), brazos=(-30, -30), codos=(-30, -30), boca=0.1, falda=None, largo=False, pant=(40, 48, 74), lentes=True, borde=B)
        tp.poly([(136, 292), (216, 292), (222, 318), (222, 350), (206, 350), (204, 322), (148, 322), (146, 350), (130, 350), (130, 318)], fill=(40, 48, 74), outline=B, w=5)
        chelo(P.giro(192, 270, 0.72, 8), 0.72)
        for p_ in (((150, 218), (118, 250), (146 + 14 * math.sin(t * 3), 290)), ((204, 214), (246, 226), (208, 192))):
            tp.line(list(p_), 25, B)
            tp.line(list(p_), 16, (70, 82, 116))
            tp.circle(*p_[-1], 10, fill=(244, 206, 170), outline=B, w=4)
        q = 14 * math.sin(t * 3)
        tp.line([(140 + q, 290), (268 + q, 272)], 5, (250, 240, 214))
        for i in range(5):
            x = 58 + i * 11
            tp.rect(x - 3, 336, x + 3, 350, fill=WHITE)
            tp.circle(x, 331 + 1.5 * math.sin(t * 9 + i), 4, fill=(255, 200, 80))
        P.notas(tp, t, 60, 280, 122, 160, 5, (255, 220, 140), 0.7)


SPEC = P.spec(
    690, "cian", "vals", ['CAYÓ EL MURO', 'Y FUE CON', 'SU CHELO'], 'Noviembre', 'su chelo', '¿¡SU CHELO!?',
    fondos=[(None, 89), ('consiguio', 147), ('Primero', 99)],
    poses=[(None, 'señala'), ('su chelo', 'susto'), ('Noviembre', 'explica'), ('que habia', 'explica'), ('consiguio', 'explica'), ('Primero', 'festeja'), ('Y despues', 'explica'), ('Que tocarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Noviembre', 'consiguio', 'ROSTROPÓVICH,', 'BERLÍN, 1989'), ('consiguio', 'Primero', 'UNA SILLA PRESTADA', 'Y LISTO'), ('Primero', 'Que tocarias', 'BACH, FRENTE', 'AL MURO')],
    preg=('Que tocarias', '¿Qué tocarías', 'vos ahí?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'consiguió', 'p': 'Primero'})
