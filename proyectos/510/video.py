"""510 El camión de basura que toca Beethoven."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=510, nombre='El camión de basura que toca Beethoven', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡En Taiwán, si suena Beethoven, sacá la basura! Los camiones pasan con Para Elisa a todo volumen, o con La plegaria de una virgen. Nadie deja la bolsa en la vereda: escuchan la música, salen corriendo y la tiran ellos mismos. ¿Por qué esos temas? Hay varias versiones, y ninguna segura. ¿Vos cuál le pondrías?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.4)
    B = (52, 32, 18)
    P.tit(tp, w, "¡AHÍ VIENE!" if c < 0.5 else "¡CORRÉ, CORRÉ!", AC, m=44)
    tp.rect(28, 82, 452, 362, fill=(255, 224, 180))
    for i, (x, h, col) in enumerate(((36, 120, (240, 190, 150)), (110, 158, (226, 170, 140)), (190, 104, (244, 200, 160)), (268, 146, (230, 176, 144)), (352, 116, (242, 194, 154)))):
        tp.rect(x, 292 - h - 20, x + 72, 292, fill=col)
        for a in range(2):
            for b in range(3):
                tp.rect(x + 13 + a * 28, 292 - h - 6 + b * 34, x + 31 + a * 28, 292 - h + 14 + b * 34, fill=(255, 240, 190) if (i + a + b) % 3 else (190, 140, 120))
    tp.rect(28, 290, 452, 362, fill=(120, 112, 118))
    for i in range(6):
        x = 40 + (i * 84 - (t * 60) % 84)
        if 30 < x < 408:
            tp.rect(x, 338, x + 42, 344, fill=(250, 240, 200))
    # camión amarillo
    b = 2 * math.sin(t * 16)
    x, y = 250, 206 + b
    tp.rect(x - 62, y - 62, x + 100, y + 92, fill=(255, 200, 50), outline=B, w=5, r=10)
    for i in range(4):
        tp.line([(x - 40 + i * 32, y - 54), (x - 40 + i * 32, y + 84)], 4, (226, 160, 30))
    tp.poly([(x + 100, y - 24), (x + 148, y - 24), (x + 176, y + 24), (x + 178, y + 92), (x + 100, y + 92)], fill=(255, 200, 50), outline=B, w=5)
    tp.poly([(x + 112, y - 14), (x + 142, y - 14), (x + 160, y + 22), (x + 112, y + 22)], fill=(180, 226, 250), outline=B, w=4)
    tp.circle(x + 130, y + 8, 10, fill=(240, 202, 166), outline=B, w=3)
    tp.rect(x - 78, y - 30, x - 58, y + 88, fill=(90, 90, 100), outline=B, w=5, r=4)
    for wx in (x - 22, x + 130):
        tp.circle(wx, y + 96 - b, 27, fill=(50, 46, 52), outline=B, w=5)
        tp.circle(wx, y + 96 - b, 11, fill=(210, 210, 218))
        a = t * 5
        tp.line([(wx - 9 * math.cos(a), y + 96 - b - 9 * math.sin(a)), (wx + 9 * math.cos(a), y + 96 - b + 9 * math.sin(a))], 3, B)
    # parlante arriba
    tp.poly([(x + 28, y - 66), (x + 46, y - 66), (x + 78, y - 98), (x + 78, y - 48 + 4), (x + 46, y - 62)], fill=(90, 90, 100), outline=B, w=4)
    for r in (18, 32, 46):
        tp.arc(x + 78, y - 72, r + 5 * ((t * 3) % 1), -42, 42, 5, AC)
    P.notas(tp, t, 340, 430, 176, 100, 4, AC, 0.85)
    # la gente con bolsas
    for i, (ro, pe, v_) in enumerate((((90, 140, 220), (40, 30, 28), 0.0), ((210, 90, 130), (80, 50, 30), 0.5))):
        if c > 0.5:
            u = (t * 0.55 + v_) % 1
            px = 42 + 128 * min(1, u / 0.7)
        else:
            u = 0
            px = 62 + i * 52
        if c > 0.5 and u > 0.94:
            continue
        P.monigote(tp, px, 352 - (5 * abs(math.sin(t * 12 + i)) if c > 0.5 else 0), 0.86, ro, pelo=pe, brazos=(20, 78 if c > 0.5 else 24), boca=0.6 if c > 0.5 else 0, pant=(70, 70, 90))
        if u < 0.72:
            bx, by = (px + 37, 300) if c > 0.5 else (px + 21, 326)
        else:
            z = (u - 0.72) / 0.22
            bx, by = px + 37 + 24 * min(1, z), 300 - 52 * math.sin(math.pi * min(1, z) * 0.62)
        tp.poly(P.suave([(bx - 4, by - 17), (bx + 4, by - 17), (bx + 15, by + 4), (bx + 9, by + 16), (bx - 9, by + 16), (bx - 15, by + 4)]), fill=(70, 150, 90), outline=B, w=3)
        tp.line([(bx - 6, by - 20), (bx + 6, by - 20)], 4, B)


SPEC = P.spec(
    510, "naranja", "pop", ['SI SUENA', 'BEETHOVEN, SACÁ', 'LA BASURA'], 'camiones', 'basura', '¡CORRÉ!',
    fondos=[(None, 119), ('vereda', 147), ('versiones', 119)],
    poses=[(None, 'señala'), ('basura', 'susto'), ('camiones', 'explica'), ('vereda', 'explica'), ('corriendo', 'festeja'), ('pondrias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('camiones', 'Nadie', 'SUENA PARA ELISA,', 'A TODO VOLUMEN'), ('Nadie', 'temas', 'CADA UNO TIRA', 'SU BOLSA'), ('temas', 'pondrias', 'NADIE SABE BIEN', 'POR QUÉ ESOS')],
    preg=('pondrias', '¿Vos cuál', 'le pondrías?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'salen corriendo'})
