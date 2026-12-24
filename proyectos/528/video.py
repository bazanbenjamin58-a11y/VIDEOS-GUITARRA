"""528 Renunció a Eurovisión por el idioma."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=528, nombre='Renunció a Eurovisión por el idioma', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 68),
           texto='¡No lo dejaron cantar en su idioma, y renunció a Eurovisión! En mil novecientos sesenta y ocho, Joan Manuel Serrat iba por España con La, la, la. Quiso cantarla en catalán, y le dijeron que no. A los pocos días lo reemplazó Massiel… ¡y ganó! Fue la primera victoria de España. ¿Vos qué habrías hecho?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("no", "mas"), 1.8)
    B = (50, 28, 34)
    P.tit(tp, w, ("«LA, LA, LA»", "¿EN CATALÁN? ¡NO!", "¡29 PUNTOS!")[k], AC, m=(44, 36, 44)[k])
    tp.rect(40, 84, 446, 352, fill=(252, 226, 214) if k < 2 else (70, 40, 96))
    if k < 2:
        for i in range(4):
            x0 = 84 + i * 108
            tp.poly([(x0 - 8, 84), (x0 + 8, 84), (x0 + 44, 330), (x0 - 44, 330)], fill=(255, 240, 220))
        tp.rect(40, 326, 446, 352, fill=(190, 130, 96), outline=B, w=4)
        x, y = 152, 330
        s = math.sin(t * 5)
        for d in (-1, 1):
            tp.line([(x + d * 13, y - 62), (x + d * 15, y - 6)], 24, B)
            tp.line([(x + d * 13, y - 62), (x + d * 15, y - 8)], 17, (40, 44, 62))
        tp.poly(P.suave([(x - 34, y - 60), (x - 36, y - 122), (x - 14, y - 138), (x + 14, y - 138), (x + 36, y - 122), (x + 34, y - 60)]), fill=(44, 48, 68), outline=B, w=5)
        tp.poly([(x - 12, y - 138), (x + 12, y - 138), (x, y - 112)], fill=WHITE, outline=B, w=3)
        tp.circle(x, y - 162, 27, fill=(238, 194, 158), outline=B, w=4)
        tp.poly(P.suave([(x - 29, y - 146), (x - 33, y - 172), (x - 18, y - 194), (x + 14, y - 196), (x + 32, y - 174), (x + 29, y - 146), (x + 20, y - 172), (x - 6, y - 180), (x - 20, y - 168)]), fill=(74, 48, 34), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 9, y - 160, 3, fill=B)
        if k == 0:
            tp.ellipse(x - 6, y - 150 - 3 * abs(s), x + 6, y - 146 + 4 * abs(s), fill=(150, 40, 50))
        else:
            tp.arc(x, y - 142, 7, 200, 340, 3, B)
        guitar(tp, x + 4, y - 86, 0.37, 68, "acustica")
        tp.line([(x - 32, y - 118), (x - 56, y - 88), (x - 12, y - 80 + (9 * s if k == 0 else 0))], 20, B)
        tp.line([(x - 32, y - 118), (x - 56, y - 88), (x - 14, y - 80 + (9 * s if k == 0 else 0))], 13, (44, 48, 68))
        tp.circle(x - 8, y - 80 + (9 * s if k == 0 else 0), 9, fill=(238, 194, 158), outline=B, w=3)
        # globo
        z = 1 + 0.03 * math.sin(t * 6)
        tp.poly([(252, 196), (222, 214), (274, 214)], fill=WHITE, outline=B, w=4)
        tp.rect(244, 108, 434, 208, fill=WHITE, outline=B, w=5, r=20)
        tp.poly([(254, 202), (228, 212), (272, 202)], fill=WHITE)
        if k == 0:
            tp.text(339, 142, "LA, LA, LA…", "arialblack", 26 * z, AC)
            for i in range(3):
                P.nota(tp, 290 + i * 48, 194 + 3 * math.sin(t * 5 + i), 0.4, B)
        else:
            tp.text(339, 138, "¿EN CATALÁN?", "arialblack", 22, B)
            f = P.giro(339, 176, 1 + 0.05 * math.sin(t * 9), -8)
            tp.poly([f(-52, -22), f(52, -22), f(52, 22), f(-52, 22)], fill=(214, 40, 50), outline=B, w=4)
            tp.text(*f(0, 0), "¡NO!", "arialblack", 30, WHITE)
        for i in range(3):
            tp.rect(262 + i * 62, 240, 300 + i * 62, 326, fill=((214, 80, 80), (250, 200, 80), (90, 150, 200))[i], outline=B, w=4)
            tp.circle(281 + i * 62, 262, 9, fill=B)
            tp.circle(281 + i * 62, 296, 14, fill=B)
            tp.circle(281 + i * 62, 296, 6 + 2 * abs(s), fill=(200, 200, 210))
    else:
        n = int(29 * min(1, (t - TT["mas"]) / max(0.6, TT["gan"] - TT["mas"]))) if TT else int(29 * min(1, (t % 1.8) / 1.2))
        for i in range(4):
            x0 = 84 + i * 108
            tp.poly([(x0 - 8, 84), (x0 + 8, 84), (x0 + 50, 340), (x0 - 50, 340)], fill=(92, 56, 122))
        tp.rect(40, 334, 446, 352, fill=(120, 74, 120), outline=B, w=3)
        tp.rect(226, 108, 434, 262, fill=(26, 22, 40), outline=(240, 200, 90), w=6, r=8)
        for i, (p, v_) in enumerate((("ESPAÑA", n), ("REINO UNIDO", min(28, n + 0)), ("FRANCIA", min(20, n)))):
            y = 138 + i * 44
            tp.text(244, y, p, "arialblack", 18, (255, 226, 130) if i == 0 else WHITE, anchor="lm")
            tp.text(416, y, str(v_), "arialblack", 26 if i == 0 else 21, (255, 226, 130) if i == 0 else WHITE, anchor="rm")
        # Massiel
        x, y = 132, 340
        s = math.sin(t * 6)
        for d in (-1, 1):
            tp.line([(x + d * 11, y - 76), (x + d * 13 + 3 * s, y - 6)], 17, B)
            tp.line([(x + d * 11, y - 76), (x + d * 13 + 3 * s, y - 8)], 10, (238, 194, 158))
            tp.poly([(x + d * 13 - 9 + 3 * s, y - 12), (x + d * 13 + 9 + 3 * s, y - 12), (x + d * 13 + 11 + 3 * s, y), (x + d * 13 - 11 + 3 * s, y)], fill=WHITE, outline=B, w=3)
        tp.poly(P.suave([(x - 22, y - 148), (x + 22, y - 148), (x + 24, y - 108), (x + 42 + 3 * s, y - 66), (x - 42 + 3 * s, y - 66), (x - 24, y - 108)]), fill=WHITE, outline=B, w=5)
        for i in range(6):
            tp.circle(x - 32 + i * 13 + 2 * s, y - 76, 5, fill=(250, 190, 210), outline=B, w=2)
        tp.circle(x, y - 172, 27, fill=(238, 194, 158), outline=B, w=4)
        tp.poly(P.suave([(x - 34, y - 140), (x - 34, y - 184), (x - 8, y - 206), (x + 22, y - 200), (x + 35, y - 176), (x + 34, y - 140), (x + 22, y - 168), (x, y - 188), (x - 20, y - 172)]), fill=(60, 38, 30), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 9, y - 170, 3.2, fill=B)
        a = 3 + 4 * abs(math.sin(t * 5))
        tp.ellipse(x - 6, y - 157 - a * 0.5, x + 6, y - 157 + a * 0.7, fill=(200, 40, 60))
        tp.line([(x + 21, y - 140), (x + 46, y - 122), (x + 20, y - 146)], 15, B)
        tp.line([(x + 21, y - 140), (x + 46, y - 122), (x + 21, y - 145)], 8, (238, 194, 158))
        tp.line([(x + 18, y - 146), (x + 9, y - 154)], 9, (110, 110, 120))
        tp.line([(x - 21, y - 140), (x - 46, y - 158 - 6 * s), (x - 56, y - 190 - 8 * s)], 15, B)
        tp.line([(x - 21, y - 140), (x - 46, y - 158 - 6 * s), (x - 56, y - 189 - 8 * s)], 8, (238, 194, 158))
        for i in range(14):
            u = (t * 0.5 + i * 0.173) % 1
            tp.rect(48 + (i * 97) % 380, 90 + 236 * u, 56 + (i * 97) % 380, 96 + 236 * u, fill=((250, 200, 80), (240, 100, 120), (120, 200, 220))[i % 3])


SPEC = P.spec(
    528, "rojo", "pop", ['NO LO DEJARON', 'CANTAR EN', 'SU IDIOMA'], 'Serrat', 'idioma', '¡RENUNCIÓ!',
    fondos=[(None, 99), ('catalan', 117), ('Massiel', 91)],
    poses=[(None, 'señala'), ('idioma', 'susto'), ('Serrat', 'explica'), ('catalan', 'explica'), ('gano', 'festeja'), ('habrias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Serrat', 'Quiso', 'JOAN MANUEL SERRAT,', 'EUROVISIÓN 1968'), ('Quiso', 'reemplazo', 'PIDIÓ CANTARLA', 'EN CATALÁN'), ('reemplazo', 'habrias', 'MASSIEL LA CANTÓ', '¡Y GANÓ!')],
    preg=('habrias', '¿Vos qué', 'habrías hecho?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'no': 'en catalan', 'mas': 'Massiel', 'gan': 'gano'})
