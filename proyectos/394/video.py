"""394 El micrófono hecho en un tocadiscos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=394, nombre='El micrófono hecho en un tocadiscos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 64),
           texto='¡Este pibe arregló su guitarra con un tocadiscos! A Seymour Duncan, un amigo le rompió el micrófono de la Telecaster. Entonces montó la bobina sobre el plato y, al girar, el alambre se fue enrollando. Hoy sus micrófonos suenan en guitarras de todo el mundo. ¿Vos desarmarías la tuya?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BOBINA CASERA", AC)
    B, cobre = (24, 30, 40), (222, 128, 54)
    tp.rect(42, 88, 338, 356, fill=(168, 108, 62), outline=B, w=5, r=14)
    tp.rect(52, 98, 328, 346, outline=(140, 86, 46), w=3, r=10)
    cx, cy = 176, 224
    tp.circle(cx, cy, 108, fill=(40, 42, 56), outline=B, w=4)
    for k in (0.9, 0.78, 0.66):
        tp.circle(cx, cy, 108 * k, outline=(78, 82, 102), w=2)
    q = t * 3.4
    for j in range(8):
        a = q + j * math.pi / 4
        tp.circle(cx + 101 * math.cos(a), cy + 101 * math.sin(a), 3.4, fill=(214, 218, 228))
    f = P.giro(cx, cy, 1, math.degrees(q))
    g = (t * 0.2) % 1

    def E(L, a):
        return [f(math.copysign(L, math.cos(k)) + a * math.cos(k), a * math.sin(k)) for k in [i * math.pi / 12 + 0.01 for i in range(24)]]
    tp.poly([f(-34, -34), f(34, -34), f(34, 34), f(-34, 34)], fill=(214, 172, 116), outline=B, w=3)
    tp.poly(E(44, 26), fill=(26, 28, 38), outline=B, w=3)
    tp.poly(E(44, 10 + 13 * g), fill=cobre)
    for j in range(3):
        tp.line(E(44, 9 + 13 * g * (j + 1) / 3)[:23], 2, P.lerp3(cobre, (120, 60, 20), 0.45))
    tp.poly(E(44, 9), fill=(38, 40, 52))
    for j in range(6):
        tp.circle(*f(-40 + j * 16, 0), 5, fill=(226, 230, 238))
    a = min(range(24), key=lambda i: -(E(44, 10 + 13 * g)[i][0] + 0.4 * E(44, 10 + 13 * g)[i][1]))
    pa = E(44, 10 + 13 * g)[a]
    tp.line([pa, (396, 292)], 3, cobre)
    tp.rect(372, 262, 440, 272, fill=(214, 172, 116), outline=B, w=3, r=3)
    tp.rect(382, 272, 430, 330, fill=cobre, outline=B, w=3)
    for j in range(5):
        tp.line([(384, 280 + j * 11), (428, 276 + j * 11 + 4 * math.sin(t * 8))], 2, (150, 78, 26))
    tp.rect(372, 330, 440, 340, fill=(214, 172, 116), outline=B, w=3, r=3)
    tp.circle(306, 126, 15, fill=(206, 212, 222), outline=B, w=4)
    tp.line([(306, 126), (310, 262), (298, 300)], 9, (206, 212, 222))
    tp.rect(284, 296, 308, 328, fill=(46, 48, 62), outline=B, w=3, r=4)
    tp.rect(356, 92, 450, 240, fill=(255, 250, 236), outline=B, w=4, r=8)
    tp.text(403, 116, "VUELTAS", "arialblack", 16, TINTA)
    tp.text(403, 158, "%d" % (g * 8000 // 10 * 10), "arialblack", 30, AC)
    for j in range(6):
        tp.rect(372 + j * 11, 222 - 26 * abs(math.sin(t * 5 + j)), 379 + j * 11, 224, fill=AC)


SPEC = P.spec(
    394, "turquesa", "blues", ['ARREGLÓ SU', 'GUITARRA CON UN', 'TOCADISCOS'], 'Seymour', 'tocadiscos', '¡TOCADISCOS!',
    fondos=[(None, 83), ('Entonces', 80), ('Hoy', 88)],
    poses=[(None, 'señala'), ('tocadiscos', 'susto'), ('Seymour', 'explica'), ('Entonces', 'explica'), ('Hoy', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Seymour', 'Entonces', 'SEYMOUR DUNCAN:', 'MICRÓFONO ROTO'), ('Entonces', 'Hoy', 'EL PLATO GIRA,', 'EL ALAMBRE SE ENROLLA'), ('Hoy', 'Vos', 'SUS MICRÓFONOS HOY', 'SUENAN EN TODOS LADOS')],
    preg=('Vos', '¿Desarmarías', 'la tuya?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
