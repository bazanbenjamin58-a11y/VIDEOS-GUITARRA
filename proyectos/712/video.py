"""712 El tambor que cuenta chistes."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=712, nombre='El tambor que cuenta chistes', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 80),
           texto='¡Hay un tambor que habla, y se entiende lo que dice! Es de los yoruba, en Nigeria. Su idioma es casi una melodía: las mismas sílabas, más graves o más agudas, son otra palabra. El tambor tiene forma de reloj de arena: al apretar las cuerdas, la nota sube. Así imita la voz, y hasta cuenta chistes y refranes. ¿Qué te gustaría que dijera?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "a"), 2.3)
    B = (24, 40, 16)
    P.tit(tp, w, ("CADA TONO, OTRA PALABRA", "¡SUBE LA NOTA!", "¡TIENE CHISTES!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(40, 70, 40))
        n = int(t * 2.2) % 3
        for i, (y, tx, c) in enumerate(((286, "GRAVE", (90, 170, 220)), (226, "MEDIO", (250, 200, 80)), (166, "AGUDO", (250, 120, 90)))):
            x = 104 + i * 136
            tp.rect(x - 58, y, x + 58, 352, fill=c if n == i else (76, 112, 70), outline=B, w=5, r=8)
            tp.text(x, y + 24, tx, "arialblack", 21, B if n == i else (190, 220, 170))
            q = 12 * abs(math.sin(t * 6.9)) if n == i else 0
            tp.circle(x, y - 34 - q, 27, fill=c if n == i else (110, 146, 100), outline=B, w=5)
            tp.text(x, y - 34 - q, "BA", "arialblack", 22, B)
        tp.text(144, 116, "MISMA SÍLABA…", "arialblack", 21, (230, 250, 200))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(70, 90, 40))
        a = 0.5 + 0.5 * math.sin(t * 3.2)
        cx = 186
        g = 1 - 0.42 * a
        tp.poly([(cx - 66, 128), (cx - 20, 226), (cx - 66, 324), (cx + 66, 324), (cx + 20, 226), (cx + 66, 128)], fill=(150, 84, 46), outline=B, w=5)
        for i in range(-5, 6):
            u = i / 5
            tp.line([(cx + 74 * u, 130), (cx + 66 * u * g, 226), (cx + 74 * u, 322)], 4, (250, 226, 170))
        tp.line([(cx - 68 * g, 226), (cx + 68 * g, 226)], 8, (220, 90, 60))
        for y in (124, 328):
            tp.ellipse(cx - 78, y - 18, cx + 78, y + 18, fill=(250, 238, 210), outline=B, w=6)
        for d in (-1, 1):
            x = cx + d * (74 * g + 14)
            tp.poly([(x, 226), (x + d * 24, 206), (x + d * 24, 217), (x + d * 46, 217), (x + d * 46, 235), (x + d * 24, 235), (x + d * 24, 246)], fill=(250, 120, 90), outline=B, w=4)
        tp.rect(372, 120, 386, 330, fill=(40, 56, 24), outline=B, w=4, r=7)
        for i in range(6):
            tp.line([(364, 138 + i * 35), (394, 138 + i * 35)], 3, (170, 200, 110))
        P.nota(tp, 376, 318 - 170 * a, 1.3, (255, 226, 90))
        tp.text(314, 122, "¡IIII!" if a > 0.7 else "", "arialblack", 24, (255, 226, 90))
        tp.text(314, 338, "¡OOOO!" if a < 0.3 else "", "arialblack", 17, (255, 226, 90))
    else:
        tp.rect(34, 82, 446, 360, fill=(230, 160, 80))
        tp.rect(34, 322, 446, 360, fill=(190, 110, 60))
        g = 4 * abs(math.sin(t * 5))
        man = P.figura(tp, 118, 352, 1.04, (60, 130, 200), pelo=(26, 22, 24), piel=(112, 74, 52), brazos=(40, 74 + 9 * math.sin(t * 9)), codos=(-90, 14), boca=0.6, falda="larga", largo=False, faja=(250, 210, 80), borde=B)
        tp.poly([(90, 156), (94, 130), (130, 124), (148, 134), (146, 156), (118, 148)], fill=(250, 210, 80), outline=B, w=4)
        z = P.giro(196, 262, 0.62, 78)
        tp.poly([z(-60, -90), z(-18, 0), z(-60, 90), z(60, 90), z(18, 0), z(60, -90)], fill=(150, 84, 46), outline=B, w=4)
        for i in range(-3, 4):
            tp.line([z(i * 21, -90), z(i * 15, 0), z(i * 21, 90)], 3, (250, 226, 170))
        for y in (-90, 90):
            tp.poly([z(70 * math.cos(j * math.pi / 12), y + 16 * math.sin(j * math.pi / 12)) for j in range(24)], fill=(250, 238, 210), outline=B, w=4)
        a, b = man[1]
        for g_, c_ in ((13, B), (6, (240, 200, 140))):
            tp.line([(a, b), (a + 15, b + 10), (a + 16, b + 26), (a + 4, b + 38)], g_, c_)
        tp.circle(a, b, 9, fill=(112, 74, 52), outline=B, w=4)
        for i, (x, r, p) in enumerate(((318, (210, 70, 90), (112, 74, 52)), (400, (90, 160, 80), (92, 60, 44)))):
            P.figura(tp, x, 354 - g * (1 + i), 0.76, r, pelo=(26, 22, 24), piel=p, brazos=(-36, -36), codos=(-30, -30), boca=1.0, falda="corta" if i == 0 else None, largo=False, ojos=False, gira=0.6 * s, borde=B)
        tp.poly([(238, 200), (262, 168), (278, 176)], fill=WHITE, outline=B, w=4)
        tp.rect(214, 96, 436, 172, fill=WHITE, outline=B, w=5, r=20)
        tp.poly([(246, 184), (262, 164), (274, 168)], fill=WHITE)
        tp.text(325, 134, "¡TUN, TIN, TON!", "arialblack", 21, (200, 70, 60))


SPEC = P.spec(
    712, "lima", "reggae", ['HAY UN TAMBOR', 'QUE HABLA Y', 'SE LE ENTIENDE'], 'Es de los', 'tambor que habla', '¿¡HABLA!?',
    fondos=[(None, 93), ('El tambor tiene', 110), ('Asi imita', 128)],
    poses=[(None, 'señala'), ('tambor que habla', 'susto'), ('Es de los', 'explica'), ('Su idioma', 'explica'), ('El tambor tiene', 'explica'), ('la nota sube', 'festeja'), ('Asi imita', 'festeja'), ('Que te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es de los', 'El tambor tiene', 'IDIOMA YORUBA:', 'CASI UNA MELODÍA'), ('El tambor tiene', 'Asi imita', 'APRETÁS LAS CUERDAS', 'Y LA NOTA SUBE'), ('Asi imita', 'Que te', 'CUENTA CHISTES', 'Y REFRANES')],
    preg=('Que te', '¿Qué te gustaría', 'que dijera?'),
    lado='izq', transicion='persiana', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'El tambor tiene', 'a': 'Así imita'})
