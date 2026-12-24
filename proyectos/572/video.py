"""572 La canción que hicieron con tres voces."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=572, nombre='La canción que hicieron con tres voces', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 68),
           texto='¡El coro gigante de Bohemian Rhapsody eran tres personas! Freddie Mercury, Brian May y Roger Taylor grabaron su voz una y otra vez, unas ciento ochenta capas, durante tres semanas. La discográfica decía que era demasiado larga para la radio. Entonces, un locutor amigo la pasó catorce veces en un fin de semana. ¿Te sale el Galileo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "l"), 2.3)
    B = (54, 20, 26)
    P.tit(tp, w, ("CORO DE TRES", "¿QUIÉN LA PASA?", "¡OTRA VEZ!")[k], AC, m=44)
    if k == 0:
        tp.rect(40, 82, 446, 360, fill=(48, 36, 74))
        q = min(1, max(0, (t - TT["f"]) / max(1, TT["c"] - TT["f"]))) if TT else (t % 2.3) / 2.3
        n = 3 + int(24 * q)
        for i in range(n - 1, -1, -1):
            f_ = i // 9
            c_ = i % 9
            x = 76 + c_ * 41 + (20 if f_ % 2 else 0)
            y = 330 - f_ * 62
            if x > 424:
                continue
            m = abs(math.sin(t * 5 + i * 0.7))
            j = i % 3
            e = 1.0 - f_ * 0.08
            tp.circle(x, y, 19 * e, fill=(240, 200, 168), outline=B, w=3)
            pe = ((34, 28, 30), (96, 62, 44), (236, 200, 120))[j]
            if j == 1:
                for a in range(8):
                    an = math.pi * (0.85 + a * 0.186)
                    tp.circle(x + 19 * e * math.cos(an), y - 3 + 18 * e * math.sin(an), 8 * e, fill=pe)
            else:
                tp.arc(x, y - 2, 17 * e, 180, 360, 9 * e, pe)
                for d in (-1, 1):
                    tp.line([(x + d * 17 * e, y - 3), (x + d * 18 * e, y + 13 * e)], 7 * e, pe)
            for d in (-1, 1):
                tp.circle(x + d * 6.5 * e, y - 1, 2.2, fill=B)
            tp.ellipse(x - 6 * e, y + 9 * e - 4 * m, x + 6 * e, y + 9 * e + 4 * m + 1, fill=(120, 30, 40))
        tp.rect(150, 92, 336, 132, fill=(255, 214, 90), outline=B, w=4, r=10)
        tp.text(243, 112, "%d VOCES" % (3 + int(177 * q)), "arialblack", 24, B)
    elif k == 1:
        tp.rect(40, 82, 446, 360, fill=(236, 206, 176))
        tp.rect(40, 318, 446, 360, fill=(150, 96, 66))
        P.disco(tp, 132, 220, 74, (220, 60, 60), t)
        tp.rect(228, 118, 432, 214, fill=(40, 40, 50), outline=B, w=5, r=8)
        s_ = int(t * 3) % 2
        tp.text(330, 150, "5:55", "arialblack", 48, (255, 90, 80) if s_ else (190, 60, 56))
        tp.text(330, 194, "LO NORMAL: 3:00", "arialblack", 14, (170, 220, 180))
        P.figura(tp, 330, 354, 0.62, (70, 74, 96), pelo=(150, 150, 156), brazos=(70, 70), codos=(60, 60), boca=-0.9, falda=None, largo=False, pant=(50, 52, 70), borde=B)
        tp.text(400, 262 - 4 * abs(math.sin(t * 6)), "¡NO!", "arialblack", 27, (206, 40, 40))
        tp.text(262, 262 - 4 * abs(math.sin(t * 6 + 1)), "¡NO!", "arialblack", 27, (206, 40, 40))
    else:
        tp.rect(40, 82, 446, 360, fill=(250, 210, 130))
        tp.rect(40, 310, 446, 360, fill=(120, 72, 60), outline=B, w=4)
        s = math.sin(t * 6)
        P.figura(tp, 128, 352, 1.0, (80, 170, 170), pelo=(110, 74, 50), brazos=(130 + 10 * s, 60), codos=(10, 30), boca=0.9, barba=(110, 74, 50), falda=None, largo=False, pant=(60, 60, 80), borde=B)
        tp.arc(128, 184, 34, 190, 350, 7, (60, 60, 70))
        for d in (-1, 1):
            tp.ellipse(128 + d * 33 - 9, 176, 128 + d * 33 + 9, 206, fill=(220, 60, 60), outline=B, w=3)
        tp.line([(210, 310), (200, 230)], 7, B)
        tp.circle(198, 224, 13, fill=(60, 60, 70), outline=B, w=3)
        n = min(14, max(1, 1 + int((t - TT["l"]) / 0.17))) if TT else 1 + int(t * 6) % 14
        for i in range(14):
            x, y = 262 + (i % 5) * 41, 122 + (i // 5) * 47
            on = i < n
            tp.circle(x, y, 18, fill=(40, 34, 44) if on else (238, 192, 112), outline=B if on else (206, 160, 90), w=3)
            if on:
                tp.circle(x, y, 7, fill=(220, 60, 60))
        tp.rect(258, 262, 432, 304, fill=WHITE, outline=B, w=4, r=10)
        tp.text(345, 283, "%d VECES" % n if n > 1 else "1 VEZ", "arialblack", 25, (206, 40, 40))


SPEC = P.spec(
    572, "rojo", "rock", ['ESTE CORO', 'GIGANTE ERAN', 'TRES PERSONAS'], 'Freddie', 'tres personas', '¿¡SOLO TRES!?',
    fondos=[(None, 103), ('semanas', 87), ('locutor', 117)],
    poses=[(None, 'señala'), ('tres personas', 'susto'), ('Freddie', 'explica'), ('capas', 'explica'), ('catorce', 'festeja'), ('Te sale', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Freddie', 'discografica', 'UNAS 180 CAPAS', 'DE VOCES'), ('discografica', 'Entonces', '«ES DEMASIADO', 'LARGA»: 5:55'), ('Entonces', 'Te sale', '14 VECES EN', 'UN FIN DE SEMANA')],
    preg=('Te sale', '¿Te sale', 'el Galileo?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'f': 'grabaron', 'c': 'semanas', 'd': 'discografica', 'l': 'locutor'})
