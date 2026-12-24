"""605 No ayudes a los trompetazos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=605, nombre='No ayudes a los trompetazos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 70),
           texto='¡Jesús dijo que no hay que ayudar a los trompetazos! Está en Mateo seis: cuando des limosna, no hagas tocar trompeta delante de vos, como los hipócritas, que quieren que los aplaudan. ¿Tocaban una de verdad? No quedó registro: para muchos estudiosos es una exageración, y se entiende perfecto. ¿Conocés a alguien así?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "x"), 2.6)
    B = (58, 32, 20)
    P.tit(tp, w, ("¡TATATÁÁÁ!", "¿APLAUSOS?", "ASÍ, CALLADITO")[k], AC, m=50)
    s = math.sin(t * 3)
    tp.rect(28, 82, 452, 360, fill=(250, 214, 150) if k < 2 else (180, 214, 220))
    for i in range(4):
        tp.rect(34 + i * 106, 118 + 16 * (i % 2), 128 + i * 106, 326, fill=((236, 196, 140), (222, 178, 124))[i % 2] if k < 2 else ((160, 194, 200), (146, 182, 190))[i % 2], outline=B, w=3)
        tp.rect(64 + i * 106, 150 + 16 * (i % 2), 92 + i * 106, 186 + 16 * (i % 2), fill=(150, 110, 80) if k < 2 else (110, 140, 150), outline=B, w=3, r=12)
    tp.rect(28, 322, 452, 360, fill=(214, 170, 110) if k < 2 else (150, 170, 170), outline=B, w=4)
    P.monigote(tp, 408, 352, 0.82, (150, 130, 110), pelo=(110, 96, 90), brazos=(66, 20), boca=0.5 if k == 2 else 0.0, borde=B)
    if k < 2:
        P.figura(tp, 256, 352, 1.08, (130, 60, 130), pelo=(60, 40, 34), brazos=(120 if k else 40, 78), codos=(20, 14), boca=0.8, falda="larga", largo=False, faja=(255, 214, 90), barba=(60, 40, 34), panio=(240, 230, 214), borde=B)
        tp.circle(352, 246 + 3 * s, 10, fill=(255, 214, 80), outline=B, w=3)
        P.figura(tp, 96, 352, 0.96, (70, 120, 170), pelo=(60, 40, 34), brazos=(-145, 176), codos=(0, 0), falda="larga", largo=False, faja=(230, 200, 120), borde=B)
        P.trompeta(tp, 96 + 38, 352 - 154 * 0.96 - 50, 0.54, (255, 206, 70), B, ang=-52)
        if k == 0:
            for i in range(3):
                tp.arc(176, 98 + 34, 20 + 14 * i + 4 * s, 290, 350, 6, (210, 60, 50))
        else:
            for i, (x, y) in enumerate(((330, 112), (402, 140), (356, 176))):
                tp.text(x, y, "¡CLAP!", "arialblack", 17 + 6 * abs(math.sin(t * 6 + i)), (210, 60, 50))
    else:
        P.figura(tp, 286, 352, 1.0, (90, 140, 110), pelo=(60, 40, 34), brazos=(20, 74), codos=(14, 10), boca=0.5, falda="larga", largo=False, faja=(230, 200, 120), barba=(60, 40, 34), borde=B)
        tp.circle(368, 262, 10, fill=(255, 214, 80), outline=B, w=3)
        P.trompeta(tp, 126, 316, 0.7, (255, 206, 70), B, ang=-6)
        q = 1 + 0.04 * s
        tp.circle(130, 306, 62 * q, outline=B, w=19)
        tp.line([(130 - 42 * q, 306 - 42 * q), (130 + 42 * q, 306 + 42 * q)], 17, B)
        tp.circle(130, 306, 62 * q, outline=(230, 50, 50), w=11)
        tp.line([(130 - 43 * q, 306 - 43 * q), (130 + 43 * q, 306 + 43 * q)], 10, (230, 50, 50))


SPEC = P.spec(
    605, "naranja", "folk", ['AYUDAR, SÍ.', '¡A LOS', 'TROMPETAZOS, NO!'], 'Mateo', 'trompetazos', '¡TATATÁÁÁ!',
    fondos=[(None, 164), ('de verdad', 107), ('se entiende', 98)],
    poses=[(None, 'señala'), ('trompetazos', 'susto'), ('Mateo', 'explica'), ('aplaudan', 'explica'), ('se entiende', 'festeja'), ('Conoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Mateo', 'aplaudan', 'MATEO 6:2:', 'SIN TROMPETA'), ('aplaudan', 'No quedo', 'LO HACÍAN POR', 'EL APLAUSO'), ('No quedo', 'Conoces', '¿EN SERIO O', 'EXAGERACIÓN?')],
    preg=('Conoces', '¿Conocés a', 'alguien así?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'aplaudan', 'x': 'exageracion'})
