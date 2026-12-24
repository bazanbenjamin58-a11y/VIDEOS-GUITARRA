"""590 El canon olvidado más famoso."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=590, nombre='El canon olvidado más famoso', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 62),
           texto='¡Lo escuchaste en mil casamientos, y estuvo olvidado más de dos siglos! El canon de Pachelbel es del siglo diecisiete, y casi nadie lo conocía. Hasta que en mil novecientos sesenta y ocho una orquesta francesa lo grabó bien lento… ¡y explotó! En guitarra es: Re, La, Si menor, Fa sostenido menor, Sol, Re, Sol, La. ¿Lo sacás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("o", "g"), 2.3)
    B = (24, 50, 56)
    P.tit(tp, w, ("OLVIDADÍSIMO", "1968: ¡BIEN LENTO!", "8 ACORDES EN VUELTA")[k], AC, m=44)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(120, 92, 84))
        for i in range(5):
            tp.line([(44, 110 + i * 50), (446, 110 + i * 50)], 4, (106, 80, 74))
        tp.poly([(120, 214), (360, 214), (380, 168), (340, 140), (140, 140), (100, 168)], fill=(150, 90, 54), outline=B, w=5)
        for x in (160, 320):
            tp.line([(x, 142), (x, 212)], 9, (214, 160, 80))
        z = P.giro(238, 204, 1, -7 + 2 * math.sin(t * 1.6))
        tp.poly([z(-70, -34), z(70, -34), z(70, 60), z(-70, 60)], fill=(252, 240, 206), outline=B, w=4)
        tp.text(*z(0, -16), "CANON EN RE", "arialblack", 17, (150, 60, 50))
        for i in range(3):
            tp.line([z(-58, 4 + i * 9), z(58, 4 + i * 9)], 2, (170, 140, 100))
        for i in range(5):
            tp.circle(*z(-44 + i * 22, 4 + (i * 9) % 20), 5, fill=B)
        tp.rect(112, 230, 368, 338, fill=(170, 104, 62), outline=B, w=5, r=5)
        for x in (160, 320):
            tp.rect(x - 9, 230, x + 9, 338, fill=(214, 160, 80), outline=B, w=3)
        tp.rect(222, 238, 258, 272, fill=(230, 190, 90), outline=B, w=4, r=5)
        for i in range(5):
            tp.line([(446, 82), (446 - 86 * math.cos(i * 0.39), 82 + 86 * math.sin(i * 0.39))], 2.4, (220, 214, 206))
        for r in (30, 54, 78):
            tp.arc(446, 82, r, 90, 180, 2.4, (220, 214, 206))
        ay = 190 + 16 * math.sin(t * 1.3)
        tp.line([(400, 118), (400, ay)], 2, (230, 226, 216))
        for d in (-1, 1):
            for j in range(3):
                tp.line([(400, ay), (400 + d * 17, ay - 9 + j * 9)], 3, B)
        tp.circle(400, ay, 9, fill=(70, 60, 80), outline=B, w=2.4)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(250, 214, 150))
        P.disco(tp, 200, 224, 106, (40, 40, 56), t, vueltas=0.16)
        tp.line([(392, 110), (372, 214), (300, 262)], 15, B)
        tp.line([(392, 110), (372, 214), (300, 262)], 8, (210, 216, 226))
        tp.circle(392, 112, 18, fill=(180, 186, 200), outline=B, w=4)
        tp.poly([(306, 250), (288, 262), (298, 280), (316, 266)], fill=(220, 80, 70), outline=B, w=4)
        P.notas(tp, t * 0.45, 330, 430, 250, 346, 3, (190, 70, 80), 1.0)
    else:
        ac = ("RE", "LA", "SI m", "FA# m", "SOL", "RE", "SOL", "LA")
        a = int((t - (TT["g"] + 0.8 if TT else 0)) * 1.7) % 8
        for i, c_ in enumerate(ac):
            x, y = 96 + 98 * (i % 4), 150 + 122 * (i // 4)
            es = i == a
            e = 5 if es else 0
            tp.rect(x - 44 - e, y - 46 - e, x + 44 + e, y + 46 + e, fill=(255, 214, 90) if es else (224, 244, 242), outline=B, w=5 if es else 4, r=12)
            tp.text(x, y - 8, c_, "arialblack", 29 if len(c_) < 4 else 23 if len(c_) == 4 else 21, B)
            tp.text(x, y + 26, str(i + 1), "arialblack", 15, (90, 130, 134))
        tp.text(243, 342, "…Y VUELTA A EMPEZAR", "arialblack", 18, (30, 110, 116))


SPEC = P.spec(
    590, "turquesa", "vals", ['OLVIDADO MÁS', 'DE DOS SIGLOS', '¡Y MIRÁ HOY!'], 'Pachelbel', 'siglos', '¡¿DOS SIGLOS?!',
    fondos=[(None, 81), ('orquesta', 87), ('guitarra', 90)],
    poses=[(None, 'señala'), ('siglos', 'susto'), ('Pachelbel', 'explica'), ('orquesta', 'explica'), ('exploto', 'festeja'), ('Lo sacas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Pachelbel', 'orquesta', 'CANON DE', 'PACHELBEL'), ('orquesta', 'guitarra', 'GRABADO EN 1968,', 'BIEN LENTO'), ('guitarra', 'Lo sacas', 'RE LA SIm FA#m', 'SOL RE SOL LA')],
    preg=('Lo sacas', '¿Lo sacás', 'en guitarra?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'o': 'sesenta y ocho', 'g': 'guitarra'})
