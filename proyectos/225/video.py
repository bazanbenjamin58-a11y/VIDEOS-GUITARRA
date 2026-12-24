"""225 El tema que era aburrido."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=225, nombre='El tema que era aburrido', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 62),
           texto='Este temazo… ¡al principio era aburrido! Mark Knopfler compuso Sultans of Swing en una guitarra de metal, y le parecía soso. Un día se compró una Strat, la enchufó… ¡y el tema cobró vida! A veces no falta talento: falta cambiar algo. ¿Te pasó con un tema tuyo?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x")
    v_ = k > 0.5
    P.tit(tp, w, "¡COBRÓ VIDA!" if v_ else "MMM… SOSO", AC if v_ else (120, 120, 130))
    s = abs(1 - 2 * k)
    if v_:
        P.rayos(tp, 150, 226, 98, 120, 14, (255, 190, 60), t, 7)
        guitar(tp, 150, 264, 0.38 * (0.4 + 0.6 * s), 12 + 5 * math.sin(t * 7), "electrica")
    else:
        T = guitar(tp, 150, 264, 0.38 * (0.4 + 0.6 * s), 12, "acustica")
        for a, b, r in ((0, 45, 100), (0, -65, 76)):
            tp.poly(T([(a + r * math.cos(i * math.pi / 15), b + r * math.sin(i * math.pi / 15)) for i in range(30)]), fill=(178, 184, 194))
        tp.poly(T([(52 * math.cos(i * math.pi / 15), 40 + 52 * math.sin(i * math.pi / 15)) for i in range(30)]), fill=(140, 146, 158))
        for i in range(12):
            tp.poly(T([(36 * math.cos(i * math.pi / 6) + 6 * math.cos(j), 40 + 36 * math.sin(i * math.pi / 6) + 6 * math.sin(j)) for j in range(6)]), fill=(96, 100, 112))
    a = 7 + 44 * k
    P.onda(tp, 262, 452, 170, a, t if v_ else t * 0.2, AC if v_ else (150, 150, 160), 9, 0.07)
    P.carita(tp, 356, 290, 46, (255, 210, 80) if v_ else (200, 200, 206), 1.0 if v_ else -0.35)


SPEC = P.spec(
    225, "rojo", "pop", ['ESTE TEMAZO', 'AL PRINCIPIO ERA', 'ABURRIDO'], 'Mark', 'aburrido', '¡ABURRIDO!',
    fondos=[(None, 102), ('Strat', 86), ('talento', 96)],
    poses=[(None, 'señala'), ('aburrido', 'susto'), ('Mark', 'explica'), ('Strat', 'festeja'), ('talento', 'explica'), ('paso', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Mark', 'Strat', 'SULTANS OF SWING', 'SONABA SOSO'), ('Strat', 'talento', 'LA TOCÓ EN UNA STRAT', 'Y COBRÓ VIDA'), ('talento', 'paso', 'A VECES FALTA', 'CAMBIAR ALGO')],
    preg=('paso', '¿Te pasó con', 'un tema tuyo?'),
    lado='der', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'cobro'})
