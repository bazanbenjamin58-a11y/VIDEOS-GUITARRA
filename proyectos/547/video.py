"""547 Lo que significa hosanna."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=547, nombre='Lo que significa hosanna', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 74),
           texto='¡Hosanna no es lo que pensás! Hoy suena a festejo, pero en hebreo era un pedido: ¡salvanos, por favor! Sale del Salmo ciento dieciocho. Con el tiempo, el ruego se volvió grito de alegría, y con esa palabra y con palmas recibieron a Jesús en Jerusalén. ¿Qué otra palabra cantás sin saber qué significa?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (24, 52, 34)
    P.tit(tp, w, "GRITO DE ALEGRÍA" if k else "DOS PALABRAS", AC, m=42)
    if not k:
        tp.rect(28, 82, 452, 360, fill=(226, 244, 224))
        for i in range(7):
            for j in range(4):
                tp.circle(58 + i * 61, 112 + j * 74, 4, fill=(200, 228, 200))
        a = 1 if not TT else P.paso(t, TT, "h", dur=0.4)
        b = 1 if not TT else P.paso(t, TT, "s", dur=0.35)
        P.cartel(tp, 240, 126, 330 + 8 * math.sin(t * 5), 66, "HOSANNA", (44, 150, 84), WHITE, 1.5 * math.sin(t * 2), 50, B)
        for x, y, s, tr, an in ((138, 220, "HOSHÍA", "SALVANOS", 186), (350, 220, "NA", "POR FAVOR", 176)):
            if a > 0.05:
                x0 = 240 + (x - 240) * a
                tp.line([(240 + (x - 240) * 0.3, 160), (240 + (x - 240) * 0.3 + (x0 - 240) * 0.7, 160 + 30 * a)], 7, B)
                P.cartel(tp, x0, 160 + 60 * a, an * a, 56 * a, s if a > 0.6 else " ", WHITE, B, 0, 38, B)
            if b > 0.05:
                tp.poly([(x - 12, 254), (x + 12, 254), (x, 254 + 16 * b)], fill=AC)
                P.cartel(tp, x, 304, an * b, 58 * b, tr if b > 0.6 else " ", (255, 206, 84), B, 0, 34, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(176, 220, 244))
        tp.circle(92, 124, 24, fill=(255, 238, 160))
        tp.rect(28, 160, 452, 320, fill=(232, 204, 158))
        for i in range(11):
            tp.rect(28 + i * 40, 146, 28 + min(424, i * 40 + 24), 164, fill=(232, 204, 158), outline=(170, 130, 88), w=3)
        for j in range(5):
            for i in range(8):
                tp.line([(max(28, 28 + i * 58 + (29 if j % 2 else 0)), 172 + j * 28), (min(452, 50 + i * 58 + (29 if j % 2 else 0)), 172 + j * 28)], 3, (204, 170, 122))
        tp.poly([(178, 322), (178, 226)] + [(240 - 62 * math.cos(a_ * math.pi / 12), 226 - 58 * math.sin(a_ * math.pi / 12)) for a_ in range(13)] + [(302, 322)], fill=(255, 232, 176), outline=(150, 106, 68), w=6)
        tp.rect(28, 318, 452, 360, fill=(214, 172, 118))
        tp.poly([(196, 318), (284, 318), (330, 360), (150, 360)], fill=(176, 60, 70))
        s = math.sin(t * 6)
        for i, (x, ro, pa, pi) in enumerate(((80, (70, 120, 170), (246, 236, 214), (222, 170, 130)), (146, (206, 96, 70), None, (236, 190, 150)), (334, (120, 90, 160), (250, 214, 140), (190, 134, 98)), (400, (70, 150, 120), None, (222, 170, 130)))):
            q = 13 * math.sin(t * 6 + i)
            m = P.figura(tp, x, 354 - 7 * abs(math.sin(t * 6 + i)), 0.8, ro, pelo=((60, 40, 30), (90, 54, 34))[i % 2], piel=pi, brazos=(150 + q, 150 - q), falda="larga", largo=pa is None, panio=pa, faja=(246, 220, 150), boca=0.4 + 0.6 * abs(math.sin(t * 6 + i)), borde=B)
            d = 1 if i % 2 else -1
            f = P.giro(*m[1 if d > 0 else 0], 0.66, d * 10 + q * 0.8)
            tp.line([f(0, 14), f(0, -78)], 5, (90, 120, 50))
            for j in range(7):
                for e in (-1, 1):
                    tp.poly([f(0, -10 - j * 11), f(e * (30 - j * 2.6), -30 - j * 11), f(e * (20 - j * 2), -14 - j * 11)], fill=(84, 168, 74), outline=(44, 104, 48), w=1.5)
        P.cartel(tp, 240, 112, 232, 46, "¡HOSANNA!", WHITE, AC, 1.6 * s, 36, B)


SPEC = P.spec(
    547, "verde", "pop", ['HOSANNA NO', 'ES LO QUE', 'VOS PENSÁS'], 'Hoy suena', 'pensas', '¿CÓMO?',
    fondos=[(None, 81), ('hebreo', 107), ('tiempo', 164)],
    poses=[(None, 'señala'), ('pensas', 'susto'), ('Hoy suena', 'explica'), ('hebreo', 'explica'), ('palmas', 'festeja'), ('Que otra', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Hoy suena', 'Sale', 'EN HEBREO:', '¡SALVANOS!'), ('Sale', 'tiempo', 'SALMO 118:25,', 'UN RUEGO'), ('tiempo', 'Que otra', 'DESPUÉS, GRITO', 'DE ALEGRÍA')],
    preg=('Que otra', '¿Qué otra palabra', 'cantás sin saber?'),
    lado='der', transicion='persiana', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'tiempo', 'h': 'hebreo', 's': 'salvanos'})
