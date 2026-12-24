"""233 El acorde que resolvió un matemático."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=233, nombre='El acorde que resolvió un matemático', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 58),
           texto="¡Nadie podía sacar este acorde, y lo resolvió un matemático! Es el golpe con el que empieza A Hard Day's Night, de los Beatles. Durante cuarenta años todos discutieron. Hasta que Jason Brown midió cada frecuencia con una fórmula, ¡y encontró que también había un piano! ¿Lo reconocés cuando suena?")


def dibujo(tp, w, h, t, ki):
    u = 0.42 * P.tramo(t, TT, "x", 0.62 / 0.42, 1 / 0.42, True)
    P.tit(tp, w, "¿QUÉ NOTAS SON?" if u < 0.62 else "¡HAY UN PIANO!", COLOR)
    tp.line([(44, 262), (440, 262)], 4, WHITE)
    tp.line([(44, 262), (44, 92)], 4, WHITE)
    pic = {4: 0.8, 9: 1.0, 13: 0.62, 18: 0.9, 23: 0.7, 28: 0.55, 33: 0.42}
    g = 0.55 + 0.45 * math.exp(-u * 1.6)
    for i in range(38):
        h_ = 8 + 7 * abs(math.sin(i * 2.3 + t * 7))
        k = pic.get(i)
        if k:
            h_ = 150 * k * g * (0.94 + 0.06 * math.sin(t * 20 + i))
        c = (255, 190, 70) if k and u >= 0.62 and i in (13, 23, 33) else (COLOR if k else (60, 96, 120))
        tp.line([(56 + i * 10, 260), (56 + i * 10, 260 - h_)], 7, c, cap=False)
    x = 50 + 390 * min(1, u / 0.6)
    if u < 0.62:
        tp.circle(x, 150, 34, outline=WHITE, w=6)
        tp.line([(x + 24, 174), (x + 50, 200)], 9, WHITE)
    act = [2, 5, 9] if u >= 0.62 else []
    P.teclado(tp, 60, 288, 424, 356, 13, act, (255, 190, 70))


SPEC = P.spec(
    233, "cian", "pop", ['ESTE ACORDE LO', 'RESOLVIÓ UN', 'MATEMÁTICO'], 'golpe', 'matematico', '¡FÓRMULA!',
    fondos=[(None, 111), ('Beatles', 87), ('piano', 90)],
    poses=[(None, 'señala'), ('matematico', 'susto'), ('golpe', 'explica'), ('Jason', 'explica'), ('piano', 'festeja'), ('reconoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('golpe', 'Jason', "A HARD DAY'S NIGHT", 'ARRANCA CON UN GOLPE'), ('Jason', 'encontro', 'MIDIÓ CADA', 'FRECUENCIA'), ('encontro', 'reconoces', 'NO SOLO GUITARRAS:', 'HAY UN PIANO')],
    preg=('reconoces', '¿Lo reconocés', 'cuando suena?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'tambien habia'})
