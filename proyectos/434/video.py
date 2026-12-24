"""434 La canción de la bandera es de una ópera."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=434, nombre='La canción de la bandera es de una ópera', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 64),
           texto='¡La canción que cantabas en la escuela salió de una ópera! Aurora se estrenó en el Teatro Colón en mil novecientos ocho… ¡y en italiano! La parte de la bandera gustó tanto que pidieron repetirla. En mil novecientos cuarenta y cinco la pasaron al español. ¿Te la acordás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ALTA EN EL CIELO", AC, m=39)
    B = (30, 40, 70)
    u = P.paso(t, TT, "x", dur=0.4)
    ce, bl = (120, 190, 236), (252, 252, 254)
    if u < 0.5:
        tp.rect(28, 80, 452, 362, fill=(120, 34, 44))
        tp.rect(86, 80, 394, 300, fill=(255, 220, 150))
        P.rayos(tp, 240, 190, 56, 100, 16, (255, 236, 190), t * 0.4, 12)
        for d in (0, 1):
            for i in range(5):
                x = 36 + i * 14 if d == 0 else 444 - i * 14
                tp.line([(x, 80), (x + (6 if d == 0 else -6) * math.sin(t * 1.6 + i * 0.6), 304)], 15, (200, 44, 54) if i % 2 else (164, 30, 44))
        for i in range(8):
            x = 54 + i * 53
            tp.poly(P.suave([(x - 27, 80), (x + 27, 80), (x + 18, 100), (x, 108), (x - 18, 100)]), fill=(214, 160, 60), outline=B, w=2)
        tp.rect(28, 298, 452, 318, fill=(176, 116, 60), outline=B, w=4)
        for i in range(9):
            x = 52 + i * 47
            tp.circle(x, 340, 13, fill=(70, 40, 44))
            tp.rect(x - 19, 350, x + 19, 362, fill=(70, 40, 44), r=5)
        m = 5 * math.sin(t * 3)
        P.monigote(tp, 240, 300, 1.36, (50, 70, 130), pelo=(70, 46, 34), brazos=(112 + m, 150 + m), boca=0.75 + 0.25 * math.sin(t * 7), pant=(240, 236, 226))
        for d in (-1, 1):
            tp.circle(240 + d * 30, 196, 8, fill=(255, 206, 70), outline=B, w=3)
        tp.rect(140, 262, 340, 290, fill=(255, 250, 238), outline=B, w=4, r=8)
        tp.text(240, 276, "«ALTA PEL CIELO…»", "arialblack", 17, B)
        P.notas(tp, t, 300, 386, 200, 126, 3, (190, 40, 60), 0.75)
    else:
        tp.rect(28, 80, 452, 362, fill=(150, 210, 246))
        for x, y, s in ((90, 128, 1), (330, 108, 0.8), (410, 170, 0.7)):
            xx = 60 + (x + t * 12) % 360
            for a, b, r in ((-20, 4, 13), (0, 0, 18), (20, 4, 13)):
                tp.circle(xx + a * s, y + b * s, r * s, fill=bl)
        tp.rect(28, 316, 452, 362, fill=(150, 200, 120))
        tp.rect(262, 236, 446, 330, fill=(250, 236, 210), outline=B, w=5)
        tp.poly([(252, 238), (354, 196), (456 - 4, 238)], fill=(206, 90, 60), outline=B, w=5)
        tp.text(354, 222, "ESCUELA", "arialblack", 14, bl)
        tp.rect(338, 282, 370, 330, fill=(120, 76, 50), outline=B, w=4)
        for x in (280, 392):
            tp.rect(x, 256, x + 36, 284, fill=(150, 210, 246), outline=B, w=4)
        tp.line([(196, 330), (196, 92)], 8, (200, 208, 220))
        tp.circle(196, 90, 8, fill=(255, 206, 70), outline=B, w=2)
        F = lambda dy: [(200 + i * 9, 100 + dy + 7 * math.sin(i * 0.6 - t * 7) * min(1, i / 4)) for i in range(15)]
        for k in range(3):
            tp.poly(F(k * 25) + F(k * 25 + 25)[::-1], fill=(ce, bl, ce)[k])
        tp.line(F(0), 3, (70, 130, 190))
        tp.line(F(75), 3, (70, 130, 190))
        x, y = F(37)[7]
        tp.circle(x, y, 8, fill=(255, 206, 70), outline=(200, 140, 30), w=2)
        for i in range(4):
            x = 56 + i * 40
            P.monigote(tp, x, 354 - 3 * abs(math.sin(t * 4 + i)), 0.72, (250, 250, 252), pelo=((60, 40, 32), (150, 90, 40), (30, 26, 30), (110, 60, 40))[i], boca=0.8 * abs(math.sin(t * 6 + i)), pant=(250, 250, 252))
        P.notas(tp, t, 60, 170, 250, 110, 3, (30, 90, 200), 0.75)


SPEC = P.spec(
    434, "azul", "vals", ['LA CANTABAS EN', 'LA ESCUELA… ¡Y', 'ES DE UNA ÓPERA!'], 'Aurora', 'opera', '¡UNA ÓPERA!',
    fondos=[(None, 91), ('bandera', 138), ('cuarenta', 115)],
    poses=[(None, 'señala'), ('opera', 'susto'), ('Aurora', 'explica'), ('bandera', 'festeja'), ('cuarenta', 'explica'), ('Te la', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Aurora', 'bandera', 'TEATRO COLÓN, 1908:', 'EN ITALIANO'), ('bandera', 'cuarenta', 'EL PÚBLICO PIDIÓ', 'REPETIRLA'), ('cuarenta', 'Te la', 'EN 1945, POR FIN,', 'EN ESPAÑOL')],
    preg=('Te la', '¿Te la', 'acordás?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'cuarenta y cinco'})
