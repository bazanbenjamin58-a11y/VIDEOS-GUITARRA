"""676 La canción que se llama Pochoclo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=676, nombre='La canción que se llama Pochoclo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 78),
           texto='¡Esta canción se llama Pochoclo! O Popcorn, en inglés. La compuso Gershon Kingsley en mil novecientos sesenta y nueve, con un sintetizador. ¿Por qué ese nombre? Mezcló pop con corn, que en inglés es maíz, pero también algo cursi. Tres años después, la versión de Hot Butter fue un éxito mundial, ¡y sin cantante! ¿Te la acordás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "h"), 2.3)
    B = (30, 24, 14)
    P.tit(tp, w, ("¡POP, POP, POP!", "¿Y EL NOMBRE?", "¡SALTÓ A TODOS LADOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def palo(x, y, e, i=0):
        for a, b, r in ((-8, 2, 9), (8, 3, 9), (0, -8, 10), (-3, 9, 8), (6, -3, 8)):
            tp.circle(x + a * e, y + b * e, (r + 2.4) * e, fill=B)
        for a, b, r in ((-8, 2, 9), (8, 3, 9), (0, -8, 10), (-3, 9, 8), (6, -3, 8)):
            tp.circle(x + a * e, y + b * e, r * e, fill=(255, 250, 230) if (i + a) % 3 else (255, 240, 190))
        tp.circle(x + 1 * e, y + 3 * e, 3.4 * e, fill=(230, 170, 60))
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(120, 60, 130))
        for i in range(9):
            u = (t * 0.75 + i * 0.37) % 1
            x = 240 + (i - 4) * 42 * (0.35 + 0.65 * u)
            y = 226 - 250 * u * (1 - u) * (0.86 + 0.14 * (i % 3)) - 14
            palo(x, y, 0.95 + 0.3 * (i % 2), i)
        tp.rect(92, 218, 388, 306, fill=(150, 96, 60), outline=B, w=6, r=6)
        tp.rect(104, 228, 376, 296, fill=(40, 40, 52), outline=B, w=3)
        for i in range(6):
            a = t * (0.6 + 0.2 * i) + i
            x = 126 + i * 45
            tp.circle(x, 246, 11, fill=(220, 224, 236), outline=B, w=3)
            tp.line([(x, 246), (x + 9 * math.cos(a), 246 + 9 * math.sin(a))], 3, (220, 60, 50))
        for i, c in enumerate(((255, 90, 90), (90, 210, 255), (255, 210, 90), (120, 230, 140))):
            x0, x1 = 124 + i * 52, 170 + i * 58
            tp.line([(x0 + (x1 - x0) * j / 10, 276 + 18 * math.sin(math.pi * j / 10)) for j in range(11)], 5, c)
            for x in (x0, x1):
                tp.circle(x, 276, 5, fill=c, outline=B, w=2)
        P.teclado(tp, 84, 312, 396, 350, 16, [int(t * 7) % 16], (255, 206, 70), B)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(255, 236, 200))
        P.rayos(tp, 122, 196, 58, 74, 12, (255, 120, 90), t)
        tp.circle(122, 196, 50, fill=(230, 60, 110), outline=B, w=6)
        tp.text(122, 196, "POP", "arialblack", 35, WHITE)
        tp.text(222, 196, "+", "arialblack", 58, B)
        x, y = 336, 200 + 3 * s
        tp.poly(P.suave([(x, y - 92), (x + 28, y - 50), (x + 30, y + 14), (x, y + 62), (x - 30, y + 14), (x - 28, y - 50)]), fill=(255, 206, 60), outline=B, w=5)
        for a in range(7):
            for b in range(3):
                q = 9 if a not in (0, 6) else 5
                if a in (0, 6) and b != 1:
                    continue
                tp.circle(x + (b - 1) * 17, y - 66 + a * 17, 6.4, fill=(255, 230, 120), outline=(214, 160, 40), w=2)
        for d in (-1, 1):
            tp.poly(P.suave([(x + d * 4, y + 66), (x + d * 42, y + 44), (x + d * 54, y - 14), (x + d * 34, y + 6), (x + d * 24, y + 34)]), fill=(110, 180, 80), outline=B, w=5)
        for d in (-1, 1):
            tp.poly([(x, y + 34), (x + d * 25, y + 20), (x + d * 25, y + 48)], fill=(230, 60, 110), outline=B, w=4)
        tp.circle(x, y + 34, 7, fill=(230, 60, 110), outline=B, w=3)
        tp.text(122, 306, "MÚSICA POP", "arialblack", 21, B)
        tp.text(336, 306, "CORN: MAÍZ", "arialblack", 21, B)
        tp.text(336, 336, "…Y CURSI", "arialblack", 21, (210, 40, 90))
        P.corazon(tp, 412, 116 + 3 * s, 14, (230, 60, 110))
        P.corazon(tp, 264, 128 - 3 * s, 11, (230, 60, 110))
    else:
        tp.rect(34, 82, 446, 360, fill=(230, 120, 60))
        for c in ():
            pass
        for i in range(12):
            a = i * math.pi / 6 + t * 0.2
            pts = [(240, 236)] + [(240 + 330 * math.cos(a + d), 236 + 330 * math.sin(a + d)) for d in (0, 0.26)]
            tp.poly([(min(446, max(34, p_)), min(360, max(82, q_))) for p_, q_ in pts], fill=(240, 150, 70))
        P.disco(tp, 122, 200, 70, (255, 206, 70), t, 0.8)
        tp.text(122, 306, "1972", "arialblack", 36, WHITE)
        x, y = 326, 346
        for i in range(8):
            u = (t * 0.7 + i * 0.29) % 1
            palo(x + (i - 3.5) * 24 * (0.5 + 0.7 * u), 232 - 380 * u * (1 - u) * 0.9 - 10, 0.9, i)
        for i in range(7):
            palo(x - 54 + i * 18, 232 - 5 * (i % 2), 1.0, i)
        for i in range(6):
            a0, a1 = -66 + i * 22, -66 + (i + 1) * 22
            tp.poly([(x + a0, 236), (x + a1, 236), (x + a1 * 0.74, y), (x + a0 * 0.74, y)], fill=((220, 50, 50), WHITE)[i % 2], outline=B, w=4)


SPEC = P.spec(
    676, "oro", "pop", ['ESTA CANCIÓN', 'SE LLAMA', '¡POCHOCLO!'], 'O Popcorn', 'pochoclo', '¿¡POCHOCLO!?',
    fondos=[(None, 104), ('Por que ese', 87), ('Tres anos', 120)],
    poses=[(None, 'señala'), ('pochoclo', 'susto'), ('O Popcorn', 'explica'), ('La compuso', 'explica'), ('Por que ese', 'susto'), ('cursi', 'festeja'), ('Tres anos', 'festeja'), ('Te la', 'señala')],
    dibujo=dibujo,
    tarjetas=[('O Popcorn', 'Por que ese', 'G. KINGSLEY,', 'AÑO 1969'), ('Por que ese', 'Tres anos', 'POP + CORN:', 'MAÍZ… Y CURSI'), ('Tres anos', 'Te la', 'HOT BUTTER, 1972:', 'SIN CANTANTE')],
    preg=('Te la', '¿Te la', 'acordás?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'Mezcl', 'h': 'Tres años'})
