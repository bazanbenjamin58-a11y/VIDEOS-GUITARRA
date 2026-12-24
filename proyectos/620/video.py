"""620 La música que se hizo con tijera."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=620, nombre='La música que se hizo con tijera', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 74),
           texto='¡Esta música futurista se hizo con una tijera! Es la de Doctor Who, de mil novecientos sesenta y tres, y todavía no se vendían sintetizadores. Delia Derbyshire grabó una sola cuerda pulsada y unos zumbidos eléctricos, y armó la melodía pegando pedacitos de cinta, nota por nota. El compositor la escuchó y preguntó: ¿esto lo escribí yo? ¿Vos la reconocés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "c"), 2.3)
    P.tit(tp, w, ("1963, EL FUTURO", "NOTA POR NOTA", "¿LO ESCRIBÍ YO?")[k], AC, m=46)
    s = math.sin(t * 2.4)
    B = (24, 14, 44)

    def carrete(x, y, r, g):
        tp.circle(x, y, r, fill=(200, 206, 224), outline=B, w=4)
        for j in range(3):
            q = g + j * 2.094
            tp.circle(x + r * 0.55 * math.cos(q), y + r * 0.55 * math.sin(q), r * 0.24, fill=(60, 44, 90))
        tp.circle(x, y, r * 0.16, fill=B)
    if k == 0:
        cx, cy = 240, 222
        for i in range(26):
            u = ((i * 0.618 + t * 0.35) % 1) ** 1.6
            a = i * 2.399 + t * 0.8 + u * 2.4
            r = 16 + 190 * u
            x, y = cx + r * math.cos(a), cy + r * math.sin(a) * 0.72
            if 36 < x < 444 and 84 < y < 360:
                tp.circle(x, y, 1.5 + 6 * u, fill=((190, 120, 255), (110, 200, 255), (255, 170, 230))[i % 3])
        e = 0.86 + 0.08 * s
        z = P.giro(cx, cy, e, 9 * math.sin(t * 1.6))
        tp.poly([z(-40, -78), z(40, -78), z(40, 82), z(-40, 82)], fill=(40, 90, 200), outline=WHITE, w=5)
        tp.poly([z(-46, -90), z(46, -90), z(46, -72), z(-46, -72)], fill=(30, 70, 170), outline=WHITE, w=4)
        tp.poly([z(-9, -106), z(9, -106), z(9, -90), z(-9, -90)], fill=(255, 240, 150), outline=WHITE, w=3)
        for d in (-1, 1):
            for j in range(3):
                x0, y0 = d * 19 - 14, -62 + j * 46
                tp.poly([z(x0, y0), z(x0 + 28, y0), z(x0 + 28, y0 + 36), z(x0, y0 + 36)], fill=(255, 246, 190) if j == 0 else (30, 72, 176), outline=WHITE, w=3)
        P.notas(tp, t, 60, 130, 130, 330, 3, AC, 0.9)
        P.notas(tp, t + 1, 350, 420, 130, 330, 3, AC, 0.9)
    elif k == 1:
        carrete(96, 146, 48, t * 3)
        carrete(384, 146, 48, t * 3)
        y = 250
        tp.line([(96, 194), (70, y)], 5, (176, 120, 80))
        tp.line([(384, 194), (410, y)], 5, (176, 120, 80))
        n = 7
        lle = P.tramo(t, TT, "d", 4.5, 4.0) * n
        for i in range(n):
            x = 62 + i * 51
            ok = lle > i
            dy = 0 if ok else 34 + 6 * math.sin(t * 3 + i)
            an = 0 if ok else 14 * math.sin(i * 2 + t)
            z = P.giro(x + 24, y + dy, 1, an)
            tp.poly([z(-23, -15), z(23, -15), z(23, 15), z(-23, 15)], fill=(206, 146, 96), outline=B, w=3)
            tp.text(x + 24, y + dy, ("♪", "♫")[i % 2], "arialblack", 22, B)
            if ok and i:
                tp.poly([(x - 5, y - 18), (x + 7, y - 18), (x + 5, y + 18), (x - 7, y + 18)], fill=(250, 246, 220), outline=B, w=2)
        a = 12 + 12 * math.sin(t * 9)
        X, Y = 240, 170
        for d in (-1, 1):
            q = math.radians(90 + d * a)
            tp.line([(X, Y), (X + 52 * math.cos(q), Y + 52 * math.sin(q))], 11, (220, 226, 240))
            tp.line([(X, Y), (X - 26 * math.cos(q), Y - 26 * math.sin(q))], 8, (240, 90, 130))
            tp.circle(X - 40 * math.cos(q), Y - 40 * math.sin(q), 15, outline=(240, 90, 130), w=7)
        tp.circle(X, Y, 5, fill=B)
        tp.text(240, 342, "CORTÁ, PEGÁ, REPETÍ", "arialblack", 20, WHITE)
    else:
        P.figura(tp, 136, 350, 0.96, (90, 170, 150), pelo=(170, 96, 50), brazos=(24, 60 + 5 * s), codos=(20, 60), boca=0.4, borde=B, falda="corta")
        P.figura(tp, 346, 350, 0.96, (150, 140, 190), pelo=(110, 76, 60), brazos=(100, 100), codos=(60, 60), boca=0.8, borde=B, falda=None, largo=False, pant=(100, 96, 150))
        tp.ellipse(236, 86, 444, 142, fill=WHITE, outline=AC, w=4) if False else None
        tp.text(346, 116, "¿¿YO??", "arialblack", 32, (255, 214, 90))
        tp.rect(44, 88, 226, 136, fill=WHITE, outline=AC, w=5, r=12)
        tp.poly([(122, 133), (134, 147), (148, 133)], fill=WHITE)
        tp.text(135, 112, "CASI TODO, SÍ", "arialblack", 18, B)
        carrete(240, 300, 32, t * 3)


SPEC = P.spec(
    620, "violeta", "lofi", ['MÚSICA HECHA', 'CON TIJERA', 'Y CINTA'], 'Doctor Who', 'tijera', '¡CHAC, CHAC!',
    fondos=[(None, 87), ('Delia', 111), ('El compositor', 78)],
    poses=[(None, 'señala'), ('tijera', 'susto'), ('Doctor Who', 'explica'), ('Delia', 'explica'), ('nota por nota', 'festeja'), ('Vos la', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Doctor Who', 'Delia', 'DOCTOR WHO:', 'SIN SINTETIZADORES'), ('Delia', 'El compositor', 'DELIA DERBYSHIRE:', 'CORTAR Y PEGAR'), ('El compositor', 'Vos la', '¿ESTO LO', 'ESCRIBÍ YO?')],
    preg=('Vos la', '¿Vos la', 'reconocés?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'Delia', 'c': 'El compositor'})
