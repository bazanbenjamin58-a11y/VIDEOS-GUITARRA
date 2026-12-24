"""540 Setenta y una generaciones con la misma música."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=540, nombre='Setenta y una generaciones con la misma música', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡Setenta y una generaciones de músicos, de padres a hijos! Eso contaba la familia de Toumani Diabaté, en Mali. Él tocaba la kora: media calabaza, un mástil y veintiuna cuerdas. Se toca solo con los pulgares y los índices, ¡y parece que tocaran tres personas a la vez! ¿Qué heredaste vos de tu familia?')


def dibujo(tp, w, h, t, ki):
    B = (24, 18, 12)
    k = 1 if TT and t >= TT["x"] or not TT and t % 6 > 3 else 0
    P.tit(tp, w, "LA KORA" if k else "DE PADRES A HIJOS", AC, m=46 if k else 36)
    tp.rect(34, 82, 446, 360, fill=(92, 58, 38) if k else (240, 170, 96))
    s = math.sin(t * 4)
    if not k:
        tp.circle(332, 150, 44, fill=(255, 224, 140))
        tp.poly([(34, 262)] + [(34 + i * 10.3, 246 - 12 * math.sin(i * 0.22)) for i in range(41)] + [(446, 262), (446, 360), (34, 360)], fill=(206, 122, 66))
        # árbol baobab
        tp.poly(P.suave([(388, 262), (394, 190), (376, 164), (396, 172), (404, 146), (412, 172), (434, 160), (418, 192), (424, 262)]), fill=(130, 76, 48))
        for a, b, r in ((376, 156, 15), (404, 138, 18), (430, 152, 14)):
            tp.circle(a, b, r, fill=(110, 130, 60))
        N = 9
        ropas = ((70, 120, 170), (220, 90, 70), (90, 150, 100), (240, 200, 90), (150, 90, 150), (60, 150, 160), (230, 130, 60), (110, 110, 190), (200, 70, 90))
        paso_ = (t * 0.9) % 1
        viaje = (t * 2.2) % (N + 1.5)
        for i in range(N):
            q = i / (N - 1)
            e = 0.24 + 0.66 * q ** 1.5
            x = 372 - 276 * q ** 0.86 - 8 * math.sin(q * 6)
            y = 262 + 86 * q ** 1.3
            on = abs(viaje - i) < 0.6
            P.figura(tp, x, y - (8 * e if on else 0), e, ropas[i], pelo=(26, 20, 20), piel=(110, 70, 46), brazos=(26, 26 + (90 if on else 0)), falda="larga", largo=False, borde=B, barba=(236, 230, 220) if i < 3 else None, boca=0.5 if on else 0)
            if on:
                P.nota(tp, x + 34 * e, y - 190 * e - 6, 0.5 + 0.8 * e, (255, 250, 220))
        n = int(71 * min(1, max(0, t - TT["n"]) / 1.6)) if TT else int(71 * min(1, (t % 3) / 1.6))
        tp.rect(262, 278, 438, 352, fill=(30, 24, 18), outline=AC, w=4, r=10)
        tp.text(350, 304, "×%d" % max(1, n), "arialblack", 38, AC)
        tp.text(350, 337, "GENERACIONES", "arialblack", 18, WHITE)
    else:
        for i in range(9):
            for j in range(6):
                a, b = 58 + i * 46, 104 + j * 46
                tp.poly([(a, b - 14), (a + 14, b), (a, b + 14), (a - 14, b)], fill=(108, 70, 46))
        cx, cy = 240, 286
        # mástil
        tp.line([(cx, 340), (cx, 92)], 20, B)
        tp.line([(cx, 338), (cx, 94)], 13, (150, 90, 52))
        for i in range(11):
            tp.line([(cx - 11, 112 + i * 10), (cx + 11, 112 + i * 10)], 5, (70, 44, 30))
        # calabaza con cuero
        tp.circle(cx, cy - 8, 82, fill=B)
        tp.circle(cx, cy - 8, 77, fill=(226, 160, 84))
        tp.circle(cx, cy - 8, 66, fill=(250, 232, 200), outline=(160, 104, 56), w=3)
        for i in range(20):
            a = i * math.pi / 10
            tp.circle(cx + 71 * math.cos(a), cy - 8 + 71 * math.sin(a), 3.6, fill=(90, 56, 36))
        tp.circle(cx + 40, cy - 34, 12, fill=(60, 38, 26), outline=(160, 104, 56), w=3)
        # agarraderas y puente
        for d in (-1, 1):
            tp.line([(cx + d * 46, 356), (cx + d * 46, 176)], 13, B)
            tp.line([(cx + d * 46, 355), (cx + d * 46, 178)], 7, (170, 106, 62))
        tp.rect(cx - 13, cy - 46, cx + 13, cy + 26, fill=(196, 130, 70), outline=B, w=3)
        for i in range(21):
            d = -1 if i % 2 else 1
            j = i // 2
            on = int(t * 9 + (0 if d < 0 else 4)) % 11 == j
            am = 3 * math.sin(t * 60) if on else 0
            y0, y1 = cy - 42 + j * 6.2, 114 + j * 9.4
            tp.line([(cx + d * 13, y0), (cx + d * (16 + j * 0.2) + am, (y0 + y1) / 2), (cx + d * 9, y1)], 2, AC if on else (255, 248, 230))
        # manos: pulgar e índice
        piel = (110, 70, 46)
        for d in (-1, 1):
            g = 7 * math.sin(t * 9 + (0 if d < 0 else 1.6))
            wx, wy = cx + d * 104, cy - 58
            tp.line([(cx + d * 196, cy + 60), (wx + d * 6, wy + 6)], 42, B)
            tp.line([(cx + d * 200, cy + 62), (wx + d * 6, wy + 6)], 33, (70, 120, 170))
            tp.circle(wx - d * 14, wy, 27, fill=piel, outline=B, w=4)
            for q in range(3):
                tp.line([(wx - d * 16, wy + 2 + q * 11), (cx + d * 46, wy + 8 + q * 11)], 14, B)
                tp.line([(wx - d * 16, wy + 2 + q * 11), (cx + d * 47, wy + 8 + q * 11)], 8, piel)
            for (a, b), (e, f) in (((wx - d * 24, wy - 18), (cx + d * 20, wy - 40 + g)), ((wx - d * 24, wy - 6), (cx + d * 20, wy - 8 - g))):
                tp.line([(a, b), ((a + e) / 2 + d * 4, min(b, f) - 8), (e, f)], 16, B)
                tp.line([(a, b), ((a + e) / 2 + d * 4, min(b, f) - 8), (e, f)], 10, piel)
        P.notas(tp, t, 58, 130, 210, 110, 3, AC, 0.9)
        P.notas(tp, t + 0.5, 350, 424, 210, 110, 3, AC, 0.9)
        tp.rect(34, 356, 446, 362, fill=(92, 58, 38))


SPEC = P.spec(
    540, "oro", "folk", ['71 GENERACIONES', 'DE MÚSICOS', 'SEGUIDAS'], 'Eso', 'generaciones', '¡SETENTA Y UNA!',
    fondos=[(None, 94), ('kora', 93), ('pulgares', 84)],
    poses=[(None, 'señala'), ('generaciones', 'susto'), ('Eso', 'explica'), ('kora', 'explica'), ('pulgares', 'festeja'), ('heredaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eso', 'El tocaba', 'TOUMANI DIABATÉ,', 'DE MALI'), ('El tocaba', 'Se toca', 'LA KORA:', '21 CUERDAS'), ('Se toca', 'heredaste', 'SOLO PULGARES', 'E ÍNDICES')],
    preg=('heredaste', '¿Qué heredaste', 'de tu familia?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'Setenta', 'x': 'la kora'})
