"""479 El disco de mil canciones de 30 segundos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=479, nombre='El disco de mil canciones de 30 segundos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 66),
           texto='¡Una banda sacó un disco con mil canciones, y todas duran treinta segundos! Los Pocket Gods, de Inglaterra, estaban protestando: en internet, un tema se paga recién cuando lo escuchás treinta segundos, dure lo que dure. ¿Para qué hacerlo más largo? ¿Vos escuchás los temas enteros, o los pasás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡CORTÁ A LOS 30!", AC, m=41)
    B = (18, 26, 16)
    c = (t % 3) / 3
    s = min(30, int(c * 33))
    tp.rect(32, 82, 448, 362, fill=(44, 62, 46))
    P.rayos(tp, 150, 216, 104, 116, 24, (70, 100, 66), t * 0.6, 7)
    x, y = 150, 222
    tp.circle(x, y, 92, fill=(236, 240, 232), outline=B, w=8)
    tp.rect(x - 13, y - 116, x + 13, y - 92, fill=(170, 180, 170), outline=B, w=4, r=4)
    z = P.giro(x, y, 1, 42)
    tp.line([z(0, -92), z(0, -110)], 13, (170, 180, 170))
    if s > 0:
        pts = [(x, y)] + [(x + 74 * math.sin(math.radians(a)), y - 74 * math.cos(math.radians(a))) for a in range(0, int(s * 6) + 1, 6)]
        if len(pts) > 2:
            tp.poly(pts, fill=(170, 230, 90) if s < 30 else (255, 206, 70))
    for i in range(12):
        q = math.radians(i * 30)
        tp.line([(x + 76 * math.sin(q), y - 76 * math.cos(q)), (x + 84 * math.sin(q), y - 84 * math.cos(q))], 5 if i % 3 == 0 else 3, B)
    q = math.radians(min(180, c * 33 * 6))
    tp.line([(x, y), (x + 66 * math.sin(q), y - 66 * math.cos(q))], 6, (220, 60, 50))
    tp.circle(x, y, 9, fill=B)
    tp.rect(x - 34, y + 22, x + 34, y + 58, fill=B, r=7)
    tp.text(x, y + 40, "0:%02d" % s, "arialblack", 23, AC if s < 30 else (255, 214, 90))
    n = 1 + int(t / 3) + int(t * 7) % 3
    tp.rect(264, 98, 440, 346, fill=(24, 34, 26), outline=(120, 170, 90), w=4, r=12)
    base = int(t / 3)
    off = 40 * smooth(min(1, max(0, (c - 0.9) / 0.1)))
    for i in range(7):
        yy = 122 + i * 40 - off
        if yy < 112 or yy > 332:
            continue
        num = 995 + (base + i) % 6 if False else (base * 1 + i + 1)
        act = (i == 0 and c < 0.95) or (i == 1 and c >= 0.95)
        tp.rect(274, yy - 16, 430, yy + 16, fill=(60, 90, 50) if act else (34, 48, 36), r=6)
        tp.text(296, yy, "%d" % (num % 1000 + 0), "arialblack", 16, AC if act else (150, 170, 140))
        tp.line([(318, yy - 5), (318 + 38 + (num * 17) % 26, yy - 5)], 5, WHITE if act else (130, 146, 124))
        if act:
            tp.line([(318, yy + 7), (384, yy + 7)], 4, (30, 44, 30))
            tp.line([(318, yy + 7), (318 + 66 * min(1, c / 0.92), yy + 7)], 4, AC)
        tp.text(408, yy, "0:30", "arialblack", 14, (255, 214, 90) if act else (150, 170, 140))
    if s >= 30:
        for k in range(3):
            u = min(1, (c - 0.91) / 0.09)
            tp.circle(x + 40 + 34 * k, y - 104 + 12 * abs(k - 1) - 10 * math.sin(u * math.pi), 13, fill=(255, 206, 70), outline=B, w=3)
            tp.text(x + 40 + 34 * k, y - 104 + 12 * abs(k - 1) - 10 * math.sin(u * math.pi), "$", "arialblack", 16, B)


SPEC = P.spec(
    479, "lima", "rock", ['GRABARON 1.000', 'CANCIONES DE', '30 SEGUNDOS'], 'Pocket', 'mil', '¡MIL TEMAS!',
    fondos=[(None, 99), ('internet', 119), ('largo', 87)],
    poses=[(None, 'señala'), ('mil', 'susto'), ('Pocket', 'explica'), ('internet', 'explica'), ('largo', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Pocket', 'internet', 'THE POCKET GODS,', 'AÑO 2022'), ('internet', 'Para que', 'A LOS 30 SEGUNDOS,', 'SE PAGA'), ('Para que', 'Vos', '¿PARA QUÉ HACERLO', 'MÁS LARGO?')],
    preg=('Vos', '¿Enteros o', 'los pasás?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
