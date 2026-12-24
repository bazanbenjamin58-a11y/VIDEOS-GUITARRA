"""344 El tango y el reggaetón son primos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=344, nombre='El tango y el reggaetón son primos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 74),
           texto='¡El tango y el reggaetón comparten el mismo ritmo! Contá hasta ocho, y aplaudí en el uno, el cuatro y el siete. Tres, más tres, más dos. Está en la milonga, en la habanera cubana, y en casi todo el reggaetón. ¡Son primos lejanos! ¿Te animás a rasguearlo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "3 + 3 + 2", AC)
    n = int(t * 4) % 8
    f = (t * 4) % 1
    cols = ((226, 60, 60), (40, 130, 220), (255, 170, 40))
    for i in range(8):
        g = 0 if i < 3 else 1 if i < 6 else 2
        fuerte = i in (0, 3, 6)
        x = 34 + i * 52.4
        on = i == n
        e = 7 * (1 - f) if on and fuerte else 0
        c = cols[g] if fuerte else P.lerp3(cols[g], (255, 255, 255), 0.68)
        tp.rect(x - e, 92 - e, x + 45 + e, 150 + e, fill=c, outline=TINTA if on else P.lerp3(cols[g], (0, 0, 0), 0.25), w=6 if on else 3, r=9)
        tp.text(x + 22.5, 122, str(i + 1), "arialblack", 32 if fuerte else 25, WHITE if fuerte else cols[g])
    for g, (a, b, s) in enumerate(((34, 184, "3"), (191, 341, "3"), (348, 446, "2"))):
        tp.line([(a, 164), (a, 172), (b, 172), (b, 164)], 4, cols[g])
    p = 1 if n in (0, 1, 2, 6, 7) else -1
    g = 10 * math.sin(t * math.pi)
    P.monigote(tp, 104 + g * 0.3, 352, 1.18, (40, 42, 54), pelo=(24, 20, 20), brazos=(100, 74), pant=(40, 42, 54))
    P.monigote(tp, 148 + g * 0.3, 352, 1.12, (206, 40, 56), pelo=(70, 36, 24), brazos=(74, 104), pant=(206, 40, 56))
    b = 8 * abs(math.sin(t * math.pi * 2))
    P.monigote(tp, 312, 352 - b, 1.18, (255, 180, 40), pelo=(30, 22, 20), piel=(196, 140, 100), brazos=(60 + 30 * p, 60 - 30 * p), boca=0.4, pant=(60, 80, 140))
    P.monigote(tp, 384, 352 - b, 1.12, (150, 80, 210), pelo=(60, 34, 24), piel=(150, 100, 70), brazos=(60 - 30 * p, 60 + 30 * p), boca=0.4, pant=(40, 44, 60))


SPEC = P.spec(
    344, "verde", "milonga", ['EL TANGO Y EL', 'REGGAETÓN SON', 'PRIMOS'], 'Conta', 'mismo', '¡EL MISMO!',
    fondos=[(None, 143), ('Conta', 92), ('Son primos', 128)],
    poses=[(None, 'señala'), ('mismo', 'susto'), ('Conta', 'explica'), ('Esta en', 'explica'), ('Son primos', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Conta', 'Tres', 'CONTÁ HASTA 8:', 'EL 1, EL 4 Y EL 7'), ('Tres', 'Son primos', '3 + 3 + 2', 'EN TODOS LADOS'), ('Son primos', 'Te animas', 'PRIMOS', 'LEJANOS')],
    preg=('Te animas', '¿Te animás a', 'rasguearlo?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
