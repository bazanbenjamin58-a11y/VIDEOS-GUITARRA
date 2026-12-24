"""549 El arpa del hombre que más sufrió."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=549, nombre='El arpa del hombre que más sufrió', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 76),
           texto='¡Hasta Job, el que más sufrió en la Biblia, tenía su arpa! Perdió a sus hijos, su salud y sus bienes. Y dijo una frase que duele: mi arpa se cambió por luto, y mi flauta, por la voz de los que lloran. A veces, la música también llora. ¿Qué canción te acompañó en un mal momento?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.6) and 1
    B = (20, 28, 58)
    P.tit(tp, w, "SU ARPA LLORA" if k else "JOB LO PERDIÓ TODO", AC, m=42)
    s = math.sin(t * 1.8)
    if not k:
        tp.rect(28, 82, 452, 360, fill=(244, 214, 176))
        tp.circle(396, 128, 26, fill=(255, 238, 196))
        tp.poly([(28, 262)] + [(28 + i * 10.6, 236 - 16 * math.sin(i * 0.18)) for i in range(41)] + [(452, 262)], fill=(222, 180, 132))
        tp.rect(28, 258, 452, 360, fill=(206, 160, 112))
        P.figura(tp, 124, 350 + 1.5 * s, 1.12, (120, 132, 156), pelo=(120, 116, 116), piel=(222, 170, 130), brazos=(30, 26), codos=(-60, -52), falda="larga", largo=False, faja=(88, 96, 120), barba=(170, 166, 164), boca=-1, borde=B, ojos=t % 3.1 > 0.16)
        P.lira(tp, 220, 306, 0.9, (190, 122, 56), B, 16)
        cosas = [TT[q] for q in ("a", "b", "c")] if TT else [0.3, 0.9, 1.5]
        for i, (x, y) in enumerate(((306, 164), (404, 212), (330, 300))):
            u = (t % 2.6 if not TT else t) - cosas[i]
            if i == 0:
                for d, z, c_ in ((-22, 0.32, (214, 100, 80)), (22, 0.32, (90, 140, 190)), (0, 0.26, (240, 190, 90))):
                    P.figura(tp, x + d, y + 36, z, c_, pelo=(70, 44, 32), piel=(236, 190, 150), falda="corta", largo=False, borde=B)
            elif i == 1:
                P.corazon(tp, x, y, 34, (226, 70, 84))
                tp.line([(x - 26, y), (x - 10, y), (x - 3, y - 15), (x + 5, y + 13), (x + 11, y), (x + 26, y)], 4, WHITE)
            else:
                for d in (0, 1):
                    a, b = x - 24 + d * 56, y + d * 12
                    for q in (-9, 9):
                        tp.line([(a + q, b + 8), (a + q, b + 24)], 5, B)
                    for dx, dy in ((-12, 0), (-4, -8), (6, -8), (13, 0), (4, 6), (-5, 6)):
                        tp.circle(a + dx, b + dy, 10, fill=(250, 248, 240))
                    tp.ellipse(a + 14, b - 13, a + 32, b + 4, fill=(70, 62, 66))
            if u > 0:
                z = 40 * min(1, u / 0.18)
                for d in (-1, 1):
                    tp.line([(x - z, y - d * z), (x + z, y + d * z)], 13, (210, 40, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(58, 78, 130))
        for i in range(22):
            tp.circle(40 + (i * 97) % 402, 94 + (i * 41) % 116, 1.6 + (i % 3) * 0.7, fill=(214, 224, 250))
        tp.circle(392, 126, 25, fill=(246, 240, 214))
        tp.circle(402, 119, 21, fill=(58, 78, 130))
        tp.rect(28, 306, 452, 360, fill=(40, 56, 100))
        tp.ellipse(56, 318, 272, 350, fill=(96, 146, 214))
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            tp.ellipse(164 - 96 * u, 334 - 13 * u, 164 + 96 * u, 334 + 13 * u, outline=(170, 206, 246), w=3)
        P.lira(tp, 164, 208, 2.0, (206, 138, 62), B, -4 + 2 * s, t, (240, 244, 255))
        for i in range(9):
            u = (t * 0.62 + i * 0.37) % 1
            x, y = 126 + (i * 31) % 80, 236 + 94 * u * u
            tp.poly([(x, y - 14), (x + 6, y - 2), (x + 4, y + 5), (x, y + 7), (x - 4, y + 5), (x - 6, y - 2)], fill=(150, 200, 255), outline=B, w=2)
        P.figura(tp, 352, 354 + 2 * s, 1.14, (120, 132, 156), pelo=(120, 116, 116), piel=(222, 170, 130), brazos=(22, 24), codos=(-58, 4), falda="larga", largo=False, faja=(88, 96, 120), barba=(170, 166, 164), boca=-1, borde=B, ojos=False)
        for d in (-1, 1):
            u = (t * 0.5 + (d > 0) * 0.5) % 1
            tp.circle(352 + d * 11, 164 + 34 * u, 4.4 * (1 - u * 0.4), fill=(150, 200, 255), outline=B, w=1.5)


SPEC = P.spec(
    549, "azul", "lofi", ['HASTA JOB', 'EN SU DOLOR', 'TENÍA UN ARPA'], 'Perdio', 'arpa', '¿UN ARPA?',
    fondos=[(None, 94), ('frase', 122), ('A veces', 159)],
    poses=[(None, 'señala'), ('arpa', 'susto'), ('Perdio', 'explica'), ('frase', 'explica'), ('A veces', 'explica'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Perdio', 'frase', 'PERDIÓ HIJOS,', 'SALUD Y BIENES'), ('frase', 'A veces', 'JOB 30:31:', 'MI ARPA ES LUTO'), ('A veces', 'Que cancion', 'LA MÚSICA TAMBIÉN', 'SABE LLORAR')],
    preg=('Que cancion', '¿Qué canción te', 'acompañó a vos?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'frase', 'a': 'hijos', 'b': 'salud', 'c': 'bienes'})
