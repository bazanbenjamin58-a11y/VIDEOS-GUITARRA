"""519 La corneta de cinco dólares."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=519, nombre='La corneta de cinco dólares', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 68),
           texto='¡Su primera corneta costó cinco dólares! Louis Armstrong era un nene pobre de Nueva Orleans, y trabajaba en el carro de los Karnofsky, una familia judía que le daba de comer. Ellos le adelantaron la plata. Y él nunca lo olvidó: de grande llevaba una Estrella de David al cuello. ¿Quién te regaló tu primer instrumento?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("pla", "est"), 1.8)
    B = (50, 28, 28)
    P.tit(tp, w, ("EL CARRO", "¡CINCO DÓLARES!", "NUNCA LO OLVIDÓ")[k], AC, m=(44, 40, 40)[k])
    piel = (124, 78, 52)
    oro = (244, 190, 70)

    def corneta(x, y, s, ang, bri=0):
        f = P.giro(x, y, s, ang)
        tp.line([f(-78, 0), f(60, 0)], 17 * s, B)
        tp.poly(P.suave([f(-40, 4), f(-36, 34), f(30, 34), f(34, 4), f(22, 6), f(18, 22), f(-24, 22), f(-28, 6)]), fill=oro, outline=B, w=4)
        for i in range(3):
            tp.line([f(-18 + i * 17, 28), f(-18 + i * 17, -20 + (7 if int(t * 6) % 3 == i else 0))], 11 * s, B)
            tp.line([f(-18 + i * 17, 26), f(-18 + i * 17, -12)], 6 * s, (255, 220, 130))
            tp.circle(*f(-18 + i * 17, -22 + (7 if int(t * 6) % 3 == i else 0)), 6 * s, fill=(255, 220, 130), outline=B, w=2)
        tp.line([f(-76, 0), f(58, 0)], 10 * s, oro)
        tp.poly([f(52, -6), f(82, -16), f(104, -40), f(108, 0), f(104, 40), f(82, 16), f(52, 6)], fill=oro, outline=B, w=4)
        tp.poly([f(-90, -8), f(-76, -4), f(-76, 4), f(-90, 8)], fill=(255, 226, 150), outline=B, w=3)
        return f
    if k == 0:
        tp.rect(40, 90, 446, 330, fill=(250, 224, 186))
        for i, (x, c) in enumerate(((46, (226, 150, 120)), (150, (170, 196, 180)), (254, (236, 196, 130)), (358, (190, 160, 190)))):
            tp.rect(x, 122, x + 86, 300, fill=c)
            for a in range(2):
                tp.rect(x + 14 + a * 36, 138, x + 36 + a * 36, 174, fill=(120, 160, 190), outline=B, w=2)
            tp.rect(x, 184, x + 86, 190, fill=B)
            for a in range(8):
                tp.line([(x + 5 + a * 11, 190), (x + 5 + a * 11, 206)], 2, B)
        tp.rect(40, 298, 446, 352, fill=(196, 170, 140))
        b = 2.5 * abs(math.sin(t * 7))
        # carro
        tp.poly([(104, 240 - b), (330, 240 - b), (316, 296 - b), (118, 296 - b)], fill=(176, 104, 60), outline=B, w=5)
        tp.line([(112, 266 - b), (324, 266 - b)], 4, B)
        tp.line([(326, 278 - b), (434, 262 - b)], 9, B)
        tp.line([(326, 278 - b), (432, 262 - b)], 4, (200, 130, 80))
        for i, c in enumerate(((120, 140, 170), (210, 180, 90), (140, 90, 70), (170, 180, 190))):
            tp.circle(140 + i * 22, 236 - b - (i % 2) * 8, 13, fill=c, outline=B, w=3)
        for x in (156, 276):
            tp.circle(x, 306, 36, fill=(250, 224, 186), outline=B, w=6)
            for i in range(4):
                a = t * 3 + i * math.pi / 4
                tp.line([(x - 33 * math.cos(a), 306 - 33 * math.sin(a)), (x + 33 * math.cos(a), 306 + 33 * math.sin(a))], 4, B)
            tp.circle(x, 306, 8, fill=(176, 104, 60), outline=B, w=3)
        P.monigote(tp, 268, 250 - b, 0.94, (90, 140, 200), pelo=(26, 20, 22), piel=piel, brazos=(20, 128), pant=(110, 90, 70))
        tp.poly([(254, 128 - b), (282, 128 - b), (290, 134 - b), (250, 134 - b)], fill=(120, 90, 60), outline=B, w=3)
        f = P.giro(310, 148 - b, 0.62, -14)
        tp.line([f(-54, 0), f(40, 0)], 10, B)
        tp.line([f(-52, 0), f(40, 0)], 5, (200, 206, 214))
        tp.poly([f(36, -4), f(70, -22), f(70, 22), f(36, 4)], fill=(200, 206, 214), outline=B, w=3)
        for r in (14, 26, 38):
            tp.arc(*f(74, 0), r + 5 * ((t * 3) % 1), -50, 22, 4, AC)
    elif k == 1:
        tp.rect(40, 90, 446, 352, fill=(120, 74, 60))
        tp.rect(62, 106, 424, 300, fill=(255, 238, 200), outline=B, w=6)
        tp.rect(62, 288, 424, 306, fill=(176, 104, 60), outline=B, w=4)
        corneta(232, 214 + 3 * math.sin(t * 2), 1.36, -8)
        f = P.giro(120, 150, 1, -10 + 3 * math.sin(t * 3))
        tp.poly([f(-44, -24), f(36, -24), f(54, 0), f(36, 24), f(-44, 24)], fill=(214, 50, 60), outline=B, w=4)
        tp.text(*f(-6, 0), "$ 5", "arialblack", 32, WHITE)
        for i in range(5):
            u = min(1, max(0, ((t - TT["pla"]) if TT else t % 1.8) * 2.4 - i * 0.55))
            if u > 0:
                x = 150 + i * 46
                tp.circle(x, 330 - 60 * (1 - u), 17, fill=(214, 218, 226), outline=B, w=4)
                tp.text(x, 330 - 60 * (1 - u), "$", "arialblack", 18, B)
    else:
        tp.rect(40, 90, 446, 352, fill=(60, 34, 60))
        for i in range(3):
            x0 = 100 + i * 140
            tp.poly([(x0 - 8, 90), (x0 + 8, 90), (x0 + 58, 352), (x0 - 58, 352)], fill=(86, 50, 80))
        x, y = 166, 352
        tp.poly(P.suave([(x - 92, 350), (x - 74, 272), (x - 28, 252), (x + 28, 252), (x + 74, 272), (x + 92, 350)]), fill=(40, 44, 66), outline=B, w=5)
        tp.poly([(x - 30, 256), (x + 30, 256), (x, 340)], fill=(248, 246, 240), outline=B, w=3)
        tp.circle(x, 196, 58, fill=piel, outline=B, w=5)
        tp.poly(P.suave([(x - 60, 194), (x - 56, 156), (x, 134), (x + 56, 156), (x + 60, 194), (x + 38, 164), (x - 38, 164)]), fill=(26, 20, 22))
        for d in (-1, 1):
            tp.arc(x + d * 22, 194, 11, 200, 340, 5, B)
        tp.poly(P.suave([(x - 32, 214), (x, 220), (x + 32, 214), (x + 20, 236), (x, 242), (x - 20, 236)]), fill=WHITE, outline=B, w=4)
        z = 1 + 0.06 * math.sin(t * 5)
        sx, sy = x, 292
        tp.line([(x - 30, 252), (sx, sy - 20)], 4, oro)
        tp.line([(x + 30, 252), (sx, sy - 20)], 4, oro)
        for q in (0, 1):
            pts = [(sx + 24 * z * math.sin(math.pi * q + i * 2 * math.pi / 3), sy - 24 * z * math.cos(math.pi * q + i * 2 * math.pi / 3)) for i in range(3)]
            tp.line(pts + [pts[0], pts[1]], 9, B)
        for q in (0, 1):
            pts = [(sx + 24 * z * math.sin(math.pi * q + i * 2 * math.pi / 3), sy - 24 * z * math.cos(math.pi * q + i * 2 * math.pi / 3)) for i in range(3)]
            tp.line(pts + [pts[0], pts[1]], 5, oro)
        P.rayos(tp, sx, sy, 34, 44, 12, oro, t, 4)
        corneta(336, 236, 0.98, -24 + 4 * math.sin(t * 3))
        P.notas(tp, t, 300, 420, 190, 116, 4, (255, 214, 120), 0.9)


SPEC = P.spec(
    519, "rojo", "blues", ['SU PRIMERA', 'CORNETA COSTÓ', 'CINCO DÓLARES'], 'Louis', 'cinco', '¡CINCO!',
    fondos=[(None, 146), ('Orleans', 147), ('grande', 161)],
    poses=[(None, 'señala'), ('cinco', 'susto'), ('Louis', 'explica'), ('Karnofsky', 'explica'), ('Estrella', 'festeja'), ('regalo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Louis', 'Ellos', 'LOUIS ARMSTRONG,', 'NUEVA ORLEANS'), ('Ellos', 'grande', 'LOS KARNOFSKY LE', 'PRESTARON LA PLATA'), ('grande', 'regalo', 'LLEVABA UNA', 'ESTRELLA DE DAVID')],
    preg=('regalo', '¿Quién te regaló', 'el primero?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'pla': 'adelantaron', 'est': 'Estrella'})
