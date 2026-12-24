"""329 El sonido de Windows se hizo en una Mac."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=329, nombre='El sonido de Windows se hizo en una Mac', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 62),
           texto='¡El sonido de Windows noventa y cinco se hizo en una Mac! Microsoft le pidió al músico Brian Eno algo optimista, futurista y emotivo, ¡de unos tres segundos! Él compuso ochenta y cuatro versiones. Y años después confesó que nunca usó una PC, porque no le gustan. ¿Te acordás cómo sonaba?')


def dibujo(tp, w, h, t, ki):
    c = (t % 4.0) / 4.0
    P.tit(tp, w, "VERSIÓN %d DE 84" % (1 + int(t * 6.5) % 84), AC)
    beige, som = (222, 212, 188), (176, 166, 142)
    tp.rect(108, 86, 372, 292, fill=beige, outline=(12, 14, 20), w=5, r=16)
    tp.rect(130, 104, 350, 260, fill=(70, 160, 226), outline=som, w=6, r=8)
    for j in range(3):
        x = 156 + (j * 86 + t * 16) % 240
        y = 132 + j * 25
        for dx, r in ((-20, 11), (0, 17), (20, 12)):
            if 142 < x + dx < 338:
                tp.circle(x + dx, y, min(r, x + dx - 133, 347 - x - dx), fill=WHITE)
    tp.rect(156, 222, 324, 242, fill=(20, 40, 70), outline=WHITE, w=3, r=6)
    n = int(11 * min(1, c * 1.35))
    for i in range(n):
        tp.rect(161 + i * 14.6, 227, 172 + i * 14.6, 237, fill=(140, 240, 120), r=2)
    tp.circle(346, 276, 6, fill=(120, 240, 120) if math.sin(t * 8) > 0 else (60, 110, 60))
    tp.poly([(196, 292), (284, 292), (300, 318), (180, 318)], fill=som, outline=(12, 14, 20), w=4)
    tp.rect(84, 318, 396, 356, fill=beige, outline=(12, 14, 20), w=5, r=8)
    for i in range(12):
        for k in range(2):
            on = (int(t * 9) * 7 + k * 5) % 12 == i
            tp.rect(98 + i * 24, 325 + k * 14, 117 + i * 24, 335 + k * 14, fill=AC if on else (244, 238, 222), r=2)
    if c > 0.74:
        k = (c - 0.74) / 0.26
        for j in range(3):
            r = 40 + 130 * k - j * 24
            if r > 20:
                for s in (-1, 1):
                    tp.line([(240 + s * (120 + r * 0.5 * math.cos(q)), 184 + r * 0.7 * math.sin(q)) for q in [math.radians(d) for d in range(-40, 41, 10)]], 6, P.lerp3(AC, CARD, k))


SPEC = P.spec(
    329, "cian", "lofi", ['EL SONIDO DE', 'WINDOWS SE HIZO', 'EN UNA MAC'], 'Microsoft', 'Mac', '¡EN UNA MAC!',
    fondos=[(None, 141), ('El compuso', 87), ('Y anos', 119)],
    poses=[(None, 'señala'), ('Mac', 'susto'), ('Microsoft', 'explica'), ('El compuso', 'explica'), ('Y anos', 'festeja'), ('Te acordas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Microsoft', 'El compuso', 'OPTIMISTA, FUTURISTA', 'Y EN 3 SEGUNDOS'), ('El compuso', 'Y anos', 'BRIAN ENO HIZO', '84 VERSIONES'), ('Y anos', 'Te acordas', 'NUNCA USÓ', 'UNA PC')],
    preg=('Te acordas', '¿Te acordás', 'cómo sonaba?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
