"""633 La guitarra que apareció en YouTube."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=633, nombre='La guitarra que apareció en YouTube', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 74),
           texto='¡Le robaron la guitarra, y apareció cuarenta y cinco años después en YouTube! Randy Bachman la perdió en un hotel de Toronto, en mil novecientos setenta y seis. Un fan la buscó por internet, comparando las vetas de la madera, hasta que la vio en un video: ¡la tocaba un músico en Tokio! ¿Cómo la recuperó? Le dio a cambio otra igualita. ¿Cuál es tu guitarra más querida?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("f", "c"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("¡NO ESTÁ!", "¿VES LAS VETAS?", "¡TRATO HECHO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(246, 214, 170))
        tp.rect(28, 326, 452, 360, fill=(176, 96, 70))
        tp.rect(56, 104, 172, 328, fill=(150, 90, 56), outline=B, w=6)
        tp.rect(76, 122, 152, 200, outline=(110, 62, 40), w=5)
        tp.rect(76, 216, 152, 312, outline=(110, 62, 40), w=5)
        tp.circle(156, 220, 8, fill=(255, 214, 110), outline=B, w=3)
        tp.text(114, 160, "214", "arialblack", 26, (255, 226, 170))
        tp.line([(246, 332), (274, 196), (302, 332)], 8, B)
        tp.line([(256, 286), (292, 286)], 8, B)
        tp.line([(254, 208), (274, 196), (294, 208)], 8, B)
        tp.text(274, 142 + 5 * s, "¿?", "arialblack", 58, (214, 60, 40))
        P.figura(tp, 384, 350, 1.06, (90, 120, 90), pelo=(120, 78, 44), barba=(120, 78, 44), brazos=(156, 156), codos=(40, 40), boca=-0.8, falda=None, largo=False, pant=(70, 80, 120), borde=B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(120, 190, 200))
        for i, (x, tx) in enumerate(((140, "1976"), (340, "TOKIO"))):
            tp.rect(x - 84, 100, x + 84, 292, fill=WHITE, outline=B, w=5, r=6)
            tp.rect(x - 72, 112, x + 72, 256, fill=(226, 130, 50), outline=B, w=3)
            for j in range(9):
                p_ = [(x - 70 + q * 14, 120 + j * 16 + 7 * math.sin(q * 0.7 + j * 0.9) + (6 if 4 < q < 8 else 0) * (1 if j < 5 else -1)) for q in range(11)]
                tp.line([a for a in p_ if a[1] < 252], 3, (176, 84, 30))
            tp.ellipse(x + 6, 172, x + 34, 192, fill=(150, 66, 26))
            tp.text(x, 276, tx, "arialblack", 23, B)
        r_ = P.tramo(t, TT, "f", 2.2, 2.6)
        x = 104 + 216 * P.smooth(min(1, r_ * 1.4)) if hasattr(P, "smooth") else 104 + 216 * min(1, r_ * 1.4)
        tp.line([(x + 34, 226), (x + 66, 262)], 16, B)
        tp.circle(x + 6, 194, 42, outline=B, w=12)
        tp.circle(x + 6, 194, 42, outline=(255, 214, 90), w=6)
        tp.text(240, 328, "¡ES ELLA!" if r_ > 0.7 else "COMPARANDO…", "arialblack", 32, (200, 50, 40) if r_ > 0.7 else B)
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 184))
        tp.circle(240, 170, 74, fill=(226, 60, 60))
        P.figura(tp, 92, 352, 1.02, (90, 120, 90), pelo=(120, 78, 44), barba=(120, 78, 44), brazos=(20, 66), codos=(20, 20), boca=0.8, falda=None, largo=False, pant=(70, 80, 120), borde=B)
        P.figura(tp, 388, 352, 1.02, (40, 40, 50), pelo=(24, 20, 26), brazos=(66, 20), codos=(20, 20), boca=0.8, falda=None, largo=False, pant=(50, 60, 90), borde=B)
        o = 5 * s
        guitar(tp, 196, 270 + o, 0.44, -14, "acustica")
        guitar(tp, 284, 270 - o, 0.44, 14, "acustica")
        tp.arc(240, 118, 40, 200, 340, 7, B)
        for d in (-1, 1):
            x, y = 240 + d * 38, 106
            tp.poly([(x - 12, y - 6), (x + 12, y - 6), (x + d * 3, y + 12)], fill=B)


SPEC = P.spec(
    633, "naranja", "rock", ['SE LA ROBARON', 'Y APARECIÓ', 'EN YOUTUBE'], 'Randy', 'en YouTube', '¿¡EN SERIO!?',
    fondos=[(None, 99), ('la tocaba', 119), ('Le dio', 88)],
    poses=[(None, 'señala'), ('en YouTube', 'susto'), ('Randy', 'explica'), ('Un fan', 'explica'), ('Tokio', 'susto'), ('Le dio', 'festeja'), ('Cual es', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Randy', 'Un fan', 'TORONTO, 1976:', '¡SE LA ROBARON!'), ('Un fan', 'Como la', 'UN FAN COMPARÓ', 'LAS VETAS'), ('Como la', 'Cual es', 'LA CAMBIÓ POR', 'OTRA IGUALITA')],
    preg=('Cual es', '¿Cuál es tu', 'más querida?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'f': 'Un fan', 'c': 'Cómo la'})
