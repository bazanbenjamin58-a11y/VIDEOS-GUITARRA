"""387 El bajo perdido de McCartney."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=387, nombre='El bajo perdido de McCartney', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 62),
           texto='¡El bajo de Paul McCartney estuvo perdido cincuenta y un años! Lo compró en Hamburgo, por unas treinta libras, y grabó los primeros éxitos de los Beatles. Se lo robaron en mil novecientos setenta y dos. Hicieron una campaña para buscarlo, ¡y apareció en un altillo inglés! ¿Qué perdiste vos y querés recuperar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¿DÓNDE ESTÁ?", AC)
    a = 1972 + int(min(1, (t % 4.4) / 3.0) * 51)
    if TT:
        a = 1961 if t < TT["r"] - 0.1 else 1972 + int(51 * max(0, min(1, (t - TT["r"] - 0.9) / max(0.5, TT["f"] - TT["r"] - 1.0))))
    listo = a >= 2023
    tp.poly([(24, 356), (24, 190), (240, 84), (456, 190), (456, 356)], fill=(74, 50, 34))
    for x0, x1 in ((24, 240), (456, 240)):
        tp.line([(x0, 190), (x1, 84)], 9, (120, 82, 52))
    for i in range(6):
        tp.line([(60 + i * 72, 356), (60 + i * 72, 188 - (36 * (2.5 - abs(i - 2.5))) + 16)], 3, (96, 64, 42))
    tp.rect(24, 340, 456, 358, fill=(120, 82, 52))
    if listo or int(t * 3) % 2:
        tp.poly([(212, 90), (268, 90), (352, 342), (140, 342)], fill=(150, 118, 70) if listo else (100, 74, 48))
    f = P.giro(244, 262, 0.98, 24 + (4 * math.sin(t * 5) if listo else 0))
    tp.line([f(0, -40), f(0, -150)], 21, (30, 20, 12))
    tp.line([f(0, -40), f(0, -148)], 14, (90, 54, 32))
    tp.poly([f(-13, -146), f(13, -146), f(17, -186), f(-17, -186)], fill=(40, 26, 18), outline=(30, 20, 12), w=3)
    for s in (-1, 1):
        for k in (156, 174):
            tp.circle(*f(s * 21, -k), 5, fill=(226, 214, 180))
    cuerpo = P.suave([f(x, y) for x, y in ((0, -56), (40, -52), (46, -26), (30, -4), (44, 10), (56, 40), (34, 72), (0, 78), (-34, 72), (-56, 40), (-44, 10), (-30, -4), (-46, -26), (-40, -52))])
    tp.poly(cuerpo, fill=(206, 116, 44), outline=(30, 20, 12), w=6)
    tp.poly(P.suave([f(x * 0.7, y * 0.74 + 2) for x, y in ((0, -56), (40, -52), (46, -26), (30, -4), (44, 10), (56, 40), (34, 72), (0, 78), (-34, 72), (-56, 40), (-44, 10), (-30, -4), (-46, -26), (-40, -52))]), fill=(240, 170, 80))
    for y in (-28, 14):
        tp.poly([f(-16, y), f(16, y), f(16, y + 13), f(-16, y + 13)], fill=(30, 26, 24), outline=(200, 200, 206), w=2)
    tp.poly([f(-15, 40), f(15, 40), f(15, 48), f(-15, 48)], fill=(60, 34, 20))
    for i in range(4):
        tp.line([f(-6 + i * 4, 44), f(-6 + i * 4, -148)], 2, (240, 236, 220))
    if not listo:
        for j in range(7):
            k = (t * 0.2 + j * 0.31) % 1
            tp.circle(110 + (j * 53) % 270, 150 + 170 * k, 3, fill=(190, 170, 140))
        for s, x in ((-1, 58), (1, 422)):
            for k in range(4):
                tp.line([(x - s * 34, 200), (x + s * (10 - k * 10), 214 + k * 14)], 2, (200, 196, 190))
    tp.rect(48, 292, 154, 336, fill=(24, 18, 12), outline=AC, w=4, r=8)
    tp.text(101, 314, str(a), "arialblack", 32, (120, 240, 140) if listo else AC)


SPEC = P.spec(
    387, "oro", "rock", ['PERDIDO DURANTE', 'CINCUENTA Y UN', 'AÑOS'], 'Lo compro', 'anos', '¡51 AÑOS!',
    fondos=[(None, 114), ('Lo compro', 145), ('Hicieron', 117)],
    poses=[(None, 'señala'), ('anos', 'susto'), ('Lo compro', 'explica'), ('Se lo robaron', 'susto'), ('y aparecio', 'festeja'), ('Que perdiste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lo compro', 'Se lo robaron', 'HAMBURGO, 1961:', '30 LIBRAS'), ('Se lo robaron', 'Hicieron', 'ROBADO EN', '1972'), ('Hicieron', 'Que perdiste', 'APARECIÓ EN', 'UN ALTILLO')],
    preg=('Que perdiste', '¿Qué querés', 'recuperar vos?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'mil novecientos', 'f': 'y aparecio'})
