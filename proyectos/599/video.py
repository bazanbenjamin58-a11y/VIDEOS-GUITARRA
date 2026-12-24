"""599 Lo recuerdan por cantar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=599, nombre='Lo recuerdan por cantar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='¡David venció a un gigante, y la Biblia lo despide por otra cosa! Fue pastor, soldado y rey. Pero en sus últimas palabras lo presentan así: el ungido de Dios, el dulce cantor de Israel. No dice el que volteó a Goliat, ni el gran conquistador. ¡Dice el que canta! Segunda de Samuel, veintitrés uno. ¿Y vos por qué querés que te recuerden?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "n"), 2.3)
    B = (26, 34, 60)
    P.tit(tp, w, ("¿GUERRERO? ¿REY?", "«EL DULCE CANTOR»", "SU MEJOR TÍTULO")[k], AC, m=44)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(250, 220, 170))
        tp.poly([(28, 300), (160, 260), (300, 290), (452, 256), (452, 360), (28, 360)], fill=(206, 170, 110), outline=B, w=4)
        P.monigote(tp, 96, 346, 0.92, (190, 120, 70), pelo=(150, 80, 40), brazos=(20, 130 + 14 * s), boca=0.4, borde=B)
        a = t * 9
        hx, hy = 138, 236
        tp.line([(hx, hy), (hx + 34 * math.cos(a), hy + 18 * math.sin(a))], 4, B)
        tp.circle(hx + 34 * math.cos(a), hy + 18 * math.sin(a), 7, fill=(150, 156, 170), outline=B, w=2.6)
        P.figura(tp, 330, 352, 1.24, (120, 126, 146), pelo=(60, 40, 36), brazos=(40, 128 + 5 * s), codos=(20, 6), boca=-0.9, falda="corta", largo=False, pant=(150, 110, 80), barba=(60, 40, 36), faja=(190, 140, 70), borde=B)
        tp.poly([(296, 112), (298, 92), (330, 82), (362, 92), (364, 112)], fill=(214, 160, 80), outline=B, w=4)
        tp.line([(416, 350), (402, 96)], 11, B)
        tp.line([(416, 350), (402, 96)], 5, (170, 110, 60))
    else:
        tp.rect(28, 82, 452, 360, fill=(70, 80, 150) if k == 1 else (90, 60, 110))
        for i in range(14):
            tp.circle(40 + (i * 91) % 400, 92 + (i * 43) % 110, 2.4, fill=(255, 240, 200))
        P.rayos(tp, 170, 210, 98, 116, 18, (120, 130, 200) if k == 1 else (150, 110, 160), t, 9)
        tp.rect(28, 330, 452, 360, fill=(150, 110, 80), outline=B, w=4)
        P.figura(tp, 170, 350, 1.12, (150, 50, 80), pelo=(226, 224, 220), brazos=(30, 56), codos=(80, 60), boca=0.7, falda="larga", largo=False, faja=(255, 214, 90), barba=(226, 224, 220), corona=(255, 214, 90), borde=B)
        P.lira(tp, 214, 262, 0.66, (224, 160, 80), B, ang=10 + 2 * s, t=t)
        if k == 1:
            P.notas(tp, t, 280, 430, 128, 320, 6, (255, 226, 130), 1.0)
        else:
            for i, (tx, ok) in enumerate((("MATAGIGANTES", 0), ("GRAN REY", 0), ("EL QUE CANTA", 1))):
                y = 136 + i * 66
                tp.rect(286, y - 24, 446, y + 24, fill=(255, 236, 150) if ok else (226, 226, 236), outline=B, w=4, r=8)
                tp.text(366, y, tx, "arialblack", 16.5, B if ok else (120, 120, 140))
                if not ok:
                    tp.line([(296, y), (436, y)], 5, (210, 50, 60))


SPEC = P.spec(
    599, "azul", "vals", ['VENCIÓ A UN', 'GIGANTE, PERO LO', 'RECUERDAN POR…'], 'pastor', 'gigante', '¡GOLIAT!',
    fondos=[(None, 94), ('ungido', 164), ('que canta', 159)],
    poses=[(None, 'señala'), ('gigante', 'susto'), ('pastor', 'explica'), ('ungido', 'explica'), ('que canta', 'festeja'), ('Y vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('pastor', 'ungido', 'PASTOR, SOLDADO', 'Y REY'), ('ungido', 'No dice', '«EL DULCE CANTOR', 'DE ISRAEL»'), ('No dice', 'Y vos', '2 SAMUEL 23:1:', 'EL QUE CANTA')],
    preg=('Y vos', '¿Por qué querés', 'que te recuerden?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'dulce cantor', 'n': 'no dice'})
