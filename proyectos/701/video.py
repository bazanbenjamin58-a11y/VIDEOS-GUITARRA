"""701 La frase que Casablanca nunca dijo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=701, nombre='La frase que Casablanca nunca dijo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 70),
           texto='¡Una de las frases más famosas del cine nunca se dijo! En Casablanca nadie dice: tócala de nuevo, Sam. Ella dice: tócala, Sam. Y hay otra trampa: Dooley Wilson, el que hace de Sam, no sabía tocar el piano. ¡Era baterista! Cantaba él, pero movía las manos en el aire mientras un pianista tocaba fuera de cámara. ¿Vos te habías dado cuenta?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "c"), 2.3)
    B = TIZA
    N = (26, 40, 38)
    P.tit(tp, w, ("«TÓCALA, SAM»", "¡SOY BATERISTA!", "EL TRUCO")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def sam(x, y, e, **o):
        P.figura(tp, x, y, e, (150, 160, 158), pelo=(40, 36, 36), piel=(124, 84, 62), falda=None, largo=False, pant=(80, 92, 90), borde=N, **o)
        tp.poly([(x, y - 119 * e), (x - 15 * e, y - 128 * e), (x - 15 * e, y - 110 * e)], fill=(210, 80, 80), outline=N, w=3 * e)
        tp.poly([(x, y - 119 * e), (x + 15 * e, y - 128 * e), (x + 15 * e, y - 110 * e)], fill=(210, 80, 80), outline=N, w=3 * e)

    def piano(x, y):
        tp.rect(x, y - 96, x + 128, y, fill=(240, 236, 220), outline=N, w=5, r=4)
        tp.rect(x - 8, y - 104, x + 136, y - 92, fill=(210, 206, 190), outline=N, w=4)
        tp.rect(x - 16, y - 62, x + 60, y - 48, fill=WHITE, outline=N, w=4)
        for i in range(6):
            tp.rect(x - 8 + i * 12, y - 62, x - 3 + i * 12, y - 54, fill=N)
        tp.rect(x - 14, y - 48, x - 4, y, fill=(210, 206, 190), outline=N, w=3)
    if k == 0:
        for q in (0,):
            tp.rect(34, 90, 446, 350, fill=(74, 96, 92), outline=B, w=5, r=8)
        for i in range(11):
            tp.rect(44 + i * 37, 96, 62 + i * 37, 106, fill=N, r=2)
            tp.rect(44 + i * 37, 334, 62 + i * 37, 344, fill=N, r=2)
        piano(256, 326)
        sam(214, 326, 0.86, brazos=(22, 70), codos=(30, 16), boca=0)
        P.figura(tp, 92, 326, 0.86, (250, 246, 236), pelo=(230, 200, 130), brazos=(18, 36), codos=(20, 70), boca=0.7, falda="larga", borde=N)
        tp.rect(66, 114, 246, 154, fill=WHITE, outline=N, w=4, r=14)
        tp.poly([(92, 151), (104, 172), (118, 151)], fill=WHITE)
        tp.line([(92, 154), (104, 172), (118, 154)], 4, N)
        tp.text(156, 134, "TÓCALA, SAM", "arialblack", 21, N)
        tp.text(348, 134, "DE NUEVO", "arialblack", 24, (180, 200, 196))
        tp.line([(282, 142 + 2 * s), (414, 126 - 2 * s)], 7, (240, 90, 80))
    elif k == 1:
        a = abs(math.sin(t * 9))
        for i, (x, y, r, c) in enumerate(((150, 252, 34, (220, 90, 80)), (328, 252, 34, (220, 90, 80)), (240, 300, 58, (240, 200, 110)))):
            tp.circle(x, y, r, fill=c, outline=B, w=6)
            tp.circle(x, y, r - 11, fill=(240, 236, 220), outline=N, w=3)
        for d in (-1, 1):
            tp.line([(240 + d * 150, 350), (240 + d * 150, 196)], 6, B)
            q = 6 * math.sin(t * 9 + d)
            tp.line([(240 + d * 150 - 46, 196 - q * d), (240 + d * 150 + 46, 196 + q * d)], 9, (250, 210, 110))
        sam(240, 330, 0.98, brazos=(60 + 30 * a, 90 - 30 * a), codos=(70, 70), boca=1.0)
        tp.circle(240, 304, 52, fill=(240, 200, 110), outline=B, w=6)
        tp.circle(240, 304, 40, fill=(240, 236, 220), outline=N, w=3)
        tp.text(240, 304, "SAM", "arialblack", 24, N)
        for d, u in ((-1, a), (1, 1 - a)):
            tp.line([(240 + d * 58, 214 - 26 * u), (240 + d * 98, 236 - 60 * u)], 7, (250, 240, 214))
        tp.text(92, 122, "¡PUM!", "arialblack", 28, (250, 210, 110))
        tp.text(392, 122, "¡TAS!", "arialblack", 28, (250, 210, 110))
    else:
        tp.rect(34, 90, 446, 350, fill=(74, 96, 92), outline=B, w=5, r=8)
        piano(150, 338)
        a = 8 * math.sin(t * 10)
        sam(102, 338, 0.86, brazos=(20, 70 + a), codos=(30, 16 - a), boca=1.0)
        for i in range(6):
            x0 = 284 + i * 9 + 2 * math.sin(t * 1.6 + i)
            tp.rect(x0, 94, x0 + 10, 346, fill=((190, 60, 60), (150, 40, 46))[i % 2])
        tp.rect(340, 242, 444, 338, fill=(120, 80, 60), outline=N, w=5, r=4)
        tp.rect(334, 268, 392, 282, fill=WHITE, outline=N, w=4)
        P.figura(tp, 388, 344, 0.78, (110, 150, 200), pelo=(150, 100, 60), brazos=(66 + a, 14), codos=(20, 20), boca=0.2, falda=None, largo=False, pant=(60, 70, 90), lentes=True, borde=N)
        tp.text(162, 126, "HACE COMO QUE…", "arialblack", 20, (230, 240, 236))
        tp.text(392, 126, "¡SHHH!", "arialblack", 22, (250, 210, 110))
        P.notas(tp, t, 356, 430, 178, 160, 2, (250, 210, 110), 0.42)


SPEC = P.spec(
    701, "pizarra", "vals", ['LA FRASE MÁS', 'FAMOSA DEL CINE', 'NO SE DIJO'], 'En Casablanca', 'nunca se dijo', '¿¡NUNCA!?',
    fondos=[(None, 104), ('Y hay otra', 102), ('Cantaba el', 87)],
    poses=[(None, 'señala'), ('nunca se dijo', 'susto'), ('En Casablanca', 'explica'), ('Y hay otra', 'explica'), ('Era bater', 'susto'), ('Cantaba el', 'explica'), ('un pianista', 'festeja'), ('Vos te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En Casablanca', 'Y hay otra', 'NO DICE', '«DE NUEVO»'), ('Y hay otra', 'Cantaba el', 'EL PIANISTA', 'ERA BATERISTA'), ('Cantaba el', 'Vos te', 'OTRO TOCABA', 'FUERA DE CÁMARA')],
    preg=('Vos te', '¿Vos te habías', 'dado cuenta?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Y hay otra', 'c': 'Cantaba él'})
