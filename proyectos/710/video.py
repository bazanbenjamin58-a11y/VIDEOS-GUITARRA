"""710 El piano que traía bombo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=710, nombre='El piano que traía bombo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 80),
           texto='¡Hubo pianos que venían con el bombo incluido! Hace más de doscientos años, a los vieneses los volvían locos las bandas de los jenízaros, los soldados turcos: bombo, platillos y triángulo. Mozart las imitó en su Marcha turca. Y los fabricantes fueron más lejos: pusieron un pedal que golpeaba la madera, ¡pum!, y tocaba campanitas. ¿Lo pisarías todo el tiempo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("m", "p"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡LLEGA LA BANDA!", "MARCHA TURCA", "¡PUM! ¡TILÍN!")[k], AC, m=42)
    s = math.sin(t * 2.4)
    oro = (250, 200, 80)
    SK = (238, 194, 158)

    def gorro(x, y, e):
        h = y - 200 * e
        tp.poly([(x - 27 * e, h + 16 * e), (x - 30 * e, h - 14 * e), (x - 25 * e, h - 44 * e), (x + 25 * e, h - 44 * e), (x + 30 * e, h - 14 * e), (x + 27 * e, h + 16 * e), (x, h + 6 * e)], fill=(250, 246, 236), outline=B, w=4 * e)
        tp.line([(x - 26 * e, h + 9 * e), (x, h + 1 * e), (x + 26 * e, h + 9 * e)], 8 * e, oro)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 222, 160))
        tp.rect(44, 334, 446, 360, fill=(216, 160, 100))
        for i in range(9):
            x = 52 + i * 44
            tp.poly([(x, 86), (x + 30, 86), (x + 15, 112 + 3 * math.sin(t * 5 + i))], fill=((210, 60, 60), (250, 246, 236), (60, 150, 130))[i % 3], outline=B, w=2)
        a = abs(math.sin(t * 5))
        q = dict(pelo=(40, 30, 28), falda="larga", largo=False, barba=(40, 30, 28), faja=oro, borde=B, boca=0.7)
        P.figura(tp, 118, 352 - 4 * a, 0.92, (200, 50, 60), brazos=(34, 34), codos=(-74, -74), **q)
        gorro(118, 352 - 4 * a, 0.92)
        tp.circle(118, 278 - 4 * a, 45, fill=(200, 50, 60), outline=B, w=5)
        tp.circle(118, 278 - 4 * a, 35, fill=(250, 244, 230), outline=B, w=3)
        for d in (-1, 1):
            m = (118 + d * (54 + 16 * a), 276 - 4 * a)
            tp.line([m, (118 + d * (30 + 14 * a), 262)], 6, B)
            tp.circle(118 + d * (28 + 14 * a), 262, 9, fill=(240, 230, 210), outline=B, w=3)
            tp.circle(m[0], m[1], 9, fill=SK, outline=B, w=3)
        man = P.figura(tp, 246, 352 - 4 * a, 0.92, (60, 110, 190), brazos=(36 + 22 * a, 36 + 22 * a), codos=(-84 + 30 * a, -84 + 30 * a), **q)
        gorro(246, 352 - 4 * a, 0.92)
        for d, m_ in zip((-1, 1), sorted(man)):
            z = P.giro(m_[0], m_[1], 1, 90 + d * 5)
            for r1, r2, c in ((44, 13, oro), (13, 6, (255, 228, 140))):
                tp.poly([z(r1 * math.cos(i * math.pi / 14), r2 * math.sin(i * math.pi / 14)) for i in range(28)], fill=c, outline=B, w=4)
            tp.circle(m_[0] + d * 14, m_[1], 10, fill=SK, outline=B, w=4)
        man = P.figura(tp, 360, 352 - 4 * a, 0.92, (60, 150, 120), brazos=(40, 104), codos=(-90, 60), **q)
        gorro(360, 352 - 4 * a, 0.92)
        x, y = man[1][0] + 2, man[1][1] + 34
        tri = [(x, y - 26), (x + 22, y + 12), (x - 22, y + 12), (x - 3, y - 22)]
        tp.line(tri, 11, B)
        tp.line(tri, 5, (230, 236, 246))
        tp.circle(man[1][0], man[1][1], 9, fill=SK, outline=B, w=3)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(110, 160, 160))
        for x in (96, 394):
            tp.rect(x - 32, 104, x + 32, 214, fill=(84, 130, 134), outline=(230, 200, 130), w=5, r=20)
        man = P.figura(tp, 245, 356, 1.12, (210, 60, 60), pelo=(246, 244, 238), brazos=(24 + 5 * s, 24 - 5 * s), codos=(30, 30), boca=0.4, falda=None, largo=False, borde=B)
        for d in (-1, 1):
            for j in range(2):
                tp.circle(245 + d * 34, 158 + j * 17, 10, fill=(246, 244, 238), outline=B, w=3)
        tp.poly([(233, 206), (257, 206), (252, 234), (245, 240), (238, 234)], fill=WHITE, outline=B, w=3)
        tp.rect(104, 286, 386, 340, fill=(150, 84, 50), outline=B, w=6)
        for x in (120, 370):
            tp.rect(x - 8, 340, x + 8, 360, fill=(110, 60, 40), outline=B, w=3)
        P.teclado(tp, 112, 252, 378, 288, 14, (int(t * 6) % 6, 8 + int(t * 6 + 2) % 6), (255, 210, 90), B)
        for d, m_ in zip((-1, 1), sorted(man)):
            tp.circle(m_[0], 262 + 4 * d * s, 11, fill=SK, outline=B, w=4)
        tp.text(245, 314, "MOZART", "arialblack", 26, oro)
        P.notas(tp, t, 70, 150, 240, 130, 2, oro, 0.9)
        P.notas(tp, t + 1.2, 340, 420, 240, 130, 2, oro, 0.9)
    else:
        tp.rect(44, 82, 446, 360, fill=(246, 232, 208))
        tp.rect(44, 344, 446, 360, fill=(190, 130, 90))
        a = max(0, math.sin(t * 4.2)) ** 0.6
        for x in (112, 412):
            tp.poly([(x - 11, 206), (x + 11, 206), (x + 6, 348), (x - 6, 348)], fill=(110, 60, 40), outline=B, w=4)
        tp.rect(70, 136, 436, 210, fill=(160, 90, 54), outline=B, w=6, r=6)
        tp.rect(70, 160, 128, 176, fill=WHITE, outline=B, w=4)
        tp.rect(74, 152, 124, 162, fill=(40, 30, 34))
        tp.text(270, 173, "PIANO", "arialblack", 34, oro)
        y = 246 - 20 * a
        tp.line([(214, 336 + 6 * a), (262, 336 - 8 * a), (262, y)], 8, B)
        tp.circle(262, y, 18, fill=(250, 246, 236), outline=B, w=5)
        tp.poly([(176, 330 + 8 * a), (226, 334 + 6 * a), (226, 344 + 6 * a), (176, 340 + 8 * a)], fill=oro, outline=B, w=4)
        tp.line([(92, 268 + 5 * a), (150, 300 + 8 * a)], 32, B)
        tp.line([(92, 268 + 5 * a), (150, 300 + 8 * a)], 23, WHITE)
        tp.poly(P.suave([(136, 296 + 8 * a), (160, 290 + 8 * a), (176, 306 + 8 * a), (204, 316 + 8 * a), (204, 328 + 8 * a), (150, 326 + 8 * a)]), fill=(40, 30, 34), outline=B, w=4)
        tp.rect(156, 292 + 8 * a, 170, 304 + 8 * a, fill=oro, outline=B, w=3)
        for i in range(3):
            x = 320 + i * 32
            z = P.giro(x, 212, 1, 16 * a * math.sin(t * 22 + i))
            tp.line([z(0, 0), z(0, 14)], 4, B)
            tp.poly([z(-6, 12), z(6, 12), z(13, 36), z(-13, 36)], fill=oro, outline=B, w=4)
            tp.circle(*z(0, 40), 5, fill=B)
        if a > 0.6:
            tp.text(216, 268, "¡PUM!", "arialblack", 32 * a, (210, 50, 50))
            tp.text(350, 282, "¡TILÍN!", "arialblack", 25 * a, (210, 50, 50))


SPEC = P.spec(
    710, "rojo", "epica", ['HUBO PIANOS', 'CON EL BOMBO', 'INCLUIDO'], 'Hace mas', 'bombo incluido', '¿¡CON BOMBO!?',
    fondos=[(None, 91), ('Hace mas', 112), ('pusieron', 90)],
    poses=[(None, 'señala'), ('bombo incluido', 'susto'), ('Hace mas', 'explica'), ('bombo, platillos', 'festeja'), ('Mozart', 'explica'), ('pusieron', 'explica'), ('pum', 'susto'), ('Lo pisarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Hace mas', 'Mozart', 'JENÍZAROS: BOMBO,', 'PLATILLO Y TRIÁNGULO'), ('Mozart', 'pusieron', 'MOZART LOS IMITÓ:', 'LA MARCHA TURCA'), ('pusieron', 'Lo pisarias', 'UN PEDAL QUE', 'HACÍA ¡PUM!')],
    preg=('Lo pisarias', '¿Lo pisarías', 'todo el tiempo?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'Mozart', 'p': 'pusieron'})
