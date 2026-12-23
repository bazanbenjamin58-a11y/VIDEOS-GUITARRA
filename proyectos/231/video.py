"""231 La balada que empieza con dos errores."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=231, nombre='La balada que empieza con dos errores', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 60),
           texto='¡Esta canción empieza con dos errores! En Good Riddance, el guitarrista de Green Day arranca, se equivoca, para, y arranca otra vez. ¡Y lo dejaron en el disco! Hoy suena en todas las despedidas. A veces, el error la hace más humana. ¿Vos subirías una toma con un error?')


def dibujo(tp, w, h, t, ki):
    u = (t * 0.36) % 1
    x = 44 + 392 * u
    e1, e2 = 128, 226
    est = "TOMA 1" if x < e1 else ("TOMA 2" if x < e2 else "TOMA 3")
    P.tit(tp, w, est, ROJO if x < e2 else AC)
    tp.rect(32, 92, 448, 268, fill=(18, 44, 34), outline=TINTA, w=5, r=12)
    for i in range(60):
        a = 40 + i * 6.7
        if e1 - 8 < a < e1 + 20 or e2 - 8 < a < e2 + 20:
            g = 3
        else:
            g = 16 + 46 * abs(math.sin(i * 0.83) * math.cos(i * 0.31 + 1))
        c = COLOR if a < x else (70, 110, 90)
        tp.line([(a, 180 - g), (a, 180 + g)], 4, c)
    for e in (e1, e2):
        if x > e:
            z = 1 + max(0, 0.8 - (x - e) / 26)
            for s in (-1, 1):
                tp.line([(e + 6 - 17 * z, 180 - s * 17 * z), (e + 6 + 17 * z, 180 + s * 17 * z)], 10, ROJO)
    tp.line([(x, 84), (x, 276)], 5, WHITE)
    tp.poly([(x - 12, 78), (x + 12, 78), (x, 96)], fill=WHITE, outline=TINTA, w=3)
    if x > 300:
        z = min(1, (x - 300) / 20)
        tp.line([(350, 312), (350 + 22 * z, 334), (350 + 66 * z, 334 - 48 * z)], 13, AC)
        tp.text(200, 316, "¡QUEDÓ!", "arialblack", 38 * z + 2, AC)
    else:
        tp.text(240, 316, "UY…" if x > e1 and (x - e1) % 98 < 40 else "GRABANDO", "arialblack", 34, TINTA)


SPEC = P.spec(
    231, "verde", "pop", ['ESTA CANCIÓN', 'EMPIEZA CON', 'DOS ERRORES'], 'Good', 'errores', '¡DOS ERRORES!',
    fondos=[(None, 87), ('despedidas', 97), ('humana', 102)],
    poses=[(None, 'señala'), ('errores', 'susto'), ('Good', 'explica'), ('disco', 'festeja'), ('despedidas', 'explica'), ('subirias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Good', 'dejaron', 'GREEN DAY', 'SE EQUIVOCA Y SIGUE'), ('dejaron', 'A veces', 'LO DEJARON', 'EN EL DISCO'), ('A veces', 'subirias', 'EL ERROR LA HACE', 'MÁS HUMANA')],
    preg=('subirias', '¿Subirías una', 'toma con error?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
