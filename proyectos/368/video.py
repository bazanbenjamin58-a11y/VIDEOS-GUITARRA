"""368 La canción de una mamá que volvió mil años después."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=368, nombre='La canción de una mamá que volvió mil años después', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 64),
           texto='¡Una canción de la Biblia volvió mil años después! Ana no podía tener hijos. Lloró tanto orando, que creyeron que estaba borracha. Cuando nació Samuel, cantó: Dios levanta del polvo al pobre. Siglos más tarde, María cantó casi lo mismo, esperando a Jesús. ¿Qué canción te pasó tu mamá a vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DE ANA A MARÍA", AC)
    for i, (x, ropa, velo, nom) in enumerate(((112, (190, 110, 70), (226, 180, 130), "ANA"), (368, (90, 130, 200), (200, 220, 246), "MARÍA"))):
        m = 3 * math.sin(t * 2 + i)
        tp.poly(P.suave([(x - 58, 340), (x - 50, 230), (x - 36, 170), (x, 150), (x + 36, 170), (x + 50, 230), (x + 58, 340)]), fill=velo, outline=TINTA, w=4)
        tp.poly([(x - 34, 338), (x - 28, 236), (x + 28, 236), (x + 34, 338)], fill=ropa)
        tp.circle(x + m * 0.3, 206, 31, fill=(236, 190, 154), outline=TINTA, w=3)
        tp.poly([(x - 31, 200), (x - 22, 178), (x, 171), (x + 22, 178), (x + 31, 200), (x + 12, 187), (x - 12, 187)], fill=(90, 54, 34))
        for s in (-1, 1):
            tp.line([(x + s * 11 - 5 + m * 0.3, 206), (x + s * 11 + m * 0.3, 210), (x + s * 11 + 5 + m * 0.3, 206)], 3, TINTA)
        tp.ellipse(x - 6, 218, x + 6, 218 + 5 + 5 * abs(math.sin(t * 5 + i)), fill=(170, 60, 60))
        if i == 0:
            tp.ellipse(x - 30 + m, 262, x + 34 + m, 304, fill=WHITE, outline=TINTA, w=4)
            tp.circle(x - 14 + m, 276, 14, fill=(240, 200, 170), outline=TINTA, w=3)
        else:
            tp.circle(x, 284, 26, fill=(110, 150, 216), outline=TINTA, w=3)
            P.corazon(tp, x, 284, 9 + 2 * math.sin(t * 7), (226, 60, 80))
        tp.text(x, 124, nom, "arialblack", 26, TINTA)
    tp.line([(180 + i * 5, 182 - 44 * math.sin(math.pi * i / 24)) for i in range(25)], 5, (206, 170, 120))
    for j in range(4):
        v = (t * 0.45 + j / 4) % 1
        P.nota(tp, 176 + 122 * v, 186 - 44 * math.sin(math.pi * v), 0.66, AC)
    tp.text(240, 246, "1.000", "arialblack", 34, AC)
    tp.text(240, 280, "AÑOS", "arialblack", 24, TINTA)


SPEC = P.spec(
    368, "lacre", "vals", ['ESTA CANCIÓN', 'VOLVIÓ MIL AÑOS', 'DESPUÉS'], 'Ana', 'despues', '¡MIL AÑOS!',
    fondos=[(None, 164), ('Cuando nacio', 138), ('Siglos', 94)],
    poses=[(None, 'señala'), ('despues', 'susto'), ('Ana', 'explica'), ('Cuando nacio', 'festeja'), ('Siglos', 'explica'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Ana', 'Cuando nacio', 'ANA NO PODÍA', 'TENER HIJOS'), ('Cuando nacio', 'Siglos', '1 SAMUEL 2:', 'CANTÓ POR SU HIJO'), ('Siglos', 'Que cancion', 'LUCAS 1: MARÍA,', 'CASI LO MISMO')],
    preg=('Que cancion', '¿Qué canción te', 'pasó tu mamá?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
