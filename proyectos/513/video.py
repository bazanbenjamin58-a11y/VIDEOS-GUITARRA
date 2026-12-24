"""513 Se quedó sin canciones e inventó un himno."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=513, nombre='Se quedó sin canciones e inventó un himno', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 68),
           texto='¡Se quedó sin canciones frente a una multitud, e improvisó un himno! Richie Havens abrió Woodstock porque los demás músicos no podían llegar: la ruta estaba tapada de autos. Le pedían que siguiera, y siguiera. Cuando ya no tenía más temas, repitió una sola palabra: ¡Freedom, libertad! ¿Qué habrías cantado vos?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x", dur=0.35)
    B = (52, 30, 18)
    P.tit(tp, w, "¡FREEDOM!" if k > 0.5 else "¡SEGUÍ TOCANDO!", AC, m=43)
    tp.rect(28, 82, 452, 362, fill=(255, 222, 170))
    tp.circle(396, 118, 24, fill=(255, 190, 90))
    tp.poly([(28, 264)] + [(28 + i * 10.6, 200 + 14 * math.sin(i * 0.36 + 2.2)) for i in range(41)] + [(452, 264)], fill=(166, 190, 110))
    for f in range(3):
        for i in range(17):
            x = 42 + i * 25 + (12 if f % 2 else 0)
            y = 222 + f * 15 + 2.5 * math.sin(t * 6 + i + f)
            if x < 446:
                tp.circle(x, y, 8, fill=((206, 90, 70), (90, 130, 180), (240, 190, 90), (120, 90, 140))[(i * 3 + f) % 4])
                tp.circle(x, y - 6, 4.5, fill=((236, 190, 150), (180, 120, 84))[(i + f) % 2])
    tp.rect(28, 326, 452, 362, fill=(150, 96, 58))
    for i in range(7):
        tp.line([(40 + i * 64, 328), (32 + i * 66, 360)], 3, (120, 74, 44))
    # Richie Havens sentado
    x, y = 150, 336
    v_ = 11 if k > 0.5 else 8
    tp.rect(x - 30, y - 60, x + 30, y - 50, fill=(120, 70, 40), outline=B, w=4)
    for d in (-1, 1):
        tp.line([(x + d * 22, y - 50), (x + d * 28, y + 8)], 7, B)
    pi = 6 * abs(math.sin(t * v_ * 0.5))
    for d, px in ((-1, -34), (1, 40)):
        tp.line([(x + d * 12, y - 62), (x + px, y - 46), (x + px + d * 2, y - 4 - (pi if d > 0 else 0))], 22, B)
        tp.line([(x + d * 12, y - 62), (x + px, y - 46), (x + px + d * 2, y - 6 - (pi if d > 0 else 0))], 14, (236, 226, 204))
        tp.poly([(x + px - 10, y - 8 - (pi if d > 0 else 0)), (x + px + 16, y - 8 - (pi if d > 0 else 0)), (x + px + 18, y + 4 - (pi if d > 0 else 0)), (x + px - 10, y + 4 - (pi if d > 0 else 0))], fill=(120, 76, 46), outline=B, w=3)
    tp.poly(P.suave([(x - 40, y - 58), (x - 38, y - 128), (x - 16, y - 146), (x + 16, y - 146), (x + 38, y - 128), (x + 42, y - 58)]), fill=(240, 130, 40), outline=B, w=5)
    q = 3 * math.sin(t * v_ * 0.5)
    tp.circle(x + q, y - 170, 27, fill=(134, 86, 58), outline=B, w=4)
    tp.poly(P.suave([(x - 28 + q, y - 168), (x - 24 + q, y - 196), (x + q, y - 204), (x + 24 + q, y - 196), (x + 28 + q, y - 168), (x + 14 + q, y - 182), (x - 14 + q, y - 182)]), fill=(34, 26, 26))
    tp.poly(P.suave([(x - 25 + q, y - 166), (x - 20 + q, y - 140), (x + q, y - 128), (x + 20 + q, y - 140), (x + 25 + q, y - 166), (x + 10 + q, y - 160), (x - 10 + q, y - 160)]), fill=(34, 26, 26))
    bo = 3 + (6 if k > 0.5 else 3) * abs(math.sin(t * 6))
    tp.ellipse(x - 7 + q, y - 154 - bo * 0.5, x + 7 + q, y - 154 + bo * 0.8, fill=(170, 60, 60))
    for d in (-1, 1):
        tp.line([(x + d * 10 - 5 + q, y - 172), (x + d * 10 + 5 + q, y - 172)], 3, B)
    guitar(tp, x + 4, y - 92, 0.36, 68, "acustica")
    a = 13 * math.sin(t * v_ * 1.6)
    tp.line([(x - 34, y - 122), (x - 58, y - 92), (x - 14, y - 84 + a)], 21, B)
    tp.line([(x - 34, y - 122), (x - 58, y - 92), (x - 16, y - 84 + a)], 13, (240, 130, 40))
    tp.circle(x - 10, y - 84 + a, 9, fill=(134, 86, 58), outline=B, w=3)
    # la lista de temas se termina
    if k <= 0.5:
        g = P.giro(346, 212, 1, 5 + 1.5 * math.sin(t * 2))
        tp.poly([g(-74, -104), g(74, -104), g(74, 112), g(-74, 112)], fill=(255, 252, 240), outline=B, w=5)
        tp.text(*g(0, -80), "TEMAS", "arialblack", 26, AC)
        c = 6 * max(0, min(1, (t - 2.0) / max(0.5, TT["x"] - 3.4))) if TT else (t * 1.6) % 7
        for i in range(6):
            yy = -48 + i * 28
            tp.line([g(-54, yy), g(30 + 20 * ((i * 7) % 3) / 2, yy)], 7, (190, 176, 160))
            if c > i:
                z = min(1, c - i)
                tp.line([g(-62, yy + 5), g(-62 + 124 * z, yy + 5 - 10 * z)], 6, (214, 50, 50))
    else:
        z = 1 + 0.07 * math.sin(t * 12)
        P.rayos(tp, 340, 190, 92, 108, 16, AC, t, 6)
        tp.poly(P.suave([(340 - 92 * z, 190), (340 - 66 * z, 190 - 52 * z), (340, 190 - 64 * z), (340 + 66 * z, 190 - 52 * z), (340 + 92 * z, 190), (340 + 66 * z, 190 + 52 * z), (340, 190 + 64 * z), (340 - 66 * z, 190 + 52 * z)]), fill=WHITE, outline=B, w=5)
        tp.text(340, 178, "LIBERTAD,", "arialblack", 23, AC)
        tp.text(340, 210, "LIBERTAD…", "arialblack", 23, AC)


SPEC = P.spec(
    513, "naranja", "rock", ['SE QUEDÓ SIN', 'CANCIONES E', 'INVENTÓ UN HIMNO'], 'Richie', 'canciones', '¡SIN TEMAS!',
    fondos=[(None, 110), ('ruta', 106), ('Freedom', 84)],
    poses=[(None, 'señala'), ('canciones', 'susto'), ('Richie', 'explica'), ('ruta', 'explica'), ('Freedom', 'festeja'), ('habrias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Richie', 'Le pedian', 'RICHIE HAVENS', 'ABRIÓ WOODSTOCK'), ('Le pedian', 'repitio', 'NO LLEGABA NADIE:', '¡SEGUÍ TOCANDO!'), ('repitio', 'habrias', 'IMPROVISÓ', 'FREEDOM')],
    preg=('habrias', '¿Qué habrías', 'cantado vos?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Freedom'})
