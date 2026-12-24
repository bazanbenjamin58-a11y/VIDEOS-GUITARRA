"""555 La estrella que no sabía que era famosa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=555, nombre='La estrella que no sabía que era famosa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 62),
           texto='¡Era una estrella en otro país, y nadie le había avisado! Sixto Rodríguez grabó dos discos que no vendieron nada, y se fue a trabajar de albañil a Detroit. Mientras tanto, en Sudáfrica era más famoso que Elvis. Lo descubrió una de sus hijas, por internet. ¡Y viajó a llenar estadios! ¿Vos creés en las segundas oportunidades?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("m", "h"), 2.2)
    if TT and t > TT["v"] - 0.1:
        k = 3
    k = k if k < 2 or TT else (2 if int(t / 1.1) % 2 else 3)
    B = (24, 22, 30)
    P.tit(tp, w, ("EN DETROIT…", "EN SUDÁFRICA…", "¡PAPÁ, SOS FAMOSO!", "¡Y TOCÓ DE NUEVO!")[k], AC, m=38)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(96, 116, 140))
        for x, h in ((44, 90), (110, 130), (186, 70), (262, 116), (340, 88), (396, 124)):
            tp.rect(x, 290 - h, min(446, x + 56), 300, fill=(74, 90, 112))
            for i in range(int(h / 24)):
                for j in range(2):
                    tp.rect(x + 9 + j * 22, 298 - h + i * 22, x + 21 + j * 22, 308 - h + i * 22, fill=(230, 200, 120) if (i + j + x) % 3 else (60, 74, 94))
        tp.rect(34, 300, 446, 360, fill=(140, 122, 104))
        n = 5 + int(t * 1.1) % 7
        for i in range(n + 8):
            f_, c_ = i // 6, i % 6
            x0 = 226 + c_ * 34 + (17 if f_ % 2 else 0)
            tp.rect(x0, 322 - f_ * 21, min(440, x0 + 32), 341 - f_ * 21, fill=((196, 92, 66), (180, 80, 58))[(i * 3 + f_) % 2], outline=(230, 220, 206), w=2)
        s = math.sin(t * 5)
        P.figura(tp, 148, 346, 1.06, (232, 150, 60), pelo=(26, 22, 24), piel=(176, 122, 86), brazos=(24, 70 + 14 * s), codos=(-20, 24), falda=None, largo=True, pant=(66, 86, 120), lentes=True, borde=B)
        tp.poly(P.suave([(114, 142), (118, 122), (148, 110), (178, 122), (182, 142), (148, 137)]), fill=(250, 214, 70), outline=B, w=4)
        tp.line([(108, 143), (190, 143)], 6, B)
        tp.poly([(204, 262 - 10 * s), (240, 254 - 10 * s), (232, 276 - 10 * s)], fill=(206, 212, 220), outline=B, w=3)
        tp.rect(300, 96, 434, 142, fill=(250, 240, 214), outline=B, w=4, r=8)
        tp.text(367, 110, "DISCOS VENDIDOS", "arialblack", 11.5, B)
        tp.text(367, 128, "CASI NADA", "arialblack", 17, (196, 50, 40))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(250, 196, 96))
        P.rayos(tp, 240, 196, 100, 112, 20, (255, 226, 150), t * 0.5, 12)
        P.disco(tp, 240, 192, 96, (196, 60, 44), t)
        tp.circle(240, 192, 37, fill=(250, 230, 180), outline=B, w=3)
        tp.text(240, 184, "SIXTO", "arialblack", 15, B)
        tp.text(240, 202, "RODRÍGUEZ", "arialblack", 8.6, (190, 50, 40))
        for i in range(9):
            x = 56 + i * 46
            y = 366 - 7 * abs(math.sin(t * 6 + i * 1.3))
            pi_ = ((120, 78, 54), (232, 188, 150), (90, 58, 42), (240, 200, 166))[i % 4]
            for d in (-1, 1):
                tp.line([(x + d * 11, y - 34), (x + d * 17, y - 72 - 5 * math.sin(t * 6 + i))], 9, pi_)
            tp.circle(x, y - 50, 17, fill=pi_, outline=B, w=3)
            tp.arc(x, y - 54, 15, 190, 350, 7, ((40, 30, 30), (110, 70, 40), (220, 170, 80))[i % 3])
            tp.arc(x, y - 48, 7, 15, 165, 3, B)
        tp.rect(34, 344, 446, 360, fill=(90, 60, 50))
    elif k == 2:
        tp.rect(34, 82, 446, 360, fill=(116, 150, 160))
        tp.rect(34, 312, 446, 360, fill=(120, 80, 56))
        tp.rect(196, 128, 420, 272, fill=(226, 220, 204), outline=B, w=5, r=12)
        tp.rect(212, 142, 404, 252, fill=(30, 60, 110), outline=B, w=3)
        tp.rect(222, 150, 394, 168, fill=WHITE)
        tp.text(308, 159, "¿QUIÉN ES RODRÍGUEZ?", "arialblack", 11.5, B)
        for i in range(4):
            u = min(1, max(0, (t * 1.2) % 4 - i * 0.5))
            tp.rect(222, 178 + i * 17, 222 + (150 - i * 22) * u + 4, 188 + i * 17, fill=((250, 210, 90), (150, 210, 250), (240, 240, 240), (150, 230, 160))[i])
        tp.rect(280, 272, 336, 296, fill=(206, 200, 184), outline=B, w=3)
        tp.rect(206, 294, 410, 314, fill=(236, 230, 214), outline=B, w=4, r=5)
        P.figura(tp, 118, 352, 0.98, (206, 90, 120), pelo=(30, 24, 26), piel=(186, 134, 98), brazos=(126, 100), codos=(26, 10), boca=0.9, falda="corta", borde=B)
        tp.text(118, 112 - 4 * abs(math.sin(t * 6)), "¡¡PAPÁ!!", "arialblack", 27, WHITE)
    else:
        tp.rect(34, 82, 446, 360, fill=(44, 32, 74))
        for i, x in enumerate((90, 190, 290, 390)):
            a = 0.25 * math.sin(t * 1.4 + i)
            tp.poly([(x - 8, 88), (x + 8, 88), (x + 230 * math.sin(a) + 40, 316), (x + 230 * math.sin(a) - 40, 316)] if 34 < x + 230 * math.sin(a) - 40 and x + 230 * math.sin(a) + 40 < 446 else [(x - 8, 88), (x + 8, 88), (x + 30, 316), (x - 30, 316)], fill=((80, 56, 120), (96, 60, 110))[i % 2])
        tp.rect(34, 296, 446, 318, fill=(120, 78, 56), outline=B, w=3)
        P.figura(tp, 240, 304, 0.98, (30, 28, 40), pelo=(26, 22, 24), piel=(176, 122, 86), brazos=(0, 0), boca=0.4 + 0.5 * abs(math.sin(t * 5)), falda=None, pant=(40, 38, 54), guita="criolla", lentes=True, borde=B)
        P.notas(tp, t, 60, 150, 110, 250, 3, (255, 214, 90), 0.9)
        P.notas(tp, t + 1.3, 330, 420, 110, 250, 3, (255, 214, 90), 0.9)
        for i in range(12):
            x = 50 + i * 34.5
            y = 352 - 6 * abs(math.sin(t * 6 + i))
            tp.circle(x, y - 8, 14, fill=(24, 18, 44))
            for d in (-1, 1):
                tp.line([(x + d * 9, y), (x + d * 13, y - 30)], 6, (24, 18, 44))
        tp.rect(34, 346, 446, 360, fill=(24, 18, 44))


SPEC = P.spec(
    555, "oro", "folk", ['ERA UNA ESTRELLA', 'Y NADIE LE', 'HABÍA AVISADO'], 'Sixto', 'avisado', '¿¡YO, FAMOSO!?',
    fondos=[(None, 134), ('Mientras', 125), ('viajo', 103)],
    poses=[(None, 'señala'), ('avisado', 'susto'), ('Sixto', 'explica'), ('Mientras', 'explica'), ('viajo', 'festeja'), ('creés', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Sixto', 'Mientras', 'SIXTO RODRÍGUEZ,', 'ALBAÑIL EN DETROIT'), ('Mientras', 'viajo', 'EN SUDÁFRICA ERA', 'MÁS QUE ELVIS'), ('viajo', 'Vos crees', '1998: GIRA CON', 'ENTRADAS AGOTADAS')],
    preg=('Vos crees', '¿Creés en las 2as', 'oportunidades?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'Mientras', 'h': 'hijas', 'v': 'viajo'})
