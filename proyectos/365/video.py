"""365 Reían y lloraban con la misma canción."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=365, nombre='Reían y lloraban con la misma canción', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 62),
           texto='¡En el mismo recital, la mitad lloraba y la mitad festejaba! Pusieron los cimientos del templo nuevo, y los músicos empezaron a cantar. Los más viejos, que habían visto el primer templo, lloraban fuerte. Los demás gritaban de alegría. ¡Y nadie distinguía un ruido del otro! ¿Qué canción te hace llorar y sonreír?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ESDRAS 3:13", AC)
    P.carita(tp, 128, 170, 68, (130, 176, 230), -1)
    P.carita(tp, 352, 170, 68, (255, 206, 90), 1)
    for s in (-1, 1):
        for j in range(2):
            v = (t * 0.9 + j / 2 + (0.25 if s > 0 else 0)) % 1
            tp.ellipse(128 + s * 24 - 7, 160 + 74 * v, 128 + s * 24 + 7, 180 + 74 * v, fill=(206, 232, 255))
    P.rayos(tp, 352, 170, 78, 92, 12, (255, 206, 90), t, 5)
    tp.text(240, 172, "+", "arialblack", 56, TIZA)
    for i in range(9):
        x = 44 + i * 44
        tp.rect(x, 316, x + 40, 344, fill=(206, 196, 170) if i % 2 else (222, 212, 188), outline=(24, 34, 28), w=3)
    for i in range(8):
        x = 66 + i * 44
        tp.rect(x, 286, x + 40, 314, fill=(222, 212, 188) if i % 2 else (206, 196, 170), outline=(24, 34, 28), w=3)
    pts = [(40 + i * 5, 264 + 11 * math.sin(i * 0.42 - t * 8) * math.sin(i * 0.11 + t)) for i in range(81)]
    n = 40 + int(20 * math.sin(t * 1.5))
    tp.line(pts[:n + 1], 6, (130, 176, 230))
    tp.line(pts[n:], 6, (255, 206, 90))


SPEC = P.spec(
    365, "pizarra", "vals", ['UNOS LLORABAN Y', 'OTROS REÍAN', 'CANTANDO'], 'Pusieron', 'festejaba', '¡A LA VEZ!',
    fondos=[(None, 153), ('Los mas', 150), ('Los demas', 112)],
    poses=[(None, 'señala'), ('festejaba', 'susto'), ('Pusieron', 'explica'), ('Los mas', 'explica'), ('Los demas', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Pusieron', 'Los mas', 'EL TEMPLO NUEVO,', 'EN ESDRAS 3'), ('Los mas', 'Los demas', 'VIERON EL PRIMERO', 'Y LLORABAN'), ('Los demas', 'Que cancion', 'LLANTO Y RISA,', 'TODO JUNTO')],
    preg=('Que cancion', '¿Cuál te hace', 'llorar y sonreír?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
