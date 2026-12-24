"""619 El baile griego que inventó una película."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=619, nombre='El baile griego que inventó una película', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 76),
           texto='¡El baile griego más famoso no es tradicional: lo inventó una película! En mil novecientos sesenta y cuatro, Anthony Quinn tenía que bailar en la playa para Zorba el griego, pero se había lastimado el pie y no podía saltar. ¿La solución? Arrastrar los pasos, y acelerar de a poco. Nació el sirtaki, y hoy lo baila toda Grecia. ¿Lo bailaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("s", "n"), 2.3)
    B = (24, 60, 80)
    P.tit(tp, w, ("¡AY, EL PIE!", "ARRASTRÁ… ¡Y ACELERÁ!", "¡OPA! ¡SIRTAKI!")[k], AC, m=44)
    s = math.sin(t * 2.4)
    tp.rect(44, 82, 446, 360, fill=(150, 214, 240))
    tp.rect(44, 232, 446, 300, fill=(40, 140, 200))
    for i in range(8):
        x = 48 + (i * 57 + t * 10) % 370
        tp.line([(x, 246 + (i % 3) * 16), (x + 26, 246 + (i % 3) * 16)], 4, (150, 214, 240))
    tp.rect(44, 296, 446, 360, fill=(246, 222, 166))
    for i, x in enumerate((60, 112)):
        if k < 2:
            tp.rect(x, 196 - i * 16, x + 50, 236, fill=WHITE, outline=B, w=3)
            tp.ellipse(x + 5, 176 - i * 16, x + 45, 214 - i * 16, fill=(40, 110, 190), outline=B, w=3)
            tp.rect(x, 196 - i * 16, x + 50, 236, fill=WHITE, outline=B, w=3)
            tp.rect(x + 18, 212, x + 32, 236, fill=(40, 110, 190))
    if k == 0:
        x, y = 262, 346
        P.figura(tp, x, y, 1.12, (60, 60, 76), pelo=(120, 116, 116), piel=(226, 176, 136), brazos=(70 + 5 * s, 60), codos=(30, 40), boca=-0.8, falda=None, largo=False, pant=(60, 60, 76), borde=B)
        tp.ellipse(x + 4, y - 20, x + 42, y + 8, fill=WHITE, outline=B, w=4)
        for i in range(3):
            tp.line([(x + 12 + i * 9, y - 18), (x + 8 + i * 9, y + 5)], 3, (200, 206, 214))
        for i in range(5):
            a = math.radians(-70 + i * 28 + 6 * s)
            tp.line([(x + 24 + 34 * math.cos(a), y - 6 + 34 * math.sin(a)), (x + 24 + 50 * math.cos(a), y - 6 + 50 * math.sin(a))], 6, (230, 60, 60))
        tp.text(384, 152 + 4 * s, "¡AUCH!", "arialblack", 30, (210, 50, 50))
        tp.text(384, 190, "¿Y EL SALTO?", "arialblack", 15, B)
    elif k == 1:
        u = P.tramo(t, TT, "s", 4.0, 4.6)
        v_ = 1.4 + 7 * u
        x = 190
        paso = 16 * math.sin(t * v_)
        P.figura(tp, x, 346, 1.1, (60, 60, 76), pelo=(120, 116, 116), piel=(226, 176, 136), brazos=(92 + 5 * s, 92 - 5 * s), codos=(4, 4), boca=0.7, falda=None, largo=False, pant=(60, 60, 76), paso_=paso, borde=B)
        for d in (-1, 1):
            tp.line(P.suave([(x + d * 40 + paso, 354), (x + d * 56 + paso, 350), (x + d * 78 + paso, 356)])[:-6], 5, (206, 170, 110))
        tp.text(372, 122, "VELOCIDAD", "arialblack", 18, B)
        tp.rect(306, 136, 438, 164, fill=WHITE, outline=B, w=4, r=8)
        tp.rect(310, 140, 310 + 124 * max(0.08, min(1, u)), 160, fill=(255, int(150 - 90 * min(1, u)), 70), r=6)
        P.notas(tp, t * (0.6 + u), 310, 430, 186, 226, 4, (30, 70, 110), 0.7)
    else:
        q = 14 * math.sin(t * 6)
        for i, x in enumerate((96, 194, 292, 390)):
            f_ = i % 2 == 1
            P.figura(tp, x, 344 - 5 * abs(math.sin(t * 6)), 0.98, ((250, 246, 240), (220, 70, 80), (250, 246, 240), (50, 130, 200))[i], pelo=((50, 36, 34), (80, 50, 36), (120, 116, 116), (40, 30, 30))[i], piel=(230, 182, 142), brazos=(24 if i == 0 else 104, 24 if i == 3 else 104), codos=(8 if i == 0 else -10, 8 if i == 3 else -10), boca=0.9, falda="corta" if f_ else None, largo=f_, pant=(40, 60, 100), paso_=q, borde=B, faja=(50, 130, 200) if not f_ else None)
        P.notas(tp, t * 1.4, 60, 430, 112, 134, 6, (30, 70, 110), 0.62)


SPEC = P.spec(
    619, "turquesa", "folk", ['ESTE BAILE', 'GRIEGO ES', 'DE PELÍCULA'], 'En mil', 'pelicula', '¿¡DE MENTIRA!?',
    fondos=[(None, 129), ('para Zorba', 92), ('Nacio', 129)],
    poses=[(None, 'señala'), ('pelicula', 'susto'), ('En mil', 'explica'), ('lastimado', 'susto'), ('La solucion', 'explica'), ('Nacio', 'festeja'), ('Lo bailaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En mil', 'La solucion', 'ANTHONY QUINN,', 'CON EL PIE ROTO'), ('La solucion', 'Nacio', 'ARRASTRAR… ¡Y', 'DE A POCO, CORRER!'), ('Nacio', 'Lo bailaste', 'SIRTAKI:', 'MÁS NUEVO QUE EL ROCK')],
    preg=('Lo bailaste', '¿Lo bailaste', 'alguna vez?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'Arrastrar los', 'n': 'Nació el'})
