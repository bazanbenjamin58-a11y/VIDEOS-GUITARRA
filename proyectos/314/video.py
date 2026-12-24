"""314 El tambor que se escucha a cinco kilómetros."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=314, nombre='El tambor que se escucha a cinco kilómetros', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 64),
           texto='¿Por qué se llama bombo legüero? ¡Porque dicen que se escucha a una legua: cinco kilómetros! Se hace con un tronco ahuecado, y con cuero que todavía tiene pelo. Por eso suena tan grave y tan profundo. Sumale una guitarra, ¡y ya tenés una peña! ¿Tocaste alguna vez con bombo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BOMBO LEGÜERO", AC, m=38)
    c = (t * 2.2) % 1
    g = max(0, 1 - c * 5)
    cx, cy = 150, 214
    for k in range(4):
        u = (t * 0.55 + k / 4) % 1
        r = 92 + 230 * u
        a = [math.radians(q) for q in range(-24, 25, 4)]
        tp.line([(cx + r * math.cos(q), cy + r * 0.62 * math.sin(q)) for q in a], 8, P.lerp3(AC, CARD, 0.15 + 0.85 * u))
    tp.rect(cx - 78, cy - 58, cx + 78, cy + 74, fill=(150, 96, 54), outline=TINTA, w=5, r=10)
    for i in range(7):
        x = cx - 70 + i * 23.4
        tp.line([(x, cy - 44), (x + 11.7, cy + 60), (x + 23.4 if i < 6 else x, cy - 44)], 4, (240, 224, 190))
    tp.rect(cx - 86, cy + 56, cx + 86, cy + 78, fill=(112, 66, 34), outline=TINTA, w=4, r=8)
    tp.ellipse(cx - 86, cy - 84 + 3 * g, cx + 86, cy - 32 + 3 * g, fill=(112, 66, 34), outline=TINTA, w=5)
    tp.ellipse(cx - 72, cy - 78 + 4 * g, cx + 72, cy - 40 + 4 * g, fill=(222, 196, 156), outline=TINTA, w=3)
    for i in range(12):
        q = i * math.pi / 6
        tp.line([(cx + 58 * math.cos(q), cy - 59 + 14 * math.sin(q)), (cx + 74 * math.cos(q), cy - 59 + 21 * math.sin(q))], 4, (160, 112, 74))
    b = 30 * math.sin(math.pi * c)
    tp.line([(cx + 92, cy - 96 - b), (cx + 24, cy - 64 - b * 0.5)], 9, (206, 160, 104))
    tp.circle(cx + 20, cy - 63 - b * 0.5, 15, fill=(236, 226, 206), outline=TINTA, w=4)
    tp.poly([(388, 236), (420, 210), (452, 236)], fill=AC, outline=TINTA, w=4)
    tp.rect(396, 234, 444, 270, fill=(255, 236, 200), outline=TINTA, w=4)
    tp.rect(413, 248, 427, 270, fill=(112, 66, 34))
    tp.line([(110, 322), (430, 322)], 6, TINTA)
    for x in (110, 430):
        tp.line([(x, 308), (x, 336)], 6, TINTA)
    tp.rect(206, 304, 334, 342, fill=CARD)
    tp.text(270, 323, "5 KM", "arialblack", 34, AC)


SPEC = P.spec(
    314, "rojo", "folk", ['ESTE TAMBOR SE', 'ESCUCHA A CINCO', 'KILÓMETROS'], 'Se hace', 'legua', '¡UNA LEGUA!',
    fondos=[(None, 138), ('Por eso', 93), ('Sumale', 110)],
    poses=[(None, 'señala'), ('legua', 'susto'), ('Se hace', 'explica'), ('Por eso', 'explica'), ('Sumale', 'festeja'), ('Tocaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se hace', 'Por eso', 'TRONCO AHUECADO', 'Y CUERO CON PELO'), ('Por eso', 'Sumale', 'SUENA GRAVE', 'Y PROFUNDO'), ('Sumale', 'Tocaste', 'BOMBO + GUITARRA', '= PEÑA')],
    preg=('Tocaste', '¿Tocaste alguna', 'vez con bombo?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
