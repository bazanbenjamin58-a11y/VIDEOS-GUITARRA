"""720 La guitarra del tamaño de una célula."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=720, nombre='La guitarra del tamaño de una célula', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 80),
           texto='¡Hay una guitarra del tamaño de una célula! La hicieron en la Universidad de Cornell, en mil novecientos noventa y siete, tallada en silicio, como los chips. Tiene sus seis cuerdas y todo. Después armaron otra un poco más grande, y la tocaron con un láser. Suena diecisiete octavas más aguda que la tuya: nadie la puede escuchar. ¿Vos la podrías afinar?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "l"), 2.3)
    B = (16, 34, 50)
    P.tit(tp, w, ("BUSCALA…", "¡SEIS CUERDAS!", "¡PIU! CON LÁSER")[k], AC, m=46)
    s = math.sin(t * 2.4)
    CI = (80, 220, 255)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(20, 30, 46))
        tp.circle(240, 221, 136, fill=(250, 226, 220), outline=(110, 130, 150), w=8)
        for i, (x, y, r) in enumerate(((168, 160, 31), (240, 130, 27), (312, 170, 32), (152, 240, 30), (206, 214, 27), (330, 250, 29), (190, 300, 31), (264, 312, 27), (270, 196, 26))):
            x, y = x + 4 * math.sin(t * 1.3 + i), y + 4 * math.cos(t * 1.1 + i * 2)
            tp.circle(x, y, r, fill=(226, 90, 90), outline=(170, 50, 60), w=4)
            tp.circle(x, y, r * 0.45, fill=(240, 134, 128))
        x, y = 262 + 3 * s, 256
        guitar(tp, x - 6, y + 10, 0.12, 40, "electrica")
        q = 0.5 + 0.5 * math.sin(t * 5)
        if TT or t % 2.3 > 0.7:
            tp.circle(x + 6, y - 6, 40 + 3 * q, outline=(40, 160, 220), w=6)
            tp.line([(330, 330), (x + 36, y + 26)], 7, (40, 160, 220))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(30, 50, 84))
        for i in range(9):
            tp.line([(34 + i * 51.5, 82), (34 + i * 51.5, 360)], 2, (44, 70, 110))
        for i in range(6):
            tp.line([(34, 96 + i * 50), (446, 96 + i * 50)], 2, (44, 70, 110))
        guitar(tp, 156, 262, 0.62, 66, "electrica")
        tp.line([(76, 338), (404, 338)], 6, CI)
        for x in (76, 404):
            tp.line([(x, 326), (x, 350)], 6, CI)
        tp.text(240, 316, "0,01 MILÍMETROS", "arialblack", 23, CI)
        tp.circle(396, 118, 28, fill=(226, 90, 90), outline=(170, 50, 60), w=5)
        tp.circle(396, 118, 12, fill=(240, 134, 128))
        tp.text(396, 158, "CÉLULA", "arialblack", 15, (240, 170, 160))
    else:
        tp.rect(34, 82, 446, 360, fill=(20, 26, 50))
        guitar(tp, 178, 296, 0.66, 40, "crema")
        a = int(t * 4) % 2
        tp.poly([(54, 104), (112, 104), (122, 118), (112, 132), (54, 132)], fill=(110, 120, 140), outline=(200, 214, 230), w=4)
        tp.line([(122, 118), (188, 268)], 8 if a else 5, (255, 60, 80))
        if a:
            P.rayos(tp, 188, 268, 10, 30, 8, (255, 210, 210), t, 5)
        for i in range(4):
            u = (t * 1.1 + i / 4) % 1
            tp.arc(290, 196, 30 + 110 * u, -36, 36, 4, CI)
        tp.text(372, 330, "¡IIIIIIII!", "arialblack", 26, CI)


SPEC = P.spec(
    720, "cian", "lofi", ['UNA GUITARRA', 'DEL TAMAÑO DE', 'UNA CÉLULA'], 'La hicieron', 'una celula', '¿¡DÓNDE ESTÁ!?',
    fondos=[(None, 111), ('Tiene sus', 80), ('Despues armaron', 113)],
    poses=[(None, 'señala'), ('una celula', 'susto'), ('La hicieron', 'explica'), ('Tiene sus', 'festeja'), ('Despues armaron', 'explica'), ('Suena', 'explica'), ('nadie', 'susto'), ('Vos la', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La hicieron', 'Despues armaron', 'CORNELL, 1997:', 'DE SILICIO'), ('Despues armaron', 'Suena', 'LA TOCARON CON', 'UN LÁSER'), ('Suena', 'Vos la', 'TAN AGUDA QUE', 'NADIE LA OYE')],
    preg=('Vos la', '¿Vos la', 'podrías afinar?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'Tiene sus', 'l': 'Después armaron'})
