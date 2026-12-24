"""456 El color de tu guitarra salió de un auto."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=456, nombre='El color de tu guitarra salió de un auto', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡El color de tu guitarra salió de un auto! En los años cincuenta, Fender usaba pintura de autos, porque aguantaba y era fácil de conseguir. El Fiesta Red era de un Ford Thunderbird, y el Olympic White, de un Cadillac. ¿De qué color es la tuya?')


def dibujo(tp, w, h, t, ki):
    B = (26, 32, 50)
    cols = (("FIESTA RED", (236, 82, 62)), ("LAKE PLACID BLUE", (70, 130, 190)), ("OLYMPIC WHITE", (246, 240, 222)), ("SURF GREEN", (150, 214, 190)))
    k = int(t / 1.5) % 4
    f = (t / 1.5) % 1
    e = smooth(min(1, f / 0.25))
    col = P.lerp3(cols[k - 1][1], cols[k][1], e)
    if TT and t > TT["a"] - 0.1:
        k = 2 if t > TT["b"] - 0.1 else 0
        col = P.lerp3(cols[0][1] if k else cols[3][1], cols[k][1], (t - TT["b" if k else "a"] + 0.1) / 0.3)
    P.tit(tp, w, "MISMA PINTURA", AC, m=41)
    tp.rect(28, 80, 452, 362, fill=(255, 232, 196))
    tp.rect(28, 318, 452, 362, fill=(120, 124, 140))
    s = t * 120
    for i in range(6):
        x = 28 + (i * 88 - s) % 528 - 50
        a, b_ = max(30, x), min(450, x + 44)
        if b_ > a:
            tp.line([(a, 342), (b_, 342)], 5, (240, 226, 150))
    z = P.giro(100, 232, 0.82, 36)
    tp.line([z(0, -40), z(0, -168)], 17, B)
    tp.line([z(0, -40), z(0, -166)], 11, (222, 170, 100))
    for i in range(8):
        tp.line([z(-6, -52 - i * 13), z(6, -52 - i * 13)], 2, (150, 110, 60))
    tp.poly(P.suave([z(-9, -164), z(-10, -184), z(4, -206), z(15, -194), z(8, -166)]), fill=(222, 170, 100), outline=B, w=3)
    cu = P.suave([z(-14, -44), z(-40, -58), z(-50, -40), z(-38, -10), z(-46, 26), z(-34, 56), z(0, 62), z(36, 54), z(48, 24), z(38, -8), z(44, -34), z(30, -46), z(14, -38), z(10, -28), z(-10, -28)])
    tp.poly(cu, fill=col, outline=B, w=5)
    tp.poly(P.suave([z(-14, -30), z(14, -30), z(26, -4), z(30, 26), z(8, 34), z(-24, 14), z(-24, -14)]), fill=(252, 250, 244), outline=(160, 160, 170), w=2)
    for i, y in enumerate((-18, -2, 14)):
        tp.line([z(-13, y + (4 if i == 2 else 0)), z(13, y - (4 if i == 2 else 0))], 9, B)
        tp.line([z(-11, y + (4 if i == 2 else 0)), z(11, y - (4 if i == 2 else 0))], 5, WHITE)
    tp.line([z(-12, 40), z(12, 40)], 9, (190, 196, 210))
    for i in range(4):
        tp.line([z(-6 + i * 4, 38), z(-5 + i * 3.3, -168)], 1.3, (110, 110, 120))
    g = 1 - abs(2 * ((t * 0.7) % 1) - 1)
    tp.line([z(-36 + 8 * g, 44), z(-30 + 8 * g, 30)], 5, WHITE)
    b = 1.6 * math.sin(t * 30)
    y = 300 + b
    tp.poly(P.suave([(176, y + 20), (166, y + 2), (182, y - 14), (230, y - 20), (258, y - 50), (326, y - 52), (352, y - 20), (416, y - 14), (436, y + 2), (432, y + 20)]), fill=col, outline=B, w=5)
    tp.poly([(182, y - 14), (168, y - 26), (222, y - 20)], fill=col, outline=B, w=4)
    tp.poly([(250, y - 22), (268, y - 44), (292, y - 44), (292, y - 22)], fill=(190, 226, 246), outline=B, w=4)
    tp.poly([(301, y - 22), (301, y - 44), (322, y - 44), (340, y - 22)], fill=(190, 226, 246), outline=B, w=4)
    tp.line([(180, y + 6), (430, y + 6)], 4, (230, 234, 242))
    tp.circle(426, y - 2, 8, fill=(255, 244, 180), outline=B, w=3)
    for x in (222, 382):
        tp.circle(x, 322, 24, fill=(40, 42, 54), outline=B, w=3)
        tp.circle(x, 322, 14, fill=(250, 250, 252))
        for j in range(4):
            q = t * 12 + j * math.pi / 2
            tp.line([(x, 322), (x + 12 * math.cos(q), 322 + 12 * math.sin(q))], 3, (170, 176, 190))
    tp.rect(290, 92, 440, 166, fill=WHITE, outline=B, w=4, r=8)
    tp.rect(300, 102, 430, 132, fill=col, outline=B, w=3, r=4)
    n = cols[k][0]
    tp.text(365, 149, n, "arialblack", 17 if len(n) < 12 else 12.5, B)


SPEC = P.spec(
    456, "azul", "rock", ['EL COLOR DE TU', 'GUITARRA SALIÓ', 'DE UN AUTO'], 'cincuenta', 'auto', '¡DE UN AUTO!',
    fondos=[(None, 96), ('Thunderbird', 106), ('Cadillac', 147)],
    poses=[(None, 'señala'), ('auto', 'susto'), ('cincuenta', 'explica'), ('Thunderbird', 'explica'), ('Cadillac', 'festeja'), ('De que color', 'señala')],
    dibujo=dibujo,
    tarjetas=[('cincuenta', 'Fiesta', 'FENDER USABA', 'PINTURA DE AUTOS'), ('Fiesta', 'Olympic', 'FIESTA RED:', 'FORD THUNDERBIRD'), ('Olympic', 'De que color', 'OLYMPIC WHITE:', 'CADILLAC')],
    preg=('De que color', '¿De qué color', 'es la tuya?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'Fiesta', 'b': 'Olympic'})
