"""588 La sinfonía del martillo gigante."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=588, nombre='La sinfonía del martillo gigante', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 74),
           texto='¡En esta sinfonía hay que pegar con un martillo gigante! Es la Sexta de Mahler. Pidió un golpe seco, como un hachazo, y no había instrumento para eso. Por eso muchas orquestas construyen el suyo: un martillo enorme de madera, y una caja para reventarla. En el borrador había cinco golpes; al final dejó dos. ¿Te animás a pegarle?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "b"), 2.3)
    B = (52, 24, 30)
    P.tit(tp, w, ("¿YA? ¿YA?", "¡PUM!", "¿CUÁNTOS GOLPES?")[k], AC, m=44)
    if k == 2:
        for f_, (nom, n) in enumerate((("BORRADOR", 5), ("ESTRENO", 3), ("AL FINAL", 2))):
            y = 122 + f_ * 88
            tp.rect(46, y - 38, 442, y + 38, fill=((255, 236, 216), (255, 222, 196), (255, 206, 176))[f_], outline=B, w=4, r=10)
            tp.text(62, y, nom, "arialblack", 21, B, anchor="lm")
            for i in range(n):
                x = 250 + i * 40
                an = -24 + (16 * abs(math.sin(t * 4 + i)) if f_ == 2 else 0)
                z = P.giro(x, y + 26, 0.56, an)
                tp.line([z(0, 0), z(0, -70)], 7, B)
                tp.line([z(0, 0), z(0, -70)], 3.4, (220, 170, 110))
                tp.poly([z(-27, -92), z(27, -92), z(27, -62), z(-27, -62)], fill=(200, 60, 56) if f_ == 2 else (190, 130, 80), outline=B, w=3)
    else:
        tp.rect(44, 82, 446, 360, fill=(120, 50, 60) if k == 0 else (255, 214, 120))
        if k == 0:
            for i in range(6):
                x = 70 + i * 70
                tp.rect(x - 16, 82, x + 16, 300, fill=(136, 60, 70))
        else:
            P.rayos(tp, 300, 262, 60, 88 + 8 * abs(math.sin(t * 9)), 16, (250, 120, 70), t, 9)
        tp.rect(44, 318, 446, 360, fill=(170, 116, 76), outline=B, w=4)
        u = (t * 0.8) % 1
        g = -30 + 5 * math.sin(t * 3) if k == 0 else (-30 + 100 * min(1, (t % 1.4) / 0.2) if t % 1.4 < 1.0 else 70 - 100 * ((t % 1.4) - 1.0) / 0.4)
        tp.rect(262, 262, 422, 322, fill=(206, 150, 96), outline=B, w=5, r=4)
        for x in (300, 342, 384):
            tp.line([(x, 264), (x, 320)], 3, B)
        P.figura(tp, 178, 340, 1.0, (40, 40, 56), pelo=(120, 78, 48), brazos=(-150 if g < 0 else -64, 120 if g < 0 else 84), codos=(-20, 14), boca=0.9 if k else -0.1, falda=None, largo=False, pant=(50, 48, 66), borde=B)
        z = P.giro(230, 188 if g < 0 else 222, 1, g + (-34 if k == 0 else 14))
        tp.line([z(0, 34), z(0, -90)], 19, B)
        tp.line([z(0, 34), z(0, -90)], 11, (224, 178, 118))
        tp.poly([z(-48, -142), z(48, -142), z(48, -84), z(-48, -84)], fill=(196, 134, 80), outline=B, w=5)
        for d in (-30, 30):
            tp.line([z(d, -140), z(d, -86)], 4, (150, 96, 56))
        if k == 1 and t % 1.4 < 0.7:
            for i in range(7):
                a = -2.9 + i * 0.44
                r = 70 + 60 * (t % 1.4)
                tp.poly([(338 + r * math.cos(a), 252 + r * 0.8 * math.sin(a)), (350 + r * math.cos(a), 244 + r * 0.8 * math.sin(a)), (346 + r * math.cos(a), 258 + r * 0.8 * math.sin(a))], fill=(206, 150, 96), outline=B, w=2.4)


SPEC = P.spec(
    588, "rojo", "epica", ['LA SINFONÍA', 'DEL MARTILLO', 'GIGANTE'], 'Mahler', 'gigante', '¡¡PUM!!',
    fondos=[(None, 91), ('construyen', 80), ('borrador', 107)],
    poses=[(None, 'señala'), ('gigante', 'susto'), ('Mahler', 'explica'), ('construyen', 'explica'), ('dejo dos', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Mahler', 'construyen', 'SEXTA SINFONÍA,', 'MAHLER, 1906'), ('construyen', 'borrador', 'UN MARTILLO Y UNA', 'CAJA DE MADERA'), ('borrador', 'Te animas', 'DE 5 GOLPES', 'QUEDARON 2')],
    preg=('Te animas', '¿Te animás', 'a pegarle?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'construyen', 'b': 'borrador'})
