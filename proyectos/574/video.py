"""574 La primera rocola se escuchaba por un tubo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=574, nombre='La primera rocola se escuchaba por un tubo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 70),
           texto='¡La primera rocola se escuchaba por un tubo en la oreja! En mil ochocientos ochenta y nueve, Louis Glass puso en un bar de San Francisco un fonógrafo de Edison que andaba con monedas. Tenía cuatro tubos: para escuchar, cada uno ponía la suya. ¡Y había un solo tema por día! ¿Qué canción pondrías vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "c"), 2.6) and 1
    B = (34, 24, 16)
    P.tit(tp, w, "¡CADA UNO LA SUYA!" if k else "¿SE ESCUCHA?", AC, m=36)
    tp.rect(34, 82, 446, 360, fill=(110, 60, 44))
    for i in range(9):
        tp.line([(34 + i * 52, 82), (34 + i * 52, 300)], 3, (92, 48, 36)) if i else None
    tp.rect(34, 312, 446, 360, fill=(70, 42, 34))
    tp.rect(182, 236, 298, 352, fill=(180, 116, 66), outline=B, w=5, r=6)
    tp.rect(196, 270, 284, 340, fill=(150, 92, 52), outline=B, w=3, r=4)
    tp.text(240, 254, "5 CTVS." if False else "MONEDAS", "arialblack", 14, B)
    tp.rect(216, 288, 264, 296, fill=B, r=3)
    tp.rect(196, 208, 284, 236, fill=(206, 150, 84), outline=B, w=4, r=4)
    tp.rect(204, 164, 276, 206, fill=(236, 200, 110), outline=B, w=4, r=7)
    for i in range(9):
        x = 208 + ((i * 7.6 + t * 20) % 64)
        tp.line([(x, 167), (x, 203)], 2, (196, 146, 60))
    tp.line([(276, 186), (292, 186)], 5, B)
    a = t * 5
    tp.line([(292, 186), (292 + 10 * math.cos(a), 186 + 10 * math.sin(a))], 5, B)
    gente = ((78, (90, 130, 190), (70, 50, 40), (60, 44, 40)), (142, (200, 90, 80), (40, 30, 30), None), (338, (110, 160, 110), (120, 80, 50), (90, 60, 44)), (402, (190, 150, 210), (190, 120, 60), None))
    n = 4 if not k else (min(4, 1 + int((t - TT["c"]) / 0.34)) if TT else 1 + int(t * 2) % 4)
    for i, (x, ro, pe, so) in enumerate(gente):
        on = i < n
        b = 3 * math.sin(t * 6 + i) if on else 0
        d = 1 if x < 240 else -1
        hx, hy = x + d * 17 + b * 0.4, 222 + (14 if i in (1, 2) else 0)
        P.figura(tp, x, 354, 0.76 if i in (0, 3) else 0.7, ro, pelo=pe, brazos=(20, 20), boca=0.8 if on else -0.4, falda="larga" if so is None else None, largo=so is None, pant=(60, 56, 70), sombrero=so, gira=b, borde=B)
        pts = [(240 + d * -0 + (hx - 240) * q / 12, 186 - 30 * math.sin(math.pi * q / 12) + (hy - 186) * q / 12) for q in range(13)]
        tp.line(pts, 8, B)
        tp.line(pts, 4, (226, 120, 80) if on else (120, 110, 104))
        tp.circle(hx, hy, 6, fill=(60, 50, 50), outline=B, w=2)
        if on:
            P.notas(tp, t + i, x - 24, x + 24, 126, 176, 1, (255, 224, 120), 0.75)
        if k and i < n:
            u = min(1, ((t - TT["c"] - i * 0.34) / 0.3)) if TT else (t * 2) % 1
            if 0 <= u < 1:
                tp.circle(x + (240 - x) * u, 250 + 40 * u - 60 * math.sin(math.pi * u), 9, fill=(250, 214, 90), outline=B, w=2)
    tp.rect(172, 92, 308, 128, fill=(250, 236, 200), outline=B, w=4, r=8)
    tp.text(240, 110, "%d × 5 CTVS." % n if k else "AÑO 1889", "arialblack", 18, (160, 60, 40))


SPEC = P.spec(
    574, "oro", "blues", ['LA PRIMERA', 'ROCOLA IBA', 'EN LA OREJA'], 'ochocientos', 'tubo', '¡POR UN TUBO!',
    fondos=[(None, 120), ('San Francisco', 130), ('un solo tema', 83)],
    poses=[(None, 'señala'), ('tubo', 'susto'), ('ochocientos', 'explica'), ('cuatro tubos', 'explica'), ('un solo tema', 'festeja'), ('pondrias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('ochocientos', 'cuatro tubos', 'LOUIS GLASS, 1889,', 'SAN FRANCISCO'), ('cuatro tubos', 'un solo tema', '4 TUBOS,', '4 MONEDAS'), ('un solo tema', 'Que cancion', 'UN SOLO TEMA', 'PARA TODOS')],
    preg=('Que cancion', '¿Qué canción', 'pondrías vos?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'cuatro tubos'})
