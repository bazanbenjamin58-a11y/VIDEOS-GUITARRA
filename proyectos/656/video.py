"""656 Bamboléo está hecha con dos canciones."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=656, nombre='Bamboléo está hecha con dos canciones', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 78),
           texto='¡Bamboléo está armada con dos canciones de otros! Las estrofas vienen de Caballo viejo, del venezolano Simón Díaz. Y el estribillo, de un samba que cantaba Carmen Miranda en mil novecientos treinta y uno. Los Gipsy Kings, gitanos del sur de Francia, las juntaron con guitarras flamencas, ¡y salió un éxito mundial! ¿Con cuántos segundos la reconocés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("m", "g"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("CABALLO VIEJO", "SAMBA DE BRASIL", "¡BAMBOLÉO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(255, 214, 140))
        tp.circle(384, 132, 28, fill=(250, 150, 70))
        tp.rect(40, 300, 440, 360, fill=(160, 180, 90))
        for x in (66, 420):
            tp.line([(x, 306), (x + 4, 214)], 8, (120, 80, 50))
            for i in range(6):
                q = math.radians(180 + i * 36)
                tp.line([(x + 4, 214), (x + 4 + 24 * math.cos(q), 214 + 20 * math.sin(q))], 7, (80, 140, 70))
        x, y = 286, 262 + 2 * s
        for i, dx in enumerate((-52, -34, 34, 52)):
            tp.line([(x + dx, y + 20), (x + dx + 3 * (-1) ** i, y + 84)], 17, B)
            tp.line([(x + dx, y + 20), (x + dx + 3 * (-1) ** i, y + 78)], 11, (170, 120, 90))
        tp.line([(x + 66, y - 14), (x + 84, y + 10 + 6 * s), (x + 80, y + 44 + 8 * s)], 12, (236, 230, 220))
        tp.poly([(x - 84, y - 44), (x - 56, y - 30), (x - 46, y - 96), (x - 76, y - 106)], fill=(170, 120, 90), outline=B, w=5)
        tp.ellipse(x - 74, y - 40, x + 74, y + 36, fill=(170, 120, 90), outline=B, w=5)
        tp.poly([(x - 80, y - 38), (x - 50, y - 24), (x - 42, y - 84), (x - 68, y - 94)], fill=(170, 120, 90))
        tp.poly([(x - 50, y - 124), (x - 40, y - 104), (x - 88, y - 60), (x - 116, y - 66), (x - 114, y - 86), (x - 84, y - 116)], fill=(170, 120, 90), outline=B, w=5)
        tp.poly([(x - 58, y - 118), (x - 52, y - 142), (x - 42, y - 116)], fill=(170, 120, 90), outline=B, w=4)
        for i in range(6):
            tp.circle(x - 42 + i * 2.5, y - 110 + i * 15, 10, fill=(236, 230, 220))
        tp.circle(x - 74, y - 98, 4.5, fill=B)
        tp.line([(x - 110, y - 72), (x - 98, y - 68)], 3, B)
        tp.line([(x - 84, y - 108), (x - 70, y - 112)], 4, (236, 230, 220))
        P.figura(tp, 124, 352, 1.02, (250, 246, 236), pelo=(60, 44, 40), piel=(206, 150, 110), falda=None, largo=False, pant=(250, 246, 236), sombrero=(236, 206, 140), guita="criolla", boca=0.8, borde=B)
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(120, 206, 226))
        tp.poly([(40, 300), (112, 190), (150, 170), (190, 214), (250, 300)], fill=(90, 160, 110))
        tp.rect(40, 296, 440, 360, fill=(250, 220, 150))
        x, y = 240, 354
        P.figura(tp, x, y, 1.12, (250, 210, 60), pelo=(40, 26, 28), piel=(236, 186, 146), brazos=(122 + 8 * s, 122 - 8 * s), codos=(40, 40), boca=0.95, falda="larga", largo=False, faja=(230, 60, 90), paso_=5 * s, borde=B)
        yy = y - 206 * 1.12
        tp.ellipse(x - 42, yy + 6, x + 42, yy + 30, fill=(230, 60, 90), outline=B, w=4)
        for dx, dy, r, c in ((-24, 0, 14, (250, 150, 40)), (24, 0, 14, (220, 50, 60)), (0, -4, 15, (120, 190, 70)), (-12, -18, 12, (150, 80, 180)), (13, -18, 12, (250, 210, 60))):
            tp.circle(x + dx, yy + dy, r, fill=c, outline=B, w=3)
        for d in (-1, 1):
            tp.poly([(x + d * 36, yy + 4), (x + d * 58, yy - 12), (x + d * 62, yy - 2), (x + d * 44, yy + 16)], fill=(255, 226, 90), outline=B, w=3)
        P.notas(tp, t, 60, 140, 124, 180, 3, (214, 50, 80), 0.9)
        P.notas(tp, t + 1, 340, 420, 124, 280, 4, (214, 50, 80), 0.9)
        tp.text(100, 334, "1931", "arialblack", 27, (150, 50, 60))
    else:
        tp.rect(40, 82, 440, 360, fill=(60, 30, 60))
        for i in range(12):
            tp.circle(56 + (i * 73) % 372, 94 + (i * 37) % 60, 2, fill=WHITE)
        tp.poly([(376, 350), (386, 306 + 6 * s), (402, 280 - 8 * s), (416, 306 - 6 * s), (428, 350)], fill=(255, 150, 50))
        tp.poly([(388, 350), (396, 318), (404, 306 + 6 * s), (416, 350)], fill=(255, 220, 90))
        for d in (-1, 1):
            tp.line([(402 - d * 30, 340), (402 + d * 30, 354)], 9, (110, 70, 46))
        for i, (x, c, h, q) in enumerate(((94, (250, 246, 236), (30, 22, 26), 0.86), (270, (30, 28, 40), (60, 44, 40), 0.86))):
            P.figura(tp, x, 354 - 4 * abs(math.sin(t * 4 + i)), q, c, pelo=h, piel=(206, 150, 110), falda=None, largo=False, pant=(40, 36, 50), guita="criolla", barba=h if i else None, boca=0.8, borde=B)
        g = min(1, P.tramo(t, TT, "g", 1.4, 2.2) * 1.4)
        d = 46 * (1 - g)
        x, y = 232, 146
        for q, c, n in ((-1, (230, 180, 70), "CABALLO"), (1, (90, 180, 130), "SAMBA")):
            xx = x + q * (54 + d)
            tp.rect(xx - 54, y - 30, xx + 54, y + 30, fill=c, outline=B, w=4)
            if q < 0:
                tp.circle(xx + 56, y, 12, fill=c, outline=B, w=4)
                tp.rect(xx + 38, y - 14, xx + 51, y + 14, fill=c)
            else:
                pass
            tp.text(xx - (4 if q < 0 else -6), y, n, "arialblack", 18, B)


SPEC = P.spec(
    656, "lacre", "milonga", ['BAMBOLÉO', 'SON DOS', 'CANCIONES'], 'Las estrofas', 'de otros', '¿¡DOS!?',
    fondos=[(None, 156), ('Y el estribillo', 92), ('Los Gipsy', 93)],
    poses=[(None, 'señala'), ('de otros', 'susto'), ('Las estrofas', 'explica'), ('Y el estribillo', 'explica'), ('Los Gipsy', 'explica'), ('exito', 'festeja'), ('Con cuantos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Las estrofas', 'Y el estribillo', 'ESTROFAS: CABALLO', 'VIEJO, VENEZUELA'), ('Y el estribillo', 'Los Gipsy', 'ESTRIBILLO: UN', 'SAMBA DE BRASIL'), ('Los Gipsy', 'Con cuantos', 'GIPSY KINGS:', 'TODO JUNTO')],
    preg=('Con cuantos', '¿Con cuántos segundos', 'la reconocés?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'Y el estri', 'g': 'Los Gip'})
