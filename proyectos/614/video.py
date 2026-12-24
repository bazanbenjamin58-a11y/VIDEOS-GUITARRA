"""614 Se olvidó la letra y ganó un Grammy."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=614, nombre='Se olvidó la letra y ganó un Grammy', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 70),
           texto='¡Se olvidó la letra delante de todos, y ganó un Grammy! Berlín, mil novecientos sesenta. Ella Fitzgerald canta Mack the Knife y, en la mitad, se queda en blanco. ¿Frenó? ¡Ni loca! Empezó a inventar versos sobre su propio olvido, imitó a Louis Armstrong, y siguió hasta el final. El público deliraba. ¿Qué hacés vos cuando te olvidás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "p"), 2.3)
    B = (20, 16, 26)
    P.tit(tp, w, ("¿¿CÓMO SEGUÍA??", "¡LO INVENTO!", "¡QUÉ NOCHE, ELLA!")[k], AC, m=46)
    s = math.sin(t * 2.6)
    tp.poly([(150, 84), (210, 84), (300, 340), (60, 340)], fill=(70, 58, 40))
    tp.ellipse(56, 322, 304, 362, fill=(120, 96, 50))
    P.figura(tp, 178, 346, 1.12, (90, 130, 220), pelo=(40, 28, 32), piel=(150, 98, 70), brazos=((60, 60), (70 + 14 * s, 26), (110 + 10 * s, 110 - 10 * s))[k], codos=((96, 96), (60, 74), (30, 30))[k], boca=(0.2, 0.9 if s > -0.4 else 0.4, 0.9)[k], falda="larga", largo=False, borde=B, gira=0 if k else 0.4 * s)
    for i in range(6):
        q = math.radians(196 + i * 30)
        tp.circle(178 + 29 * math.cos(q), 346 - 188 * 1.12 + 20 * math.sin(q), 11, fill=(40, 28, 32))
    for i in range(3):
        tp.circle(178 + (i - 1) * 13, 346 - 134 * 1.12 + 3 * (1 - abs(i - 1)), 4, fill=WHITE)
    for d in (-1, 1):
        tp.circle(178 + d * 30, 346 - 166 * 1.12, 4.4, fill=(255, 224, 120))
    if k == 0:
        for i, (x, y) in enumerate(((326, 140), (392, 196), (320, 254), (404, 300))):
            tp.text(x, y + 6 * math.sin(t * 3 + i), "?", "arialblack", 60 + 12 * math.sin(t * 2.6 + i), (255, 206, 70) if i % 2 else WHITE)
        tp.text(76, 150, "…", "arialblack", 54, WHITE)
    elif k == 1:
        fr = ("¿Y AHORA", "QUÉ VIENE?", "¡NO ME", "ACUERDO!")
        tp.ellipse(262, 104, 444, 300, fill=WHITE, outline=AC, w=5)
        tp.poly([(284, 246), (238, 196), (272, 206)], fill=WHITE)
        for i, x in enumerate(fr):
            tp.text(353, 150 + i * 35, x, "arialblack", 21, B if i < 2 else (200, 60, 60))
        for i in range(4):
            u = (t * 0.5 + i / 4) % 1
            P.nota(tp, 290 + 40 * i, 346 - 30 * u, 0.7, (255, 206, 70))
    else:
        for i, x in enumerate((318, 402)):
            y = 236 - 5 * abs(math.sin(t * 3 + i))
            tp.rect(x - 34, y + 74, x + 34, y + 96, fill=(120, 80, 50), outline=AC, w=3, r=4)
            tp.rect(x - 22, y + 54, x + 22, y + 74, fill=(214, 160, 60), outline=B, w=3)
            tp.poly([(x - 9, y + 54), (x + 9, y + 54), (x + 16, y + 20), (x - 16, y + 20)], fill=(240, 190, 80), outline=B, w=3)
            tp.poly([(x - 14, y + 22), (x + 14, y + 22), (x + 34, y - 42), (x - 34, y - 42)], fill=(255, 214, 100), outline=B, w=4)
            tp.ellipse(x - 34, y - 54, x + 34, y - 30, fill=(150, 104, 40), outline=B, w=4)
            tp.line([(x + 14, y + 16), (x + 30, y + 26)], 5, (240, 190, 80))
        for i in range(12):
            u = (t * 0.4 + i / 12) % 1
            tp.rect(52 + (i * 71) % 380, 92 + 250 * u, 60 + (i * 71) % 380, 100 + 250 * u, fill=((255, 120, 110), (120, 210, 240), (255, 224, 120))[i % 3])
        tp.text(360, 122, "GRAMMY", "arialblack", 28, WHITE)


SPEC = P.spec(
    614, "oro", "blues", ['OLVIDÓ', 'LA LETRA Y', 'GANÓ UN GRAMMY'], 'Berlin', 'letra', '¿CÓMO SEGUÍA?',
    fondos=[(None, 91), ('Empezo', 82), ('El publico', 103)],
    poses=[(None, 'señala'), ('letra', 'susto'), ('Berlin', 'explica'), ('Ni loca', 'festeja'), ('Empezo', 'explica'), ('El publico', 'festeja'), ('te olvidas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Berlin', 'Freno', 'ELLA FITZGERALD:', 'EN BLANCO'), ('Freno', 'El publico', 'INVENTÓ VERSOS', 'EN EL MOMENTO'), ('El publico', 'te olvidas', '2 PREMIOS', 'GRAMMY')],
    preg=('te olvidas', '¿Qué hacés', 'si te olvidás?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'inventar', 'p': 'El publico'})
