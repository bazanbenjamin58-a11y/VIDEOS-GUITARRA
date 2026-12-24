"""114 Estás apretando de más — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=114, nombre="Estás apretando de más", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 64),
           texto='Estás apretando las cuerdas… ¡demasiado! Hacé esta prueba: apoyá un dedo, tocá la nota y aflojá de a poco hasta que zumbe. Ahí apretá apenitas más: esa es toda la fuerza que necesitás. ¿Vos terminás con la mano cansada?')


def dibujo(tp, w, h, t, ki):
    cx, cy, r = w / 2, 250, 165
    for a0, a1, c in ((180, 225, (240, 190, 50)), (225, 265, VERDE), (265, 360, ROJO)):
        pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 14)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / 14))) for i in range(15)]
        tp.line(pts, 34, c, cap=False)
    a = 330 + 8 * math.sin(t * 9)
    a = lerp(a, 200 + 5 * math.sin(t * 40), smooth(ramp(t, TT["z"] - 1.0, 1.0)))
    a = lerp(a, 245 + 2 * math.sin(t * 5), smooth(ramp(t, TT["f"] - 0.6, 0.6)))
    tp.line([(cx, cy), (cx + 125 * math.cos(math.radians(a)), cy + 125 * math.sin(math.radians(a)))], 12, TINTA)
    tp.circle(cx, cy, 20, fill=TINTA)
    l, c = ("DE MÁS", ROJO) if a > 268 else (("ZUMBA", (170, 115, 0)) if a < 225 else ("¡JUSTO!", AC))
    tp.text(w / 2, 325, l, "arialblack", 52, c)


SPEC = P.spec(
    114, "verde", "pop", ['ESTÁS APRETANDO', 'LAS CUERDAS', '¡DEMASIADO!'], 'prueba', 'demasiado', '¡DE MÁS!',
    fondos=[(None, 141), ('zumbe', 85)],
    poses=[(None, 'señala'), ('demasiado', 'susto'), ('prueba', 'explica'), ('zumbe', 'piensa'), ('fuerza', 'festeja'), ('terminas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('prueba', 'zumbe', 'HACÉ ESTA PRUEBA', 'AFLOJÁ DE A POCO'), ('zumbe', 'fuerza', 'CUANDO ZUMBA', 'APRETÁ APENAS MÁS'), ('fuerza', 'terminas', 'ESA ES TODA', 'LA FUERZA')],
    preg=('terminas', '¿Terminás con', 'la mano cansada?'),
    lado='izq', transicion='circulo', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'z': 'zumbe', 'f': 'fuerza'})
