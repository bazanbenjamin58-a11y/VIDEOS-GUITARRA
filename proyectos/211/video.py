"""211 El plástico de la guitarra flamenca."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=211, nombre='El plástico de la guitarra flamenca', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 56),
           texto='¿Por qué la guitarra flamenca lleva un plástico en la tapa? ¡Porque también se golpea! Se llama golpeador. En el flamenco, los dedos marcan el ritmo sobre la madera. Sin esa lámina, las uñas la gastarían. Muchas veces es transparente, y casi no se ve. ¿Vos golpeás la tuya?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL GOLPEADOR", AC)
    c = (236, 184, 110)
    tp.poly([(240 + 172 * math.cos(math.radians(q)), min(362, 320 + 172 * math.sin(math.radians(q)))) for q in range(0, 360, 4)], fill=c, outline=TINTA, w=6)
    tp.rect(196, 78, 284, 230, fill=(70, 38, 24))
    tp.circle(240, 238, 50, fill=(40, 22, 14), outline=(180, 60, 50), w=8)
    brillo = 0.5 + 0.5 * math.sin(t * 2)
    for s in (-1, 1):
        tp.poly([(240 + s * 60, 220), (240 + s * 128, 235), (240 + s * 134, 330), (240 + s * 40, 340), (240 + s * 58, 280)], fill=P.lerp3((250, 226, 176), (255, 244, 214), brillo), outline=(190, 140, 80), w=4)
    for i in range(6):
        x = 210 + i * 12
        tp.line([(x, 78), (x, 358)], 2, (250, 246, 230))
    u = (t * 2.6) % 1
    d = 26 * abs(math.sin(math.pi * u))
    x, y = 352, 300 - d
    if u < 0.25 or u > 0.9:
        P.rayos(tp, 340, 300, 24, 44, 8, (210, 45, 45), t, 6)
    for j in range(3):
        tp.line([(x + 60 + j * 8, y - 70 + j * 10), (x + 4 - j * 14, y - 10 + j * 4)], 17, (236, 188, 150))
    tp.text(88, 128, "TOC", "arialblack", 34, AC)
    tp.text(112, 172, "TOC", "arialblack", 26, AC)


SPEC = P.spec(
    211, "rojo", "folk", ['¿POR QUÉ LLEVA', 'UN PLÁSTICO', 'EN LA TAPA?'], 'llama', 'golpea', '¡SE GOLPEA!',
    fondos=[(None, 156), ('llama', 93), ('lamina', 80)],
    poses=[(None, 'señala'), ('golpea', 'festeja'), ('llama', 'explica'), ('ritmo', 'festeja'), ('lamina', 'explica'), ('golpeas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llama', 'lamina', 'SE LLAMA', 'GOLPEADOR'), ('lamina', 'transparente', 'CUIDA LA MADERA', 'DE LAS UÑAS'), ('transparente', 'golpeas', 'SUELE SER', 'TRANSPARENTE')],
    preg=('golpeas', '¿Vos golpeás', 'la tuya?'),
    lado='der', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
