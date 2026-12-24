"""625 El barrio que no existe."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=625, nombre='El barrio que no existe', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 74),
           texto="¡Millones cantan sobre un barrio que no existe! Don't Stop Believin', de Journey, habla de un chico nacido en South Detroit, el sur de Detroit. Buscalo en el mapa: al sur del centro hay un río, y del otro lado… ¡ya es Canadá! El cantante probó con norte, este y oeste, pero sur le sonaba mejor. ¿Qué otra canción tiene un error?")


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "c"), 2.3)
    P.tit(tp, w, ("¿SOUTH DETROIT?", "¡ES CANADÁ!", "SUENA MEJOR")[k], AC, m=46)
    s = math.sin(t * 2.4)
    B = (12, 22, 40)
    if k < 2:
        tp.rect(34, 82, 446, 360, fill=(60, 110, 90))
        for i in range(8):
            tp.line([(34 + i * 59, 84), (34 + i * 59, 206)], 3, (90, 146, 120))
        for i in range(4):
            tp.line([(36, 96 + i * 32), (444, 96 + i * 32)], 3, (90, 146, 120))
        ar = [(34, 214), (110, 206), (190, 222), (270, 214), (350, 196), (446, 204)]
        ab = [(446, 262), (350, 254), (270, 272), (190, 280), (110, 262), (34, 270)]
        tp.poly(ar + ab, fill=(70, 160, 230), outline=B, w=4)
        for i in range(6):
            x = 40 + (i * 74 + t * 16) % 372
            tp.line([(x, 236 + (i % 2) * 14), (x + 24, 236 + (i % 2) * 14)], 4, (170, 220, 250))
        tp.rect(152, 106, 328, 146, fill=(240, 246, 250), outline=B, w=4, r=8)
        tp.text(240, 126, "DETROIT", "arialblack", 28, B)
        if k == 0:
            tp.rect(70, 296, 410, 340, fill=(240, 246, 250), outline=B, w=4, r=8)
            tp.text(240, 318, "¿SUR DE DETROIT?", "arialblack", 26, (210, 60, 60))
        else:
            tp.rect(34, 272, 446, 360, fill=(200, 60, 60))
            tp.poly(ab[::-1] + [(446, 300), (34, 300)], fill=(200, 60, 60))
            tp.line(ab, 4, B)
            tp.text(240, 340, "WINDSOR, CANADÁ", "arialblack", 23, WHITE)
            z = P.giro(240, 298, 0.62 + 0.03 * s, 0)
            h = [(0, -40), (8, -24), (18, -28), (14, -8), (28, -18), (32, -10), (44, -10), (38, 2), (42, 8), (18, 22), (20, 30), (2, 26), (2, 44)]
            tp.poly([z(a, b) for a, b in h] + [z(-a, b) for a, b in h[::-1]], fill=WHITE)
        y = 176 if k == 0 else 176 + 74 * min(1, P.tramo(t, TT, "b", 1.6, 2.3))
        x = 372
        y -= 8 * abs(math.sin(t * 4))
        tp.poly(P.suave([(x, y + 24), (x - 18, y - 6), (x - 14, y - 26), (x, y - 33), (x + 14, y - 26), (x + 18, y - 6)]), fill=(255, 90, 90), outline=B, w=4)
        tp.circle(x, y - 14, 7, fill=WHITE)
    else:
        P.figura(tp, 118, 352, 1.06, (255, 206, 70), pelo=(90, 60, 50), brazos=(26, 26), codos=(66, 66), boca=0.9 if s > -0.3 else 0.4, falda=None, largo=True, pant=(70, 90, 150), borde=B)
        tp.line([(118, 210), (118, 226)], 9, (190, 196, 210))
        op = ("NORTH", "EAST", "WEST", "SOUTH")
        for i, x in enumerate(op):
            y = 118 + i * 60
            ok = i == 3
            tp.rect(214, y - 24, 436, y + 24, fill=(30, 90, 70) if ok else (40, 50, 74), outline=(110, 230, 150) if ok else (120, 130, 160), w=5, r=10)
            tp.text(304, y, x, "arialblack", 27 + (2 * s if ok else 0), WHITE if ok else (150, 160, 190))
            tp.text(408, y, "✓" if ok else "✗", "arialblack", 32, (110, 230, 150) if ok else (255, 100, 100))


SPEC = P.spec(
    625, "cian", "rock", ['CANTAN SOBRE', 'UN BARRIO QUE', 'NO EXISTE'], "Don't", 'no existe', '¿¡CÓMO!?',
    fondos=[(None, 103), ('Buscalo', 107), ('El cantante', 87)],
    poses=[(None, 'señala'), ('no existe', 'susto'), ("Don't", 'explica'), ('Buscalo', 'explica'), ('Canada', 'festeja'), ('El cantante', 'explica'), ('Que otra', 'señala')],
    dibujo=dibujo,
    tarjetas=[("Don't", 'Buscalo', 'JOURNEY, 1981:', 'SOUTH DETROIT'), ('Buscalo', 'El cantante', 'AL SUR: UN RÍO', '¡Y CANADÁ!'), ('El cantante', 'Que otra', 'LO ELIGIÓ PORQUE', 'SONABA MEJOR')],
    preg=('Que otra', '¿Qué otra tiene', 'un error?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'ya es', 'c': 'El cantante'})
