"""688 El violín con corneta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=688, nombre='El violín con corneta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 76),
           texto='¡Este violín tiene una corneta en lugar de caja! Se llama violín Stroh, por el ingeniero que lo patentó en mil ochocientos noventa y nueve. ¿Para qué? Los primeros grabadores no tenían micrófono: el sonido entraba por una bocina, y el violín común casi no se oía. La corneta apuntaba derecho. ¡Problema resuelto! Todavía se toca en Rumania. ¿Lo cambiarías por tu guitarra?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("m", "c"), 2.3)
    B = (80, 40, 16)
    P.tit(tp, w, ("¿Y LA CAJA?", "¿QUÉ? ¡NO TE OIGO!", "¡AHORA SÍ!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def stroh(z, e):
        tp.poly([z(-5, 60), z(5, 60), z(5, -150), z(-5, -150)], fill=(130, 70, 40), outline=B, w=4 * e)
        tp.poly([z(-9, 40), z(9, 40), z(7, -96), z(-7, -96)], fill=(40, 30, 30), outline=B, w=3 * e)
        tp.circle(*z(0, -158), 10 * e, fill=(130, 70, 40), outline=B, w=4 * e)
        for i in range(2):
            for d in (-1, 1):
                tp.line([z(0, -132 - i * 12), z(d * 15, -132 - i * 12)], 5 * e, B)
        tp.circle(*z(0, 30), 19 * e, fill=(210, 214, 224), outline=B, w=4 * e)
        tp.circle(*z(0, 30), 8 * e, fill=(150, 156, 170), outline=B, w=3 * e)
        c = [(16, 30), (48, 26), (82, 4), (108, -34)]
        r = [5, 9, 19, 37]
        izq, der = [], []
        for j, (a, b) in enumerate(c):
            p0 = c[max(0, j - 1)]
            p1 = c[min(3, j + 1)]
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            q = math.hypot(dx, dy)
            izq.append((a + dy / q * r[j], b - dx / q * r[j]))
            der.append((a - dy / q * r[j], b + dx / q * r[j]))
        tp.poly([z(*p_) for p_ in izq] + [z(*p_) for p_ in der[::-1]], fill=(222, 226, 236), outline=B, w=5 * e)
        a0, a1 = izq[-1], der[-1]
        m_ = ((a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2)
        ux, uy = (a1[0] - a0[0]) / 2, (a1[1] - a0[1]) / 2
        nx, ny = -uy * 0.34, ux * 0.34
        tp.poly([z(m_[0] + ux * math.cos(q) + nx * math.sin(q), m_[1] + uy * math.cos(q) + ny * math.sin(q)) for q in [j * math.pi / 9 for j in range(18)]], fill=(150, 156, 170), outline=B, w=4 * e)
        for i in range(4):
            tp.line([z(-4.5 + i * 3, 44), z(-3 + i * 2, -140)], 1.6 * e, (250, 246, 236))
        tp.poly([z(-13, 58), z(13, 58), z(11, 70), z(-11, 70)], fill=(40, 30, 30), outline=B, w=3 * e)
        return z(*m_)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 236, 200))
        stroh(P.giro(196, 268, 1.02, 8 + 2 * s), 1.02)
        a = 26 * math.sin(t * 3)
        tp.line([(92 + a, 322), (282 + a, 276)], 9, B)
        tp.line([(92 + a, 322), (282 + a, 276)], 4, (240, 226, 190))
        tp.text(366, 330, "¡TURUTÚ!", "arialblack", 23, (210, 90, 20))
        P.nota(tp, 390, 150 + 5 * s, 1.0, (210, 90, 20))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(230, 214, 200))
        tp.rect(28, 330, 452, 360, fill=(170, 120, 90))
        P.figura(tp, 124, 354, 0.98, (90, 60, 60), pelo=(60, 40, 30), brazos=(-60, 60), codos=(-30, 60), boca=-0.4, falda=None, largo=False, pant=(60, 44, 50), borde=B)
        z = P.giro(134, 208, 0.56, 76)
        tp.poly(P.suave([z(0, 44), z(24, 34), z(26, 12), z(13, 0), z(20, -16), z(14, -34), z(0, -40), z(-14, -34), z(-20, -16), z(-13, 0), z(-26, 12), z(-24, 34)]), fill=(200, 110, 60), outline=B, w=4)
        tp.poly([z(-4, -38), z(4, -38), z(4, -84), z(-4, -84)], fill=(70, 40, 30), outline=B, w=2)
        a = 9 * math.sin(t * 7)
        tp.line([(108 + a, 160), (166 + a, 250)], 4, (250, 236, 200))
        for i in range(5):
            a = -1.4 + i * 0.62 + 0.2 * math.sin(t * 2 + i)
            u = (t * 0.6 + i * 0.2) % 1
            P.nota(tp, 168 + (24 + 46 * u) * math.cos(a), 200 + (24 + 46 * u) * math.sin(a), 0.44, (190, 150, 130))
        tp.poly([(262, 164), (262, 300), (346, 240), (346, 224)], fill=(214, 170, 80), outline=B, w=6)
        tp.ellipse(250, 160, 276, 304, fill=(120, 80, 40), outline=B, w=5)
        tp.rect(340, 214, 436, 322, fill=(150, 90, 60), outline=B, w=6, r=6)
        tp.rect(334, 320, 442, 336, fill=(120, 70, 46), outline=B, w=4)
        a = t * 4
        for i in range(2):
            tp.rect(352, 190 + i * 0, 424, 216, fill=(240, 226, 190), outline=B, w=4, r=5)
        for i in range(6):
            x = 356 + (i * 12 + t * 20) % 66
            tp.line([(x, 192), (x, 214)], 2, (190, 160, 120))
        tp.circle(436, 268, 9, fill=(214, 170, 80), outline=B, w=3)
        tp.text(388, 142, "¿¿??", "arialblack", 30, (200, 70, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 170))
        tp.rect(28, 330, 452, 360, fill=(200, 140, 90))
        P.figura(tp, 118, 354, 0.98, (90, 60, 60), pelo=(60, 40, 30), brazos=(-60, 60), codos=(-30, 60), boca=0.9, falda=None, largo=False, pant=(60, 44, 50), borde=B)
        q = stroh(P.giro(136, 206, 0.6, 62), 0.6)
        a = 9 * math.sin(t * 7)
        tp.line([(104 + a, 150), (160 + a, 246)], 4, (250, 236, 200))
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            P.nota(tp, 216 + 66 * u, 218 + 20 * u + 3 * math.sin(t * 5 + i), 0.62, (210, 90, 20))
        tp.poly([(300, 170), (300, 300), (372, 242), (372, 228)], fill=(214, 170, 80), outline=B, w=6)
        tp.ellipse(288, 166, 314, 304, fill=(120, 80, 40), outline=B, w=5)
        tp.rect(366, 214, 440, 322, fill=(150, 90, 60), outline=B, w=6, r=6)
        tp.rect(374, 190, 430, 216, fill=(240, 226, 190), outline=B, w=4, r=5)
        for i in range(5):
            x = 378 + (i * 12 + t * 20) % 50
            tp.line([(x, 192), (x, 214)], 2, (190, 160, 120))
        P.rayos(tp, 402, 150, 14, 28, 9, (210, 90, 20), t)


SPEC = P.spec(
    688, "naranja", "folk", ['UN VIOLÍN', 'CON CORNETA', '¡DE METAL!'], 'Se llama', 'una corneta', '¿¡UNA CORNETA!?',
    fondos=[(None, 80), ('Para que', 87), ('La corneta', 110)],
    poses=[(None, 'señala'), ('una corneta', 'susto'), ('Se llama', 'explica'), ('Para que', 'explica'), ('casi no', 'susto'), ('La corneta', 'festeja'), ('Todavia', 'explica'), ('Lo cambiarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se llama', 'Para que', 'AUGUSTUS STROH,', 'AÑO 1899'), ('Para que', 'La corneta', 'SIN MICRÓFONO,', 'NO SE OÍA'), ('La corneta', 'Lo cambiarias', 'EL SONIDO VA', 'DERECHITO')],
    preg=('Lo cambiarias', '¿Lo cambiarías', 'por tu guitarra?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'Para qué', 'c': 'La corneta'})
