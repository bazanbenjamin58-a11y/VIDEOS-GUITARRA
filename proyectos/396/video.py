"""396 La guitarra que Prince tiró al aire."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=396, nombre='La guitarra que Prince tiró al aire', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡Esta guitarra voló por el aire y nadie la vio caer! Fue en dos mil cuatro, en el homenaje a George Harrison. Prince tocó un solo increíble, tiró la guitarra para arriba… ¡y desapareció! Se fue caminando como si nada. Cuentan que la atajó su asistente. ¿Viste ese video?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¿DÓNDE CAYÓ?", AC)
    B = (20, 14, 34)
    tp.rect(28, 78, 452, 362, fill=(44, 26, 82))
    for x, d in ((90, 70), (390, -70)):
        tp.poly([(x - 14, 78), (x + 14, 78), (x + d + 60, 336), (x + d - 60, 336)], fill=(62, 38, 112))
    tp.poly([(204, 78), (276, 78), (352, 336), (128, 336)], fill=(104, 66, 176))
    tp.rect(28, 330, 452, 362, fill=(120, 74, 56))
    tp.rect(28, 326, 452, 334, fill=(255, 190, 90))
    u = (t % 3.4) / 3.4
    x = 170 + 210 * smooth(max(0, (u - 0.3) / 0.7))
    tira = u < 0.26
    P.monigote(tp, x, 346, 0.98, (150, 60, 190), pelo=(26, 20, 26), piel=(178, 120, 84), brazos=(165, 195) if tira else (16 + 14 * math.sin(t * 9), 16 - 14 * math.sin(t * 9)))
    tp.ellipse(x - 34, 206, x + 34, 222, fill=(206, 40, 60), outline=B, w=3)
    tp.poly([(x - 20, 212), (x - 17, 190), (x + 17, 190), (x + 20, 212)], fill=(206, 40, 60), outline=B, w=3)
    if u < 0.5:
        k = u / 0.5
        guitar(tp, 238 + 6 * k, 236 - 116 * smooth(k), 0.30 * (1 - 0.86 * k), 420 * k, "electrica")
    else:
        k = min(1, (u - 0.5) / 0.12)
        for j, dx in enumerate((-64, 0, 64)):
            s = 40 * k + 5 * math.sin(t * 7 + j)
            if s > 6:
                tp.text(238 + dx, 134 + (10 if j != 1 else 0), "?", "arialblack", s, (255, 220, 90))
    for j in range(5):
        q = (t * 0.7 + j * 0.2) % 1
        tp.circle(240 + 80 * math.sin(j * 2.1), 100 + 210 * q, 3, fill=(190, 150, 240))


SPEC = P.spec(
    396, "violeta", "rock", ['TIRÓ SU GUITARRA', 'AL AIRE Y NADIE', 'LA VIO CAER'], 'Fue', 'caer', '¿DÓNDE ESTÁ?',
    fondos=[(None, 91), ('Prince', 103), ('Cuentan', 86)],
    poses=[(None, 'señala'), ('caer', 'susto'), ('Fue', 'explica'), ('Prince', 'festeja'), ('Cuentan', 'explica'), ('Viste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Fue', 'Prince', 'HOMENAJE A GEORGE', 'HARRISON, 2004'), ('Prince', 'Cuentan', 'PRINCE LA TIRÓ', 'Y SE FUE CAMINANDO'), ('Cuentan', 'Viste', 'DICEN QUE LA ATAJÓ', 'SU ASISTENTE')],
    preg=('Viste', '¿Viste', 'ese video?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
