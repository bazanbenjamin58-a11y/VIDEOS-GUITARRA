"""491 El tema que empieza en código morse."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=491, nombre='El tema que empieza en código morse', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡Este tema de rock empieza en código morse! Es YYZ, de la banda canadiense Rush. Esas tres letras son el código del aeropuerto de Toronto, su ciudad. Raya, punto, raya, raya… ¡ese es el ritmo del comienzo! Cada vez que lo oían, ya estaban en casa. ¿Qué dirías vos en morse?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL RITMO DE UN CÓDIGO", COLOR, m=34)
    B = (20, 12, 36)
    tp.rect(34, 82, 446, 360, fill=(34, 24, 62))
    # torre y avión
    tp.poly([(66, 240), (78, 166), (96, 166), (108, 240)], fill=(150, 150, 176), outline=B, w=4)
    tp.poly([(56, 168), (118, 168), (108, 140), (66, 140)], fill=(110, 200, 240), outline=B, w=4)
    tp.rect(62, 132, 112, 142, fill=(200, 60, 80), outline=B, w=3)
    cod = "-.-- -.-- --.."
    pasos = []
    for ch in cod:
        pasos += [(3, 1), (1, 0)] if ch == "-" else [(1, 1), (1, 0)] if ch == "." else [(2, 0)]
    tot = sum(a for a, _ in pasos) + 6
    pos = (t * 7.5) % tot
    ac, on, idx = 0, 0, -1
    for i, (a, b) in enumerate(pasos):
        if ac <= pos < ac + a:
            on, idx = b, i
        ac += a
    if on:
        for r in (18, 32, 46):
            tp.arc(87, 132, r * 0.8, 208, 332, 5, COLOR)
    tp.circle(87, 126, 7, fill=(255, 120, 130) if on else (120, 60, 80), outline=B, w=2)
    u = (t * 0.13) % 1
    ax, ay = 470 - 300 * u, 122 + 62 * u
    if ax < 408:
        f = P.giro(ax, ay, 0.8, -10)
        tp.poly(P.suave([f(-52, 0), f(-34, -13), f(38, -12), f(52, -4), f(40, 8), f(-34, 11)]), fill=(240, 242, 250), outline=B, w=4)
        tp.poly([f(28, -10), f(50, -36), f(58, -36), f(46, -6)], fill=(200, 60, 80), outline=B, w=3)
        tp.poly([f(-8, 2), f(26, 30), f(38, 30), f(14, 0)], fill=(200, 206, 224), outline=B, w=3)
        for k in range(5):
            tp.circle(*f(-28 + k * 13, -3), 3, fill=(80, 120, 190))
    # letras con sus rayas y puntos
    x = 52
    i = 0
    pi = 0
    for li, (l, m_) in enumerate((("Y", "-.--"), ("Y", "-.--"), ("Z", "--.."))):
        cx = 104 + li * 136
        act = False
        xs = cx - 58
        for ch in m_:
            enc = on and pi == idx
            act = act or enc
            an = 27 if ch == "-" else 11
            tp.rect(xs, 316, xs + an, 330, fill=COLOR if enc else (110, 96, 150), r=6)
            xs += an + 7
            pi += 2
        pi += 1
        tp.rect(cx - 40, 246, cx + 40, 306, fill=(74, 54, 124) if act else (48, 36, 84), outline=COLOR if act else (110, 96, 150), w=4, r=10)
        tp.text(cx, 276, l, "arialblack", 46 + (5 if act else 0), WHITE if act else (190, 180, 214))
    tp.line([(44 + q * 8, 347 + (9 * math.sin(q * 1.9 + t * 40) if on else 0)) for q in range(50)], 4, COLOR)


SPEC = P.spec(
    491, "violeta", "rock", ['ESTE TEMA', 'EMPIEZA EN', 'CÓDIGO MORSE'], 'YYZ', 'morse', '¡BIP, BIIIP!',
    fondos=[(None, 97), ('aeropuerto', 109), ('ritmo', 87)],
    poses=[(None, 'señala'), ('morse', 'susto'), ('YYZ', 'explica'), ('aeropuerto', 'explica'), ('ritmo', 'festeja'), ('dirias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('YYZ', 'aeropuerto', 'YYZ, DE RUSH,', 'AÑO 1981'), ('aeropuerto', 'Raya', 'EL CÓDIGO DEL', 'AEROPUERTO DE TORONTO'), ('Raya', 'dirias', 'EL MORSE ES', 'EL RITMO')],
    preg=('dirias', '¿Qué dirías', 'vos en morse?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
