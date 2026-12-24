"""609 El príncipe disfrazado de abejorro."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=609, nombre='El príncipe disfrazado de abejorro', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 72),
           texto='¡Este tema suena a insecto porque es un príncipe disfrazado! El vuelo del moscardón sale de una ópera rusa de mil novecientos. Un cisne mágico convierte al príncipe en abejorro, para que cruce el mar escondido en un barco y vea a su padre. Hoy los guitarristas lo usan para ver quién toca más rápido. ¿Te animás a tocarlo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "h"), 2.3)
    B = (170, 240, 90)
    P.tit(tp, w, ("EL PRÍNCIPE GVIDÓN", "¡ABRACADABRA!", "¿A CUÁNTO LO TOCÁS?")[k], AC, m=46)
    s = math.sin(t * 2)

    def abejorro(x, y, e, corona=True):
        for d in (-1, 1):
            a = 14 * math.sin(t * 40 + d)
            tp.ellipse(x - 4 * e + d * 8 * e - 15 * e, y - 44 * e + a * 0.3 * e, x - 4 * e + d * 8 * e + 15 * e, y - 8 * e, fill=(214, 236, 255), outline=(20, 24, 40), w=3)
        tp.ellipse(x - 34 * e, y - 20 * e, x + 28 * e, y + 22 * e, fill=(255, 206, 60), outline=(20, 24, 40), w=4)
        for dx in (-18, -2, 14):
            h = 19 - abs(dx + 3) * 0.32
            tp.line([(x + dx * e, y + 1 * e - h * e), (x + dx * e, y + 1 * e + h * e)], 8 * e, (30, 30, 44))
        tp.circle(x + 34 * e, y - 2 * e, 17 * e, fill=(255, 226, 150), outline=(20, 24, 40), w=4)
        for d in (-1, 1):
            tp.circle(x + 36 * e + d * 6 * e, y - 4 * e, 2.8 * e, fill=(20, 24, 40))
        tp.arc(x + 36 * e, y + 1 * e, 6 * e, 20, 160, 3, (20, 24, 40))
        tp.poly([(x - 34 * e, y - 5 * e), (x - 48 * e, y + 1 * e), (x - 34 * e, y + 7 * e)], fill=(230, 230, 240), outline=(20, 24, 40), w=3)
        if corona:
            tp.poly([(x + 20 * e, y - 15 * e), (x + 17 * e, y - 36 * e), (x + 27 * e, y - 26 * e), (x + 34 * e, y - 40 * e), (x + 41 * e, y - 26 * e), (x + 51 * e, y - 36 * e), (x + 48 * e, y - 15 * e)], fill=(255, 224, 90), outline=(20, 24, 40), w=3)
    if k < 2:
        tp.rect(34, 82, 446, 360, fill=(40, 70, 130))
        for i in range(12):
            tp.circle(48 + (i * 83) % 388, 94 + (i * 41) % 90, 2.4, fill=(255, 246, 200))
        tp.circle(392, 122, 24, fill=(255, 244, 200))
        for f_ in range(3):
            pts = [(34, 360)] + [(34 + 412 * i / 24, 268 + f_ * 28 + 6 * math.sin(i * 0.9 + t * (2 + f_) + f_ * 2)) for i in range(25)] + [(446, 360)]
            tp.poly(pts, fill=((60, 120, 190), (46, 100, 170), (34, 80, 150))[f_])
        x, y = 118, 262 + 4 * s
        tp.poly(P.suave([(x - 62, y), (x - 80, y - 34), (x - 40, y - 26), (x + 16, y - 28), (x + 42, y - 6), (x + 22, y + 26), (x - 34, y + 26)]), fill=WHITE, outline=(20, 24, 40), w=5)
        tp.line(P.suave([(x + 26, y - 6), (x + 46, y - 34), (x + 28, y - 66), (x + 42, y - 94)])[:-6], 21, (20, 24, 40))
        tp.line(P.suave([(x + 26, y - 6), (x + 46, y - 34), (x + 28, y - 66), (x + 42, y - 94)])[:-6], 13, WHITE)
        tp.poly([(x + 58, y - 100), (x + 84, y - 90), (x + 58, y - 84)], fill=(255, 150, 60), outline=(20, 24, 40), w=3)
        tp.circle(x + 46, y - 94, 15, fill=WHITE, outline=(20, 24, 40), w=4)
        tp.circle(x + 51, y - 97, 3, fill=(20, 24, 40))
        if k == 0:
            tp.ellipse(236, 318, 424, 362, fill=(120, 170, 90), outline=(20, 24, 40), w=4)
            P.figura(tp, 330, 344, 0.94, (210, 60, 80), pelo=(170, 110, 50), brazos=(24, 62 + 10 * s), codos=(30, 30), boca=0.4, falda=None, largo=False, pant=(70, 80, 150), faja=(255, 214, 90), corona=(255, 214, 90), borde=(20, 24, 40))
        else:
            for i in range(9):
                u = (t * 0.7 + i / 9) % 1
                a = i * 2.4 + t * 2
                tp.text(204 + 118 * u, 176 + 26 * u + 30 * math.sin(a) * (1 - u), "*", "arialblack", 26 + 12 * math.sin(a), (255, 240, 130))
            abejorro(332 + 8 * math.sin(t * 3), 196 + 14 * math.sin(t * 4.3), 1.35)
            for i in range(3):
                tp.text(258 - 20 * i, 262 + 12 * i, "Z", "arialblack", 30 - 6 * i, (190, 240, 120))
    else:
        for i in range(13):
            a = math.radians(200 + i * 11.7)
            c = (90, 220, 120) if i < 6 else (255, 206, 70) if i < 10 else (255, 90, 90)
            tp.line([(240 + 146 * math.cos(a), 262 + 146 * math.sin(a)), (240 + 172 * math.cos(a), 262 + 172 * math.sin(a))], 9, c)
        u = min(1.0, P.tramo(t, TT, "h", 2.2, 3.0))
        a = math.radians(200 + 138 * u + 3 * math.sin(t * 24))
        guitar(tp, 236, 300, 0.42, 78, "electrica")
        tp.line([(240, 262), (240 + 138 * math.cos(a), 262 + 138 * math.sin(a))], 7, (255, 90, 90))
        tp.circle(240, 262, 14, fill=(255, 90, 90), outline=(20, 24, 40), w=4)
        q = t * 2.4
        abejorro(240 + 128 * math.cos(q), 190 + 46 * math.sin(q * 2), 0.8, False)


SPEC = P.spec(
    609, "lima", "epica", ['ESTE TEMA', 'ES UN PRÍNCIPE', 'DISFRAZADO'], 'El vuelo', 'disfrazado', '¡BZZZZ!',
    fondos=[(None, 91), ('Un cisne', 131), ('Hoy los', 88)],
    poses=[(None, 'señala'), ('disfrazado', 'susto'), ('El vuelo', 'explica'), ('convierte', 'explica'), ('Hoy los', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El vuelo', 'Un cisne', 'EL MOSCARDÓN:', 'ÓPERA DE 1900'), ('Un cisne', 'Hoy los', 'PRÍNCIPE, ABEJORRO', 'Y POLIZÓN'), ('Hoy los', 'Te animas', 'EN GUITARRA:', 'PURA VELOCIDAD')],
    preg=('Te animas', '¿Te animás', 'a tocarlo?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'convierte', 'h': 'Hoy los'})
