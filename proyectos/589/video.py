"""589 El cuento donde cada animal es un instrumento."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=589, nombre='El cuento donde cada animal es un instrumento', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 74),
           texto='¡En este cuento, cada animal es un instrumento! Lo escribió Prokófiev en mil novecientos treinta y seis, en unas dos semanas, para enseñarles la orquesta a los chicos. El pajarito es la flauta; el pato, un oboe; el gato, un clarinete, y el lobo, ¡tres cornos! Es Pedro y el lobo. ¿Vos qué personaje serías?')


def dibujo(tp, w, h, t, ki):
    B = (18, 30, 16)
    if TT:
        n = sum(t > TT[c] - 0.15 for c in "abcd")
    else:
        n = int(t * 1.0) % 5
    P.tit(tp, w, ("¿QUIÉN ES QUIÉN?", "PAJARITO: FLAUTA", "PATO: OBOE", "GATO: CLARINETE", "LOBO: 3 CORNOS")[n], AC, m=40)
    for i in range(4):
        x, y = 138 + 204 * (i % 2), 152 + 142 * (i // 2)
        ya, es = i < n, i == n - 1
        dy = -4 * abs(math.sin(t * 6)) if es else 0
        tp.rect(x - 98, y - 66, x + 98, y + 66, fill=((120, 200, 240), (250, 214, 110), (250, 170, 120), (170, 160, 220))[i] if ya else ((74, 108, 118), (116, 110, 70), (120, 92, 74), (92, 90, 114))[i], outline=AC if es else B, w=6 if es else 4, r=14)
        cx, cy = x - 44, y + 6 + dy
        if i == 0:
            tp.poly([(cx - 24, cy + 4), (cx - 48, cy + 14), (cx - 44, cy - 2)], fill=(230, 80, 70), outline=B, w=3)
            tp.circle(cx, cy, 28, fill=(240, 96, 80), outline=B, w=4)
            tp.circle(cx + 6, cy + 9, 15, fill=(255, 206, 180))
            tp.poly([(cx + 25, cy - 8), (cx + 45, cy - 2), (cx + 25, cy + 5)], fill=(255, 200, 70), outline=B, w=3)
            tp.circle(cx + 11, cy - 9, 4, fill=B)
            wy = 10 * math.sin(t * 12)
            tp.poly([(cx - 12, cy - 4), (cx - 30, cy - 20 - wy), (cx + 2, cy + 8)], fill=(200, 60, 56), outline=B, w=3)
        elif i == 1:
            tp.ellipse(cx - 40, cy - 2, cx + 24, cy + 38, fill=(255, 250, 240), outline=B, w=4)
            tp.circle(cx + 14, cy - 16, 20, fill=(255, 250, 240), outline=B, w=4)
            tp.poly([(cx + 30, cy - 20), (cx + 50, cy - 14), (cx + 30, cy - 6)], fill=(255, 150, 50), outline=B, w=3)
            tp.circle(cx + 18, cy - 21, 3.6, fill=B)
            tp.arc(cx - 10, cy + 14, 14, 200, 360, 4, B)
        elif i == 2:
            for d in (-1, 1):
                tp.poly([(cx + d * 8, cy - 26), (cx + d * 28, cy - 46), (cx + d * 32, cy - 14)], fill=(230, 130, 60), outline=B, w=3.4)
            tp.circle(cx, cy, 34, fill=(240, 146, 74), outline=B, w=4)
            for d in (-1, 1):
                tp.ellipse(cx + d * 13 - 6, cy - 14, cx + d * 13 + 6, cy + 2, fill=(210, 240, 120), outline=B, w=2.4)
                tp.line([(cx + d * 13, cy - 12), (cx + d * 13, cy)], 3, B)
                for e in (-5, 5):
                    tp.line([(cx + d * 14, cy + 10 + e * 0.4), (cx + d * 42, cy + 8 + e * 1.6)], 2.4, B)
            tp.poly([(cx - 5, cy + 5), (cx + 5, cy + 5), (cx, cy + 11)], fill=(220, 80, 90), outline=B, w=2)
        else:
            for d in (-1, 1):
                tp.poly([(cx + d * 10, cy - 24), (cx + d * 26, cy - 52), (cx + d * 34, cy - 16)], fill=(110, 114, 136), outline=B, w=3.4)
            tp.poly([(cx - 36, cy - 12), (cx - 18, cy - 30), (cx + 18, cy - 30), (cx + 36, cy - 12), (cx + 24, cy + 14), (cx + 11, cy + 38), (cx - 11, cy + 38), (cx - 24, cy + 14)], fill=(130, 134, 158), outline=B, w=4)
            for d in (-1, 1):
                tp.poly([(cx + d * 6, cy - 6), (cx + d * 22, cy - 14), (cx + d * 18, cy - 2)], fill=(255, 226, 90), outline=B, w=2.4)
            tp.circle(cx, cy + 20, 7, fill=B)
            for d in (-1, 1):
                tp.poly([(cx + d * 3, cy + 31), (cx + d * 10, cy + 31), (cx + d * 6, cy + 40)], fill=WHITE, outline=B, w=1.6)
        ix, iy = x + 44, y + dy
        if not ya:
            tp.text(ix + 4, iy, "?", "arialblack", 58 + 6 * math.sin(t * 5 + i), AC)
            continue
        if i == 3:
            for j, (a, b_) in enumerate(((-18, -26), (22, -20), (2, 24))):
                tp.circle(ix + a, iy + b_, 15, outline=B, w=10)
                tp.circle(ix + a, iy + b_, 15, outline=(255, 206, 80), w=5)
                tp.poly([(ix + a + 8, iy + b_ + 8), (ix + a + 28, iy + b_ + 14), (ix + a + 14, iy + b_ + 27)], fill=(255, 206, 80), outline=B, w=3)
        else:
            z = P.giro(ix, iy, 1, 30)
            largo_, col, ab = ((48, (226, 232, 244), 6), (46, (90, 60, 50), 11), (46, (50, 50, 66), 15))[i]
            tp.line([z(0, -largo_), z(0, largo_)], 15, B)
            tp.line([z(0, -largo_), z(0, largo_)], 9, col)
            if i:
                tp.poly([z(-6, largo_ - 6), z(6, largo_ - 6), z(ab, largo_ + 12), z(-ab, largo_ + 12)], fill=col, outline=B, w=3)
            for j in range(5):
                tp.circle(*z(0, -22 + j * 14), 3.4, fill=(120, 130, 150) if i == 0 else (226, 230, 240))


SPEC = P.spec(
    589, "lima", "folk", ['CADA ANIMAL', 'ES UN', 'INSTRUMENTO'], 'Prokofiev', 'instrumento', '¡QUÉ IDEA!',
    fondos=[(None, 107), ('pajarito', 85), ('lobo', 101)],
    poses=[(None, 'señala'), ('instrumento', 'susto'), ('Prokofiev', 'explica'), ('pajarito', 'explica'), ('tres cornos', 'festeja'), ('personaje', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Prokofiev', 'pajarito', 'PROKÓFIEV, 1936:', 'PARA LOS CHICOS'), ('pajarito', 'Es Pedro', 'CADA UNO CON', 'SU SONIDO'), ('Es Pedro', 'personaje', 'PEDRO', 'Y EL LOBO')],
    preg=('personaje', '¿Qué personaje', 'serías vos?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'pajarito', 'b': 'pato', 'c': 'gato', 'd': 'tres cornos'})
