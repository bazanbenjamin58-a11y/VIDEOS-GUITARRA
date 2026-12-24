"""554 El número uno sin un solo instrumento."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=554, nombre='El número uno sin un solo instrumento', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 68),
           texto="¡Este número uno no tiene ni un solo instrumento! El bajo, la percusión, los silbidos, todo es la voz y el cuerpo de Bobby McFerrin, grabado muchas veces. En mil novecientos ochenta y ocho, Don't Worry, Be Happy le sacó el primer puesto a Guns N' Roses. ¿Te sale silbarla?")


def dibujo(tp, w, h, t, ki):
    B = (20, 48, 40)
    k = P.fase(t, TT, ("y", "y"), 3.4) and 1
    P.tit(tp, w, "¡Nº 1 DEL RANKING!" if k else "TODO CON LA BOCA", AC, m=38)
    if not k:
        n = 1 + sum(t > TT[c] - 0.05 for c in ("b", "s", "d")) if TT else 4
        tp.rect(28, 82, 452, 360, fill=(226, 246, 226))
        cols = ((250, 176, 90), (110, 190, 230), (240, 130, 140), (150, 200, 100))
        for i, nm in enumerate(("BAJO", "PERCUSIÓN", "SILBIDO", "CORO")):
            x0, y0 = 36 + (i % 2) * 208, 90 + (i // 2) * 135
            on = i < n
            tp.rect(x0, y0, x0 + 200, y0 + 127, fill=cols[i] if on else (206, 224, 208), outline=B, w=4, r=12)
            tp.rect(x0 + 10, y0 + 96, x0 + 190, y0 + 119, fill=WHITE if on else (226, 238, 228), r=8)
            tp.text(x0 + 100, y0 + 107, nm if on else "…", "arialblack", 17, B)
            if on:
                m = abs(math.sin(t * (4, 8, 5, 3.4)[i] + i))
                cx, cy = x0 + 74, y0 + 50 + (3 * m if i == 0 else 0)
                tp.circle(cx, cy, 37, fill=(112, 72, 50), outline=B, w=4)
                for j in range(9):
                    an = math.pi + j * math.pi / 8
                    tp.circle(cx + 35 * math.cos(an), cy - 4 + 34 * math.sin(an), 10, fill=(38, 28, 28))
                for d in (-1, 1):
                    tp.circle(cx + d * 13, cy - 4, 4, fill=WHITE)
                    tp.circle(cx + d * 13, cy - 4, 2.6, fill=B)
                if i == 2:
                    tp.circle(cx, cy + 17, 5, fill=(60, 20, 24), outline=(170, 90, 80), w=3)
                    P.notas(tp, t, x0 + 118, x0 + 188, y0 + 12, y0 + 84, 3, B, 0.75)
                else:
                    tp.ellipse(cx - 12, cy + 16 - 9 * m, cx + 12, cy + 16 + 9 * m + 2, fill=(70, 20, 26), outline=B, w=2.5)
                    for j in range(5):
                        h = 8 + 34 * abs(math.sin(t * (3.4, 9, 5, 4)[i] + j * 1.1))
                        tp.rect(x0 + 124 + j * 13, y0 + 50 - h / 2, x0 + 132 + j * 13, y0 + 50 + h / 2, fill=B, r=3)
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 236, 170))
        P.rayos(tp, 155, 196, 70, 104, 16, (255, 206, 90), t * 0.4, 12)
        u = smooth(min(1, (t - TT["y"]) / 0.7)) if TT else 1
        for x, y, col, nm in ((76, 176 + 0, (240, 196, 70), "1"), (246, 232, (196, 206, 214), "2")):
            tp.rect(x, y + 46, x + 158, 360, fill=col, outline=B, w=5)
            tp.text(x + 79, y + 92, nm, "arialblack", 58, B)
        b = 5 * abs(math.sin(t * 5))
        x, y = 325 - 170 * u, 232 - 56 * u + 46 - 60 * math.sin(math.pi * u) - b * (u >= 1)
        P.figura(tp, x, y, 0.72, (250, 246, 236), pelo=(38, 28, 28), piel=(112, 72, 50), brazos=(140, 140) if u >= 1 else (40, 40), boca=0.7, falda=None, largo=False, pant=(60, 110, 160), borde=B)
        x2, y2 = 155 + 170 * u, 222 + 56 * u
        P.pua(tp, x2, y2 - 40, 1.0 if False else 0.9, (206, 62, 58), B, 8 * math.sin(t * 6))
        tp.text(x2, y2 - 46, "ROCK", "arialblack", 15, WHITE)
        tp.rect(236, 92, 444, 156, fill=WHITE, outline=B, w=4, r=12)
        tp.text(340, 112, "INSTRUMENTOS", "arialblack", 18, B)
        tp.text(340, 138, "USADOS: 0", "arialblack", 21, (200, 60, 40))


SPEC = P.spec(
    554, "verde", "reggae", ['LLEGÓ AL Nº 1', 'SIN UN SOLO', 'INSTRUMENTO'], 'El bajo', 'instrumento', '¿¡NINGUNO!?',
    fondos=[(None, 92), ('McFerrin', 87), ('primer puesto', 105)],
    poses=[(None, 'señala'), ('instrumento', 'susto'), ('El bajo', 'explica'), ('McFerrin', 'explica'), ('primer puesto', 'festeja'), ('Te sale', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El bajo', 'ochenta', 'TODO ES SU VOZ', 'Y SU CUERPO'), ('ochenta', 'sacó', 'BOBBY McFERRIN,', 'AÑO 1988'), ('sacó', 'Te sale', 'LE GANÓ A', "GUNS N' ROSES")],
    preg=('Te sale', '¿Te sale', 'silbarla?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'percusion', 's': 'silbidos', 'd': 'cuerpo', 'y': 'primer puesto'})
