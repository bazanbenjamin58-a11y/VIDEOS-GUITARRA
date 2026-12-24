"""473 La receta de Santiago para cada ánimo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=473, nombre='La receta de Santiago para cada ánimo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡La Biblia trae una receta para cada estado de ánimo! Santiago cinco lo resume en dos preguntas. ¿Estás triste? Orá. ¿Estás contento? Cantá. ¡Así de simple! Se lo escribió a gente que vivía lejos de su casa, y sufría. ¿Hoy a vos qué te toca, orar o cantar?')


def dibujo(tp, w, h, t, ki):
    B = (30, 40, 50)
    c = P.tramo(t, TT, "x", 2.1, 4.6) / 5
    f = smooth(min(1, max(0, (c - 0.42) / 0.1))) * (1 - smooth(min(1, max(0, (c - 0.92) / 0.08))))
    P.tit(tp, w, "1 POR DÍA", AC, m=40)
    x, y = 122, 176
    tp.rect(46, 92, 200, 268, fill=P.lerp3((206, 220, 240), (255, 240, 180), f), outline=B, w=4, r=18)
    if f > 0.5:
        P.rayos(tp, x, y, 56, 68, 14, (255, 200, 60), t, 6)
    else:
        for i in range(5):
            u = (t * 1.3 + i * 0.23) % 1
            yy = 110 + 146 * u
            tp.line([(66 + i * 28, yy), (62 + i * 28, yy + 12)], 4, (120, 160, 220))
    P.carita(tp, x, y, 46 + 2 * math.sin(t * 5), P.lerp3((150, 190, 240), (255, 214, 80), f), feliz=2 * f - 1)
    if f < 0.3:
        u = (t * 0.8) % 1
        gx, gy = x + 20, y + 4 + 34 * u
        tp.poly(P.suave([(gx, gy - 9), (gx - 6, gy + 2), (gx, gy + 8), (gx + 6, gy + 2)]), fill=(70, 140, 230), outline=B, w=2)
    tp.poly([(216, 92), (430, 84), (438, 346), (224, 356)], fill=(255, 254, 248), outline=B, w=5)
    tp.text(256, 118, "Rp/", "arialblack", 29, AC)
    tp.line([(292, 122), (416, 118)], 3, (190, 200, 206))
    tp.line([(234, 142), (420, 136)], 3, (190, 200, 206))
    a, b_ = min(1, max(0, c / 0.14)), min(1, max(0, (c - 0.46) / 0.14))
    for k, (y0, l1, l2, u, col) in enumerate(((172, "¿TRISTE?", "ORÁ", a, (60, 110, 190)), (246, "¿CONTENTO?", "CANTÁ", b_, (220, 120, 20)))):
        tp.text(326, y0, l1, "arialblack", 23, B)
        if u > 0.4:
            e = smooth(min(1, (u - 0.4) / 0.6))
            tp.rect(326 - 66 * e, y0 + 17, 326 + 66 * e, y0 + 51, fill=col, outline=B, w=3, r=9)
            if e > 0.8:
                tp.text(326, y0 + 34, l2, "arialblack", 25, WHITE)
    tp.line(P.suave([(262, 336), (276, 318), (290, 338), (304, 320), (322, 334), (344, 322)])[:28], 4, (60, 80, 150))
    tp.text(388, 330, "St 5:13", "arialblack", 17, B)
    if f > 0.5:
        P.notas(tp, t, 60, 190, 262, 110, 3, (220, 120, 20), 0.7)
    yy = 322 + 3 * math.sin(t * 3)
    for k, col in enumerate(((240, 90, 90), (90, 170, 230))):
        z = P.giro(84 + k * 78, yy, 1, -24 + 40 * k)
        tp.line([z(-22, 0), z(22, 0)], 32, B)
        tp.line([z(-22, 0), z(0, 0)], 25, col)
        tp.line([z(0, 0), z(22, 0)], 25, WHITE)
        tp.rect(z(-3, 0)[0] - 1, z(0, -11)[1], z(3, 0)[0], z(0, 11)[1], fill=WHITE)
        P.nota(tp, z(15, 7)[0], z(15, 7)[1], 0.34, B)


SPEC = P.spec(
    473, "turquesa", "pop", ['¿TRISTE O FELIZ?', 'LA BIBLIA TIENE', 'LA RECETA'], 'Santiago', 'receta', '¡TOMÁ NOTA!',
    fondos=[(None, 102), ('contento', 121), ('lejos', 106)],
    poses=[(None, 'señala'), ('receta', 'festeja'), ('Santiago', 'explica'), ('Canta', 'festeja'), ('lejos', 'explica'), ('Hoy', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Santiago', 'contento', '¿TRISTE? ORÁ.', 'SANTIAGO 5:13'), ('contento', 'lejos', '¿CONTENTO?', '¡CANTÁ!'), ('lejos', 'Hoy', 'PARA GENTE LEJOS', 'DE SU CASA')],
    preg=('Hoy', '¿Orar', 'o cantar?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Estas contento'})
