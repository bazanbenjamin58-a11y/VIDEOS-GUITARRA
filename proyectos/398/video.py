"""398 Cincuenta años sin hacer un solo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=398, nombre='Cincuenta años sin hacer un solo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 68),
           texto='¡Cincuenta años en la misma banda, y casi nunca hizo un solo! Freddie Green tocaba la guitarra con Count Basie. Nada de lucirse: cuatro golpes por compás, parejos como un reloj. Por eso lo llamaban Míster Ritmo. ¿Vos sos más de ritmo o de solos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL RELOJ DE LA BANDA", AC, m=36)
    B = (24, 18, 14)
    k = int(t * 2.5) % 4
    f = (t * 2.5) % 1
    cx, cy = 142, 200
    tp.rect(cx - 11, cy - 116, cx + 11, cy - 92, fill=(214, 160, 60), r=4)
    tp.circle(cx, cy, 100, fill=(214, 160, 60))
    tp.circle(cx, cy, 88, fill=(252, 246, 230))
    for i in range(12):
        a = i * math.pi / 6
        tp.line([(cx + 78 * math.cos(a), cy + 78 * math.sin(a)), (cx + 84 * math.cos(a), cy + 84 * math.sin(a))], 4, (150, 130, 100))
    for i in range(4):
        a = math.radians(-90 + i * 90)
        x, y = cx + 57 * math.cos(a), cy + 57 * math.sin(a)
        if i == k:
            tp.circle(x, y, 20 + 5 * (1 - f), fill=(224, 70, 44))
        tp.text(x, y, str(i + 1), "arialblack", 27, WHITE if i == k else B)
    a = math.radians(-90 + 90 * (k - 1 + smooth(min(1, f * 5))))
    tp.line([(cx - 12 * math.cos(a), cy - 12 * math.sin(a)), (cx + 36 * math.cos(a), cy + 36 * math.sin(a))], 7, B)
    tp.circle(cx, cy, 9, fill=(224, 70, 44))
    guitar(tp, 346, 244, 0.35, 12, "acustica")
    y = 214 + 62 * min(1, f * 3)
    if f < 0.6:
        for j in range(3):
            tp.arc(338, 232, 48 + j * 13 + 20 * f, 150, 210, 4, P.lerp3(AC, (32, 27, 20), f / 0.6))
        P.pua(tp, 316, y, 0.42, (255, 246, 226), ang=100)
    for i in range(4):
        x = 84 + i * 104
        on = i == k
        c = AC if on else (104, 92, 70)
        g = 13 if on else 9
        tp.line([(x - 13, 354), (x + 13, 322)], g, c)
        tp.circle(x + 34, 340, 4, fill=(104, 92, 70)) if i < 3 else None


SPEC = P.spec(
    398, "oro", "blues", ['50 AÑOS TOCANDO', 'Y CASI NUNCA', 'HIZO UN SOLO'], 'Freddie', 'nunca', '¿NUNCA?',
    fondos=[(None, 91), ('Nada', 146), ('Por eso', 130)],
    poses=[(None, 'señala'), ('nunca', 'susto'), ('Freddie', 'explica'), ('Nada', 'explica'), ('Por eso', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Freddie', 'Nada', 'FREDDIE GREEN,', 'CON COUNT BASIE'), ('Nada', 'Por eso', '4 GOLPES POR COMPÁS', 'COMO UN RELOJ'), ('Por eso', 'Vos', 'LE DECÍAN', 'MÍSTER RITMO')],
    preg=('Vos', '¿Sos de ritmo', 'o de solos?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
