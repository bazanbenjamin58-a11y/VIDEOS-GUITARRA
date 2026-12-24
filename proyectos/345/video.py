"""345 Por qué la orquesta afina con el oboe."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=345, nombre='Por qué la orquesta afina con el oboe', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¿Por qué toda la orquesta afina con el oboe? Porque su sonido es brillante y parejo, y se escucha por encima de todos. Además, es difícil corregirlo en el momento: ¡así que los demás lo siguen a él! Toca un La, y se acomodan cien músicos. ¿Vos afinás de oído, o con el celular?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TODOS CON EL LA", AC)
    u = P.ida_vuelta(t, 0.9, 0.9)
    f = P.giro(110, 224, 1, 14 + 2 * math.sin(t * 2.4))
    tp.line([f(0, -134), f(0, -112)], 6, (240, 214, 150))
    tp.poly([f(-7, -114), f(7, -114), f(12, 86), f(-12, 86)], fill=(52, 40, 46), outline=(200, 206, 220), w=4)
    tp.poly([f(-13, 84), f(13, 84), f(27, 126), f(-27, 126)], fill=(52, 40, 46), outline=(200, 206, 220), w=4)
    n = int(t * 4) % 7
    for i in range(7):
        tp.circle(*f(0, -88 + i * 25), 8, fill=(255, 226, 140) if i == n else (206, 212, 226), outline=(20, 22, 30), w=3)
        if i % 2:
            tp.line([f(9, -88 + i * 25), f(18, -78 + i * 25)], 4, (206, 212, 226))
    for k in range(4):
        r = 30 + ((t * 60 + k * 34) % 136)
        tp.line([(118 + r * math.cos(q), 200 + r * math.sin(q)) for q in [math.radians(d) for d in range(-42, 43, 12)]], 6, P.lerp3(AC, CARD, r / 166))
    tp.text(204, 112, "LA", "arialblack", 42, (255, 226, 140))
    for i in range(12):
        x, y = 296 + (i % 3) * 58, 118 + (i // 3) * 64
        fase = (i * 1.9) * (1 - u)
        d = 13 * math.sin(t * 6 + fase)
        c = P.lerp3(((230, 90, 80), (120, 150, 240), (240, 170, 70), (180, 120, 230))[i % 4], (110, 226, 150), u)
        g = P.giro(x, y + d * 0.4, 0.74, 24 + d)
        tp.line([g(0, -16), g(0, -48)], 5, (236, 214, 170))
        for yy, r in ((-7, 16), (16, 21)):
            tp.circle(*g(0, yy), r * 0.74 + 3, fill=(14, 16, 24))
        for yy, r in ((-7, 16), (16, 21)):
            tp.circle(*g(0, yy), r * 0.74, fill=c)


SPEC = P.spec(
    345, "cian", "vals", ['¿POR QUÉ TODOS', 'AFINAN CON', 'EL OBOE?'], 'Porque', 'oboe', '¿EL OBOE?',
    fondos=[(None, 91), ('Ademas', 80), ('Toca un', 90)],
    poses=[(None, 'señala'), ('oboe', 'susto'), ('Porque', 'explica'), ('Ademas', 'explica'), ('Toca un', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Porque', 'Ademas', 'SUENA BRILLANTE', 'Y PAREJO'), ('Ademas', 'Toca un', 'ES DIFÍCIL', 'CORREGIRLO'), ('Toca un', 'Vos', 'TOCA UN LA Y', 'CIEN LO SIGUEN')],
    preg=('Vos', '¿Vos de oído,', 'o con el celular?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
