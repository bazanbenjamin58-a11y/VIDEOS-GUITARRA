"""686 La canción que escuchaban los dos bandos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=686, nombre='La canción que escuchaban los dos bandos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 78),
           texto='¡En plena guerra, los dos bandos escuchaban la misma canción! Lili Marleen, cantada por Lale Andersen. En mil novecientos cuarenta y uno la radio de Belgrado la empezó a pasar todas las noches, casi a las diez. ¿Por qué? Tenían pocos discos. Los soldados alemanes la adoraban, ¡y del otro lado, los aliados sintonizaban la misma radio! ¿Qué canción te calma a vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "s"), 2.3)
    P.tit(tp, w, ("BAJO EL FAROL", "OTRA VEZ LA MISMA", "¡SHHH, ESCUCHEN!")[k], AC, m=46)
    B = TIZA
    s = math.sin(t * 2.4)
    if k == 0:
        tp.poly([(150, 148), (210, 148), (300, 346), (60, 346)], fill=(92, 116, 88))
        tp.line([(180, 346), (180, 156)], 9, TIZA)
        tp.line([(160, 346), (200, 346)], 9, TIZA)
        tp.poly([(158, 118), (202, 118), (194, 154), (166, 154)], fill=(255, 226, 130), outline=TIZA, w=5)
        tp.poly([(152, 118), (180, 92), (208, 118)], fill=(120, 140, 130), outline=TIZA, w=5)
        P.figura(tp, 262, 350, 0.98, (190, 70, 70), pelo=(214, 170, 90), brazos=(26, 26), codos=(66, 66), boca=0.9, falda="larga", largo=True, sombrero=(150, 60, 70), borde=B)
        P.notas(tp, t, 330, 432, 128, 300, 5, (255, 220, 130), 1.0)
        for i in range(3):
            tp.arc(180, 136, 34 + i * 10, 200, 340, 3, (255, 226, 130))
    elif k == 1:
        a = t * 3
        tp.rect(56, 218, 300, 346, fill=(120, 90, 66), outline=TIZA, w=6, r=8)
        P.disco(tp, 158, 236, 74, (240, 120, 90), t, 0.8)
        tp.line([(270, 178), (262, 214), (212, 236)], 8, TIZA)
        tp.circle(270, 176, 11, fill=(120, 140, 130), outline=TIZA, w=4)
        n = 1 + int(P.tramo(t, TT, "r", 3.0, 3.0) * 60)
        for i in range(2):
            tp.poly([(326 + i * 5, 260 - i * 7), (424 + i * 5, 260 - i * 7), (424 + i * 5, 346 - i * 7), (326 + i * 5, 346 - i * 7)], fill=(210, 200, 170), outline=(70, 90, 80), w=4)
        tp.text(378, 292, "NOCHE", "arialblack", 17, (60, 80, 70))
        tp.text(378, 320, str(n), "arialblack", 33, (190, 60, 50))
        tp.rect(318, 122, 440, 170, fill=(40, 58, 52), outline=TIZA, w=5, r=8)
        tp.text(379, 146, "21:57", "arialblack", 29, (255, 220, 130))
        P.notas(tp, t, 60, 250, 126, 160, 4, (255, 220, 130), 0.8)
    else:
        for x, c, c2, d in ((104, (120, 140, 130), (150, 166, 156), 1), (376, (190, 170, 110), (214, 196, 140), -1)):
            y = 262
            tp.poly([(x - 44, 344), (x - 36, y + 34), (x + 36, y + 34), (x + 44, 344)], fill=c, outline=TIZA, w=5)
            tp.circle(x, y, 38, fill=(240, 200, 164), outline=TIZA, w=5)
            if d > 0:
                tp.poly([(x - 44, y - 4), (x - 38, y - 36), (x, y - 50), (x + 38, y - 36), (x + 44, y - 4), (x + 34, y - 12), (x - 34, y - 12)], fill=c2, outline=TIZA, w=5)
            else:
                tp.ellipse(x - 58, y - 26, x + 58, y - 8, fill=c2, outline=TIZA, w=5)
                tp.poly([(x - 34, y - 20), (x - 26, y - 44), (x + 26, y - 44), (x + 34, y - 20)], fill=c2, outline=TIZA, w=5)
            for e in (-1, 1):
                tp.arc(x + e * 14, y + 4, 7, 20, 160, 4, (50, 60, 56))
            tp.arc(x, y + 14, 11, 20, 160, 4, (50, 60, 56))
        x, y = 240, 236
        tp.line([(x, 344), (x, y + 38)], 7, TIZA)
        tp.rect(x - 52, y - 32, x + 52, y + 42, fill=(150, 90, 60), outline=TIZA, w=5, r=9)
        tp.circle(x - 20, y + 5, 23, fill=(230, 200, 150), outline=TIZA, w=4)
        for i in range(-2, 3):
            tp.line([(x - 20 + i * 8, y - 11), (x - 20 + i * 8, y + 21)], 3, (130, 90, 60))
        tp.circle(x + 28, y - 8, 9, fill=(255, 220, 130), outline=TIZA, w=3)
        tp.circle(x + 28, y + 20, 9, fill=(230, 200, 150), outline=TIZA, w=3)
        for d in (-1, 1):
            for i in range(3):
                u = (t * 0.8 + i / 3) % 1
                r = 60 + 34 * u
                tp.arc(x, y, r, -28 if d > 0 else 152, 28 if d > 0 else 208, 5, (255, 220, 130))
        P.nota(tp, 190, 160 + 5 * s, 1.0, (255, 220, 130))
        P.nota(tp, 290, 160 - 5 * s, 1.0, (255, 220, 130))


SPEC = P.spec(
    686, "pizarra", "vals", ['DOS BANDOS', 'EN GUERRA, LA', 'MISMA CANCIÓN'], 'Lili', 'los dos', '¿¡LOS DOS!?',
    fondos=[(None, 124), ('En mil nov', 117), ('Los soldados', 148)],
    poses=[(None, 'señala'), ('los dos', 'susto'), ('Lili', 'explica'), ('En mil nov', 'explica'), ('Por que', 'explica'), ('Los soldados', 'explica'), ('la misma radio', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lili', 'En mil nov', 'LILI MARLEEN,', 'LALE ANDERSEN'), ('En mil nov', 'Los soldados', 'TODAS LAS NOCHES,', 'CASI A LAS 22'), ('Los soldados', 'Que cancion', 'LA ESCUCHABAN', 'LOS ENEMIGOS')],
    preg=('Que cancion', '¿Qué canción', 'te calma a vos?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'En mil nov', 's': 'Los soldados'})
