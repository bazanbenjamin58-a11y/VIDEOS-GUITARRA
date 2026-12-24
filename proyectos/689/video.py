"""689 La orquesta que salvó a mil personas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=689, nombre='La orquesta que salvó a mil personas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 74),
           texto='¡Este violinista armó una orquesta para salvar vidas! Años treinta: en Alemania echaban a los músicos judíos de las orquestas. Bronislaw Huberman dejó su carrera de lado, los buscó y los llevó a Tel Aviv con sus familias: unas mil personas a salvo. En mil novecientos treinta y seis dieron el primer concierto. Hoy es la Filarmónica de Israel. ¿Conocías su historia?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "e"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("¡AFUERA!", "¡VENGAN CONMIGO!", "¡A TOCAR!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def violin(x, y, e, a, c=(200, 110, 60)):
        z = P.giro(x, y, e, a)
        tp.poly(P.suave([z(0, 44), z(24, 34), z(26, 12), z(13, 0), z(20, -16), z(14, -34), z(0, -40), z(-14, -34), z(-20, -16), z(-13, 0), z(-26, 12), z(-24, 34)]), fill=c, outline=B, w=4 * max(e, 0.6))
        tp.poly([z(-4, -38), z(4, -38), z(4, -84), z(-4, -84)], fill=(70, 40, 30), outline=B, w=2)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(190, 190, 200))
        tp.rect(40, 330, 440, 360, fill=(140, 130, 130))
        tp.rect(40, 116, 190, 332, fill=(214, 196, 170), outline=B, w=5)
        for i in range(4):
            tp.rect(52 + i * 36, 150, 66 + i * 36, 330, fill=(240, 230, 210), outline=B, w=3)
        tp.poly([(34 + 6, 118), (115, 88), (196, 118)], fill=(214, 196, 170), outline=B, w=5)
        tp.rect(92, 232, 140, 330, fill=(110, 66, 46), outline=B, w=5)
        for i, (x, c, p_) in enumerate(((262, (90, 90, 120), (60, 44, 36)), (362, (150, 90, 90), (110, 70, 50)))):
            P.figura(tp, x, 354, 0.92, c, pelo=p_, brazos=(20, 40), codos=(10, 40), boca=-0.7, falda=None if i == 0 else "larga", largo=i == 1, pant=(60, 60, 80), sombrero=(70, 60, 70) if i == 0 else None, borde=B)
            z = P.giro(x + 52, 300, 0.62, 8)
            tp.poly([z(-20, -46), z(20, -46), z(27, 0), z(22, 48), z(-22, 48), z(-27, 0)], fill=(60, 44, 40), outline=B, w=4)
            tp.line([z(-8, -48), z(-8, -60), z(8, -60), z(8, -48)], 4, B)
        for i in range(9):
            x = 214 + (i * 53.7) % 220
            y = 92 + (i * 41.3 + t * 34) % 220
            tp.line([(x, y), (x - 3, y + 10)], 2.4, (120, 130, 160))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(180, 220, 240))
        tp.rect(40, 306, 440, 360, fill=(70, 140, 190))
        for i in range(8):
            tp.arc(66 + i * 50, 316 + 3 * math.sin(t * 3 + i), 22, 200, 340, 4, WHITE)
        y0 = 3 * math.sin(t * 2)
        x0 = 236 + 12 * math.sin(t * 0.9)
        for x, h in ((x0 - 24, 66), (x0 + 36, 66)):
            tp.rect(x, 190 - h * 0.4 + y0, x + 26, 236 + y0, fill=(220, 80, 60), outline=B, w=5)
            tp.rect(x, 190 - h * 0.4 + y0, x + 26, 178 + y0, fill=(50, 40, 50), outline=B, w=4)
            for i in range(3):
                u = (t * 0.5 + i / 3) % 1
                tp.circle(x + 12 - 40 * u, 154 - 40 * u + y0, 7 + 8 * u, fill=(226, 230, 236))
        tp.rect(x0 - 110, 230 + y0, x0 + 116, 268 + y0, fill=(250, 244, 230), outline=B, w=5)
        tp.poly([(x0 - 172, 264 + y0), (x0 + 176, 264 + y0), (x0 + 142, 330 + y0), (x0 - 142, 330 + y0)], fill=(60, 70, 110), outline=B, w=6)
        for i in range(7):
            tp.circle(x0 - 110 + i * 37, 296 + y0, 8, fill=(255, 226, 150), outline=B, w=3)
        for i in range(8):
            P.monigote(tp, x0 - 98 + i * 28, 268 + y0, 0.3, ((200, 70, 80), (80, 140, 190), (220, 160, 70), (110, 160, 110))[i % 4], (70, 50, 40), (244, 206, 170), brazos=(150, 150) if i % 2 else (30, 30), boca=1, borde=B, pant=(60, 60, 90))
        P.notas(tp, t, 290, 430, 124, 190, 4, (150, 40, 50), 0.8)
    else:
        tp.rect(40, 82, 440, 360, fill=(250, 220, 170))
        tp.poly([(40, 82), (440, 82), (440, 104), (40, 104)], fill=(190, 50, 60))
        for i in range(8):
            tp.arc(65 + i * 50, 100, 25, 0, 180, 10, (190, 50, 60))
        tp.rect(40, 330, 440, 360, fill=(170, 110, 74))
        for f, (y, n, e) in enumerate(((268, 7, 0.52), (346, 5, 0.7))):
            for i in range(n):
                x = 40 + (i + 0.5) * 400 / n
                P.figura(tp, x, y, e, (50, 44, 60), pelo=((60, 44, 36), (130, 90, 60), (40, 30, 34), (180, 150, 110))[(i + f) % 4], brazos=(-60, 60), codos=(-30, 60), boca=0.7, falda=None if (i + f) % 3 else "larga", largo=(i + f) % 3 == 0, pant=(50, 44, 60), borde=B)
                violin(x + 7 * e, y - 148 * e, 0.5 * e, 76)
                a = 9 * e * math.sin(t * 6)
                tp.line([(x - 22 * e + a, y - 196 * e), (x + 36 * e + a, y - 106 * e)], 3, (250, 240, 214))


SPEC = P.spec(
    689, "lacre", "epica", ['ARMÓ UNA', 'ORQUESTA PARA', 'SALVAR VIDAS'], 'Anos treinta', 'una orquesta', '¿¡UNA ORQUESTA!?',
    fondos=[(None, 107), ('los busco', 97), ('En mil nov', 91)],
    poses=[(None, 'señala'), ('una orquesta', 'susto'), ('Anos treinta', 'explica'), ('Bronislaw', 'explica'), ('los busco', 'explica'), ('mil personas', 'susto'), ('dieron', 'festeja'), ('Conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Anos treinta', 'los busco', 'HUBERMAN,', 'AÑOS TREINTA'), ('los busco', 'En mil nov', 'SALVÓ A UNAS', 'MIL PERSONAS'), ('En mil nov', 'Conocias', 'LA FILARMÓNICA', 'DE ISRAEL')],
    preg=('Conocias', '¿Conocías', 'su historia?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'los buscó', 'e': 'En mil nov'})
