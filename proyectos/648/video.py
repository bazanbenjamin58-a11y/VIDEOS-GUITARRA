"""648 La guitarra que viaja con pasaporte."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=648, nombre='La guitarra que viaja con pasaporte', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 72),
           texto='¡Hay guitarras que necesitan pasaporte! Son las de palo santo de Río, una madera de Brasil que enamoró a los luthiers. Talaron tanto, que el árbol quedó en peligro de extinción, y desde mil novecientos noventa y dos está protegido. ¿Y si viajás con tu guitarra? Te piden un certificado, ¡con sus datos y todo! ¿De qué madera es la tuya?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("t", "v"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("LA MÁS BUSCADA", "¡CASI NO QUEDA!", "SELLADO, ¡PASE!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(240, 226, 196))
        tp.rect(52, 100, 252, 344, fill=(110, 58, 40), outline=B, w=6, r=4)
        for i in range(13):
            tp.line([(62 + i * 15 + 7 * math.sin(j * 0.55 + i * 0.7), 106 + j * 14.6) for j in range(17)], 4 if i % 3 else 6, ((70, 34, 26), (150, 84, 56), (56, 26, 22))[i % 3])
        tp.ellipse(128, 196, 166, 244, fill=(56, 26, 22), outline=(150, 84, 56), w=4)
        guitar(tp, 354, 282 + 3 * s, 0.4, 6, "acustica")
        for i in range(4):
            a = t * 2 + i * 1.57
            tp.poly([(314 + 82 * math.cos(a) * 0.9 + (4 if j % 2 else 11) * math.sin(j * math.pi / 4), 170 + 52 * math.sin(a) - (4 if j % 2 else 11) * math.cos(j * math.pi / 4)) for j in range(8)], fill=(255, 206, 70))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(200, 230, 236))
        tp.rect(28, 316, 452, 360, fill=(150, 170, 100))
        for i, x in enumerate((74, 138, 202, 330, 394)):
            tp.rect(x - 15, 296, x + 15, 326, fill=(140, 90, 60), outline=B, w=4)
            tp.ellipse(x - 17, 288, x + 17, 304, fill=(214, 160, 110), outline=B, w=4)
            tp.ellipse(x - 8, 292, x + 8, 300, outline=(150, 100, 60), w=2)
        x = 266
        tp.poly([(x - 14, 322), (x - 9, 200), (x + 9, 200), (x + 14, 322)], fill=(120, 74, 50), outline=B, w=4)
        for dx, dy, r in ((-44, 178, 32), (44, 178, 32), (0, 140, 40), (-26, 152, 30), (28, 152, 30), (0, 184, 34)):
            tp.circle(x + dx + 2 * s, dy, r, fill=(60, 140, 80), outline=B, w=4)
        for dx, dy, r in ((-40, 176, 26), (40, 176, 26), (0, 144, 34), (0, 176, 32)):
            tp.circle(x + dx + 2 * s, dy, r, fill=(80, 164, 96))
        tp.arc(x + 2 * s - 15, 160, 6, 200, 340, 4, B)
        tp.arc(x + 2 * s + 15, 160, 6, 200, 340, 4, B)
        tp.arc(x + 2 * s, 186, 9, 200, 340, 4, B)
        tp.rect(44, 108, 190, 176, fill=(230, 60, 50), outline=B, w=5, r=6)
        tp.text(117, 130, "EN PELIGRO", "arialblack", 18, WHITE)
        tp.text(117, 156, "1992", "arialblack", 24, WHITE)
        tp.line([(117, 178), (117, 286)], 7, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(214, 230, 214))
        z = P.giro(222, 224, 1, -4)
        tp.poly([z(-172, -112), z(172, -112), z(172, 112), z(-172, 112)], fill=(30, 90, 70), outline=B, w=6)
        tp.poly([z(-162, -102), z(-4, -102), z(-4, 102), z(-162, 102)], fill=(252, 246, 226), outline=B, w=3)
        tp.poly([z(4, -102), z(162, -102), z(162, 102), z(4, 102)], fill=(252, 246, 226), outline=B, w=3)
        tp.poly([z(-140, -84), z(-30, -84), z(-30, 40), z(-140, 40)], fill=(170, 210, 226), outline=B, w=4)
        guitar(tp, *z(-85, 4), 0.21, -4, "acustica")
        tp.text(*z(-84, 66), "GUITARRA", "arialblack", 19, B)
        for i, (a, b) in enumerate((("MADERA", "PALO SANTO"), ("AÑO", "1961"), ("SERIE", "N.º 0214"))):
            tp.text(*z(18, -80 + i * 44), a, "arialblack", 12, (130, 140, 130), anchor="lm")
            tp.text(*z(18, -62 + i * 44), b, "arialblack", 17.5, B, anchor="lm")
        r_ = P.tramo(t, TT, "v", 1.6, 2.2)
        if r_ > 0.45:
            c = z(112, 72)
            q = P.giro(c[0], c[1], 1, -16)
            tp.circle(*c, 27, outline=(210, 50, 50), w=6)
            tp.text(*c, "OK", "arialblack", 22, (210, 50, 50))
        y = 250 - 90 * abs(math.cos(min(1, r_ * 1.1) * math.pi)) if r_ < 0.9 else 160
        tp.rect(384, y - 34, 408, y + 12, fill=(150, 96, 60), outline=B, w=4, r=8)
        tp.rect(364, y + 12, 428, y + 36, fill=(120, 74, 50), outline=B, w=4, r=4)
        tp.rect(368, y + 36, 424, y + 44, fill=(210, 50, 50), outline=B, w=2)


SPEC = P.spec(
    648, "verde", "bossa", ['ESTA GUITARRA', 'VIAJA CON', 'PASAPORTE'], 'Son las', 'pasaporte', '¿¡PASAPORTE!?',
    fondos=[(None, 109), ('Talaron', 80), ('Y si viajas', 97)],
    poses=[(None, 'señala'), ('pasaporte', 'susto'), ('Son las', 'explica'), ('Talaron', 'susto'), ('Y si viajas', 'explica'), ('con sus datos', 'festeja'), ('De que madera', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Son las', 'Talaron', 'PALO SANTO', 'DE RÍO'), ('Talaron', 'Y si viajas', '1992: EN PELIGRO', 'DE EXTINCIÓN'), ('Y si viajas', 'De que madera', 'CERTIFICADO', 'CON SUS DATOS')],
    preg=('De que madera', '¿De qué madera', 'es la tuya?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'t': 'Talaron', 'v': 'Y si viaj'})
