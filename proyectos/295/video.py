"""295 Las cincuenta afinaciones de Joni Mitchell."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=295, nombre='Las cincuenta afinaciones de Joni Mitchell', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 62),
           texto='¡Usó más de cincuenta afinaciones, porque su mano no podía! De chica, Joni Mitchell tuvo polio, y la mano izquierda le quedó débil. Entonces cambió la afinación de la guitarra, para armar los acordes con menos dedos. ¡Y le salieron unos que nadie había usado! ¿Qué te cuesta a vos?')


def dibujo(tp, w, h, t, ki):
    A = (("MI", "LA", "RE", "SOL", "SI", "MI"), ("RE", "LA", "RE", "SOL", "LA", "RE"), ("RE", "SOL", "RE", "SOL", "SI", "RE"), ("DO", "SOL", "RE", "FA", "DO", "MI"), ("RE", "LA", "RE", "FA#", "LA", "RE"))
    n = int(t / 1.3) % 5
    u = (t % 1.3) / 1.3
    P.tit(tp, w, "AFINACIÓN %d" % (1 + int(t / 1.3) * 7 % 53), AC)
    tp.poly([(150, 92), (330, 92), (350, 118), (326, 300), (300, 362), (180, 362), (154, 300), (130, 118)], fill=(176, 108, 56), outline=TINTA, w=5)
    base = A[(n - 1) % 5]
    for i in range(6):
        izq = i < 3
        y = (274, 206, 138)[i] if izq else (138, 206, 274)[i - 3]
        s = -1 if izq else 1
        x = 240 + s * 58
        cambia = A[n][i] != base[i] and t > 1.3
        g = (1 - smooth(min(1, u * 2.2))) * 180 if cambia else 0
        tp.line([(240 + s * (12 + 9 * abs(i - 2.5)), 362), (x, y)], 3, (244, 232, 200))
        tp.circle(x, y, 9, fill=(214, 218, 226), outline=TINTA, w=3)
        tp.line([(240 + s * 86, y), (240 + s * 122, y)], 7, TINTA)
        f = P.giro(240 + s * 134, y, 1, g)
        tp.poly([f(-15, -22), f(15, -22), f(20, 0), f(15, 22), f(-15, 22), f(-20, 0)], fill=COLOR if cambia else (236, 236, 240), outline=TINTA, w=4)
        tp.text(240 + s * 192, y, A[n][i] if not cambia or u > 0.2 else "?", "arialblack", 32 if len(A[n][i]) < 3 else 25, AC if cambia else TINTA)


SPEC = P.spec(
    295, "verde", "folk", ['USÓ MÁS DE 50', 'AFINACIONES POR', 'SU MANO'], 'chica', 'podia', '¡NO PODÍA!',
    fondos=[(None, 93), ('chica', 101), ('salieron', 121)],
    poses=[(None, 'señala'), ('podia', 'susto'), ('chica', 'explica'), ('Entonces', 'explica'), ('salieron', 'festeja'), ('Que te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('chica', 'Entonces', 'POLIO A LOS 10:', 'UNA MANO DÉBIL'), ('Entonces', 'salieron', 'CAMBIÓ LA AFINACIÓN,', 'NO LAS GANAS'), ('salieron', 'Que te', 'ACORDES QUE', 'NADIE USABA')],
    preg=('Que te', '¿Qué te', 'cuesta a vos?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
