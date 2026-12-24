"""518 El paso de baile que tiene patente."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=518, nombre='El paso de baile que tiene patente', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 68),
           texto='¡Este paso de baile tiene patente! Michael Jackson se inclinaba hacia adelante y no se caía. ¿El truco? El zapato tenía una ranura en el taco, y se enganchaba en una clavija que salía del piso. Lo patentó en mil novecientos noventa y tres. ¡Así que no lo pruebes en tu casa! ¿Vos lo sabías?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x", dur=0.7)
    OS = (30, 58, 46)
    P.tit(tp, w, "¡45 GRADOS!" if k > 0.5 else "MIRÁ EL TACO", COLOR, m=44)
    # el piso
    tp.line([(40, 330), (440, 330)], 6, TIZA)
    for i in range(11):
        tp.line([(54 + i * 37, 332), (42 + i * 37, 346)], 3, (150, 176, 160))
    # el bailarín, con pivote en los pies
    an = 44 * k
    f = P.giro(92, 328, 1.0, an)
    if k > 0.3:
        tp.line([(92, 328), (92, 118)], 3, (150, 176, 160))
        tp.arc(92, 328, 150, -90, -90 + an, 4, COLOR)
    for d in (-1, 1):
        tp.line([f(d * 8, -8), f(d * 7, -84)], 15, TIZA)
        tp.line([f(d * 8, -10), f(d * 7, -84)], 9, (60, 66, 84))
        tp.line([f(d * 8, -8), f(d * 8, -17)], 10, WHITE)
        tp.poly([f(d * 8 - 9, 0), f(d * 8 - 9, -10), f(d * 8 + 6, -10), f(d * 8 + 19, 0)], fill=(20, 22, 30), outline=TIZA, w=2)
    tp.poly(P.suave([f(-20, -148), f(20, -148), f(17, -80), f(-17, -80)]), fill=(240, 240, 236), outline=OS, w=4)
    tp.line([f(0, -146), f(0, -84)], 3, OS)
    for d in (-1, 1):
        tp.line([f(d * 20, -140), f(d * 27, -112), f(d * 24, -86)], 13, OS)
        tp.line([f(d * 20, -140), f(d * 27, -112), f(d * 24, -87)], 8, (240, 240, 236))
        tp.circle(*f(d * 24, -83), 6, fill=(214, 160, 118))
    tp.circle(*f(0, -166), 18, fill=(214, 160, 118), outline=OS, w=3)
    for d in (3, 11):
        tp.circle(*f(d, -166), 2.4, fill=OS)
    tp.poly(P.suave([f(-19, -160), f(-20, -178), f(-4, -184), f(-8, -164), f(-14, -150)]), fill=(24, 20, 24))
    tp.poly([f(-32, -176), f(32, -176), f(32, -181), f(-32, -181)], fill=(240, 240, 236), outline=OS, w=2)
    tp.poly(P.suave([f(-18, -181), f(-16, -200), f(0, -196), f(16, -200), f(18, -181)]), fill=(240, 240, 236), outline=OS, w=3)
    tp.line([f(-18, -183), f(18, -183)], 5, (30, 30, 36))
    # lupa con el taco
    cx, cy, r = 328, 210, 96
    tp.line([(cx - 62, cy + 74), (cx - 96, cy + 112)], 17, COLOR)
    tp.circle(cx, cy, r, fill=(44, 78, 64), outline=COLOR, w=8)
    pis = cy + 46
    tp.poly([(cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a)) for a in [math.asin(46 / (r - 6)) + i * (math.pi - 2 * math.asin(46 / (r - 6))) / 20 for i in range(21)]], fill=(120, 92, 66))
    en = k
    cl = 26 * (0.45 + 0.55 * en)
    zx = 26 * (1 - en)
    # clavija del piso
    tp.rect(cx - 45, pis - cl, cx - 33, pis + 4, fill=(230, 230, 236), outline=OS, w=2)
    tp.circle(cx - 39, pis - cl, 11, fill=(230, 230, 236), outline=OS, w=3)
    # zapato
    tp.poly(P.suave([(cx - 66 + zx, pis - 30), (cx - 64 + zx, pis - 84), (cx - 20 + zx, pis - 88), (cx - 6 + zx, pis - 58), (cx + 36 + zx * 0.7, pis - 42), (cx + 62 + zx * 0.4, pis - 22), (cx + 60 + zx * 0.4, pis - 8), (cx - 4 + zx, pis - 12), (cx - 12 + zx, pis - 28)]), fill=(26, 28, 36), outline=TIZA, w=4)
    tp.poly([(cx - 66 + zx, pis - 30), (cx - 50 + zx, pis - 30), (cx - 50 + zx, pis - 2), (cx - 66 + zx, pis - 2)], fill=(26, 28, 36), outline=TIZA, w=3)
    tp.poly([(cx - 28 + zx, pis - 30), (cx - 12 + zx, pis - 30), (cx - 12 + zx, pis - 2), (cx - 28 + zx, pis - 2)], fill=(26, 28, 36), outline=TIZA, w=3)
    tp.rect(cx - 64 + zx, pis - 89, cx - 22 + zx, pis - 78, fill=WHITE, outline=OS, w=2)
    if k >= 0.5:
        P.rayos(tp, cx - 39, pis - 22, 22, 32, 9, COLOR, t, 4)
    tp.text(cx, cy - 74, "RANURA" if k < 0.5 else "¡CLIC!", "arialblack", 19, TIZA)


SPEC = P.spec(
    518, "pizarra", "pop", ['ESTE PASO DE', 'BAILE TIENE', 'PATENTE'], 'truco', 'patente', '¡PATENTADO!',
    fondos=[(None, 91), ('truco', 99), ('casa', 120)],
    poses=[(None, 'señala'), ('patente', 'susto'), ('truco', 'explica'), ('clavija', 'explica'), ('Lo patento', 'festeja'), ('sabias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('truco', 'clavija', 'UNA RANURA', 'EN EL TACO'), ('clavija', 'Lo patento', 'SE ENGANCHA EN UNA', 'CLAVIJA DEL PISO'), ('Lo patento', 'sabias', 'PATENTE 5.255.452,', 'AÑO 1993')],
    preg=('sabias', '¿Vos lo', 'sabías?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'enganchaba'})
