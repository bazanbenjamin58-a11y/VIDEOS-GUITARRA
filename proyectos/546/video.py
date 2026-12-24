"""546 El rey que tuvo sus propios cantantes."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=546, nombre='El rey que tuvo sus propios cantantes', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 70),
           texto='¡El rey más rico de la Biblia tuvo cantantes propios, y no le alcanzó! En Eclesiastés cuenta que juntó plata, oro, cantores, cantoras y todos los placeres. ¿Y cómo se sintió? Dijo que todo era como correr detrás del viento. ¡Ni la mejor música llena sola un vacío! ¿Vos para qué tocás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B, oro = (30, 20, 14), (250, 200, 80)
    P.tit(tp, w, "CORRER TRAS EL VIENTO" if k else "LO TENÍA TODO", AC, m=44)
    if not k:
        tp.rect(34, 82, 446, 356, fill=(112, 44, 60))
        for i in range(9):
            tp.line([(56 + i * 46, 82), (56 + i * 46, 318)], 3, (130, 56, 72))
        tp.rect(34, 318, 446, 356, fill=(168, 104, 60))
        for x in (52, 428):
            tp.rect(x - 14, 96, x + 14, 318, fill=(236, 206, 150), outline=B, w=4)
            tp.rect(x - 20, 86, x + 20, 100, fill=oro, outline=B, w=4)
            tp.rect(x - 20, 312, x + 20, 324, fill=oro, outline=B, w=4)
        # trono
        tp.rect(100, 128, 190, 330, fill=(196, 142, 50), outline=B, w=5, r=12)
        tp.rect(112, 142, 178, 300, fill=(150, 40, 60), r=8)
        for x in (100, 190):
            tp.circle(x, 128, 11, fill=oro, outline=B, w=4)
        s = math.sin(t * 5)
        P.figura(tp, 145, 346, 0.98, (90, 60, 150), pelo=(50, 34, 28), piel=(222, 170, 130), brazos=(34, 34), codos=(-70, -70), falda="larga", largo=False, faja=oro, corona=oro, barba=(60, 40, 32), borde=B)
        for i, (x, ro) in enumerate(((240, (70, 140, 150)), (302, (214, 96, 76)), (364, (96, 150, 90)))):
            q = 1 if not TT or t < TT["h"] else P.paso(t, TT, "c", dur=0.3) if i < 2 else P.paso(t, TT, "d", dur=0.3)
            if q > 0.05:
                P.figura(tp, x + 60 * (1 - q), 350, 0.74, ro, pelo=((60, 40, 30), (90, 54, 34), (34, 26, 26))[i], piel=((222, 170, 130), (236, 190, 150), (190, 134, 98))[i], brazos=(26 + 9 * s, 26 - 9 * s), codos=(66, 66), falda="larga", largo=i != 0, faja=(246, 220, 150), boca=0.4 + 0.6 * abs(math.sin(t * 5 + i)), borde=B)
        P.notas(tp, t, 226, 400, 190, 100, 4, oro, 0.75)
        # monedas
        g = 1 if not TT or t < TT["h"] else P.paso(t, TT, "p", dur=0.8)
        for f_ in range(5):
            for i in range(6 - f_):
                if f_ / 5 < g:
                    tp.ellipse(182 + i * 15 + f_ * 7, 340 - f_ * 9, 200 + i * 15 + f_ * 7, 352 - f_ * 9, fill=oro if (i + f_) % 3 else (226, 230, 240), outline=(140, 90, 20), w=2)
    else:
        tp.rect(34, 82, 446, 356, fill=(255, 190, 130))
        tp.circle(380, 146, 34, fill=(255, 236, 180))
        tp.poly([(34, 300)] + [(34 + i * 10.3, 276 - 22 * math.sin(i * 0.16 + 0.6)) for i in range(41)] + [(446, 300)], fill=(228, 150, 92))
        tp.poly([(34, 356)] + [(34 + i * 10.3, 312 + 9 * math.sin(i * 0.2 + 2)) for i in range(41)] + [(446, 356)], fill=(204, 124, 72))
        for i in range(5):
            u = (t * 0.55 + i * 0.2) % 1
            x0, y0 = 150 + 190 * u, 130 + i * 36
            p_ = [(x0 + a * 1.7, y0 + 9 * math.sin(a * 0.11 + i)) for a in range(0, 50, 4)]
            cx, cy = p_[-1]
            p_ += [(cx + 15 * math.sin(q) * (1 - q / 9), cy - 15 + 15 * math.cos(q) * (1 - q / 9)) for q in [j * 0.5 for j in range(1, 11)]]
            tp.line([(min(440, a), b) for a, b in p_], 6, WHITE)
        for i in range(6):
            u = (t * 0.7 + i / 6) % 1
            x, y = 130 + 300 * u, 120 + (i * 53) % 170 + 14 * math.sin(u * 9)
            f = P.giro(x, y, 1, t * 200 + i * 60)
            tp.poly(P.suave([f(-9, 0), f(0, -5), f(9, 0), f(0, 5)]), fill=(120, 150, 70))
        s = math.sin(t * 11)
        x, y = 128 + 14 * math.sin(t * 1.3), 344 - 7 * abs(s)
        P.figura(tp, x, y, 0.96, (90, 60, 150), pelo=(50, 34, 28), piel=(222, 170, 130), brazos=(-62, 82 + 8 * s), codos=(0, 8), falda="larga", largo=False, faja=oro, barba=(60, 40, 32), borde=B, paso_=12 * s, gira=1, boca=0.6)
        f = P.giro(x - 4 - 8 * abs(s), y - 216 - 9 * abs(s), 0.82, -14 + 8 * s)
        tp.poly([f(-29, 14), f(-32, -20), f(-16, -4), f(0, -25), f(16, -4), f(32, -20), f(29, 14)], fill=oro, outline=B, w=4)


SPEC = P.spec(
    546, "oro", "vals", ['TUVO CANTANTES', 'PROPIOS Y NO', 'LE ALCANZÓ'], 'Eclesiastes', 'alcanzo', '¡NI ASÍ!',
    fondos=[(None, 153), ('sintio', 94), ('mejor musica', 159)],
    poses=[(None, 'señala'), ('alcanzo', 'susto'), ('Eclesiastes', 'explica'), ('sintio', 'explica'), ('mejor musica', 'festeja'), ('para que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eclesiastes', 'sintio', 'PLATA, ORO Y', 'CANTANTES PROPIOS'), ('sintio', 'mejor musica', 'COMO CORRER DETRÁS', 'DEL VIENTO'), ('mejor musica', 'para que', 'ECLESIASTÉS', '2:8-11')],
    preg=('para que', '¿Vos para', 'qué tocás?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'sintio', 'h': 'Eclesiastes', 'p': 'plata', 'c': 'cantores', 'd': 'cantoras'})
