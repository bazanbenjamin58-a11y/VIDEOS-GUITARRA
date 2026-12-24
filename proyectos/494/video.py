"""494 El cantante que maneja el avión de la gira."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=494, nombre='El cantante que maneja el avión de la gira', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡El cantante de la banda es el que maneja el avión! Es Bruce Dickinson, de Iron Maiden, y es piloto comercial. En dos mil ocho llevó a todo el grupo, con instrumentos y escenario, en un Boeing pintado con el nombre de la banda. ¡Volaba de día y cantaba de noche! ¿Te subirías?')


def dibujo(tp, w, h, t, ki):
    B = (24, 34, 64)
    n = P.paso(t, TT, "x", dur=0.5)
    P.tit(tp, w, "DE NOCHE, CANTA" if n > 0.5 else "DE DÍA, PILOTO", AC, m=42)
    cie = P.lerp3((150, 208, 246), (44, 40, 92), n)
    tp.rect(34, 82, 446, 360, fill=cie)
    if n > 0.4:
        for i in range(16):
            tp.circle(48 + (i * 71) % 386, 94 + (i * 43) % 90, 1.6 + 1.4 * (0.5 + 0.5 * math.sin(t * 4 + i)), fill=(250, 244, 210))
    for i, (y, s) in enumerate(((128, 1), (206, 0.7), (322, 1.2))):
        x = 470 - ((t * (70 + 30 * i) + i * 170) % 500)
        for a, r in ((-24, 13), (0, 19), (24, 13)):
            if 52 < x + a * s < 428:
                tp.circle(x + a * s, y, r * s, fill=P.lerp3(WHITE, (96, 90, 150), n))
    f = P.giro(236, 224 + 7 * math.sin(t * 2.2), 1, -6 + 2 * math.sin(t * 1.7))
    # ala de atrás, cuerpo, cola, ala de adelante
    tp.poly([f(8, -20), f(66, -74), f(84, -74), f(56, -18)], fill=(170, 180, 204), outline=B, w=4)
    tp.poly([f(-134, -14), f(-176, -78), f(-146, -78), f(-92, -24)], fill=(206, 50, 54), outline=B, w=5)
    tp.poly(P.suave([f(-150, -8), f(-120, -28), f(20, -32), f(120, -30), f(160, -14), f(176, 6), f(150, 24), f(20, 30), f(-90, 26)]), fill=(250, 250, 252), outline=B, w=5)
    tp.poly([f(-140, -4), f(168, 2), f(166, 12), f(-126, 10)], fill=(206, 50, 54))
    tp.poly([f(-20, 8), f(-86, 74), f(-60, 76), f(44, 12)], fill=(200, 208, 226), outline=B, w=5)
    tp.ellipse(f(-34, 44)[0] - 24, f(-34, 44)[1] - 12, f(-34, 44)[0] + 24, f(-34, 44)[1] + 12, fill=(120, 130, 160), outline=B, w=4)
    for i in range(8):
        tp.circle(*f(-92 + i * 22, -13), 6, fill=(255, 224, 130) if n > 0.5 else (110, 160, 220), outline=B, w=2)
    # cabina con el piloto
    tp.poly(P.suave([f(108, -29), f(140, -26), f(160, -12), f(136, -4), f(108, -6)]), fill=(150, 214, 246), outline=B, w=4)
    px, py = f(128, -20)
    tp.circle(px, py, 13, fill=(240, 200, 166), outline=B, w=3)
    if n > 0.5:
        tp.poly(P.suave([(px - 14, py + 6), (px - 15, py - 8), (px, py - 17), (px + 13, py - 8), (px + 4, py - 8), (px - 8, py - 6)]), fill=(140, 90, 50))
    else:
        tp.poly([(px - 14, py - 6), (px - 13, py - 16), (px + 11, py - 16), (px + 13, py - 6)], fill=(30, 44, 90), outline=B, w=2)
        tp.line([(px - 2, py - 5), (px + 18, py - 4)], 4, (20, 26, 50))
    if n > 0.5:
        P.notas(tp, t, 300, 430, 150, 96, 4, (255, 214, 90), 0.8)
        g = P.giro(92, 322, 0.9, 20 + 6 * math.sin(t * 5))
        tp.line([g(0, 0), g(0, 46)], 9, B)
        tp.circle(*g(0, -8), 17, fill=(190, 196, 210), outline=B, w=4)
        for s in (-1, 1):
            tp.line([g(-10, -8 + s * 6), g(10, -8 + s * 6)], 2, B)
    else:
        for i in range(3):
            x = 60 + i * 34
            tp.line([(x, 326), (x + 20, 326)], 5, WHITE)


SPEC = P.spec(
    494, "azul", "rock", ['EL CANTANTE', 'MANEJA EL AVIÓN', 'DE LA GIRA'], 'Dickinson', 'maneja', '¡ABRÓCHENSE!',
    fondos=[(None, 109), ('llevo', 106), ('Volaba', 103)],
    poses=[(None, 'señala'), ('maneja', 'susto'), ('Dickinson', 'explica'), ('llevo', 'explica'), ('Volaba', 'festeja'), ('subirias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Dickinson', 'llevo', 'BRUCE DICKINSON,', 'PILOTO COMERCIAL'), ('llevo', 'Volaba', 'ED FORCE ONE:', 'EL BOEING DE LA BANDA'), ('Volaba', 'subirias', 'DE DÍA PILOTO,', 'DE NOCHE CANTANTE')],
    preg=('subirias', '¿Te subirías', 'a ese avión?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'cantaba'})
