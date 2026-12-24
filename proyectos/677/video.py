"""677 El guitarrón mexicano."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=677, nombre='El guitarrón mexicano', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 72),
           texto='¡Esta guitarra gigante es el bajo del mariachi, y no se enchufa! Es el guitarrón. Tiene seis cuerdas, y esa panza enorme hace de parlante. ¿El truco? Se tiran dos cuerdas a la vez, la misma nota en octavas: una grave y una aguda. ¡Así se escucha entre trompetas y violines! ¿Te animás a cargarlo toda la noche?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("o", "e"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡QUÉ PANZA!", "LA MISMA, DOS VECES", "¡BUM, BUM!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def guitarron(z, e):
        tp.poly([z(-15, -70), z(15, -70), z(12, -176), z(-12, -176)], fill=(80, 46, 30), outline=B, w=5 * e)
        tp.poly([z(-14, -174), z(14, -174), z(20, -216), z(-20, -216)], fill=(120, 70, 44), outline=B, w=5 * e)
        for i in range(3):
            for d in (-1, 1):
                tp.circle(*z(d * 24, -182 - i * 13), 5 * e, fill=(230, 226, 214), outline=B, w=2 * e)
        tp.poly(P.suave([z(0, 84), z(62, 70), z(88, 24), z(64, -14), z(52, -34), z(48, -62), z(22, -80), z(-22, -80), z(-48, -62), z(-52, -34), z(-64, -14), z(-88, 24), z(-62, 70)]), fill=(232, 178, 104), outline=B, w=7 * e)
        tp.circle(*z(0, -22), 23 * e, fill=(80, 40, 30), outline=(170, 90, 50), w=5 * e)
        tp.line([z(-30, 42), z(30, 42)], 11 * e, (80, 46, 30))
        for i in range(6):
            v_ = 1.5 * math.sin(t * 26 + i) if i in (1, 4) else 0
            tp.line([z(-12.5 + i * 5, 42), z(-12.5 + i * 5 + v_, -40), z(-8 + i * 3.2, -174)], 1.8 * e, (252, 246, 230))

    def manga(pts, e, piel=(196, 138, 98)):
        tp.line(list(pts), 27 * e, B)
        tp.line(list(pts), 18 * e, (62, 48, 68))
        tp.circle(*pts[-1], 11 * e, fill=piel, outline=B, w=4 * e)

    def sombrero(x, y, e, c=(60, 36, 60), c2=(255, 206, 90)):
        tp.poly([(x - 21 * e, y), (x - 13 * e, y - 44 * e), (x + 13 * e, y - 44 * e), (x + 21 * e, y)], fill=c, outline=B, w=5 * e)
        tp.ellipse(x - 62 * e, y - 13 * e, x + 62 * e, y + 11 * e, fill=c, outline=B, w=5 * e)
        tp.ellipse(x - 50 * e, y - 8 * e, x + 50 * e, y + 5 * e, outline=c2, w=3 * e)
        tp.line([(x - 18 * e, y - 13 * e), (x + 18 * e, y - 13 * e)], 5 * e, c2)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 220, 160))
        for i in range(9):
            x = 60 + i * 46
            tp.line([(x - 23, 88), (x + 23, 88)], 2, B)
            tp.poly([(x - 17, 90), (x + 17, 90), (x + 17, 108), (x, 116 + 2 * math.sin(t * 4 + i)), (x - 17, 108)], fill=((230, 70, 110), (90, 180, 170), (250, 180, 60), (130, 90, 190))[i % 4])
        tp.rect(44, 326, 446, 360, fill=(200, 130, 90))
        P.figura(tp, 176, 354, 1.0, (40, 30, 44), pelo=(30, 22, 24), piel=(196, 138, 98), brazos=(-30, -30), codos=(-30, -30), boca=0.9, falda=None, largo=False, pant=(40, 30, 44), borde=B)
        sombrero(176, 354 - 184, 0.86)
        g_ = P.giro(222, 268, 0.88, 62 + 2 * s)
        guitarron(g_, 0.88)
        q = 7 * math.sin(t * 8)
        manga(((150, 218), (118, 268), (196, 270 + q)), 1.0)
        manga(((204, 214), (262, 232), g_(-6, -128)), 1.0)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(348, 296, 18 + 36 * u, -40, 60, 6, (220, 60, 50))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(232, 178, 104))
        tp.circle(300, 230, 96, fill=(80, 40, 30), outline=(170, 90, 50), w=12)
        g = max(0, math.sin(t * 4))
        for i in range(6):
            y = 130 + i * 40
            on = i in (1, 4)
            v_ = 10 * math.sin(t * 40) * (1 - g) if on else 0
            c = (255, 236, 120) if on else (240, 232, 214)
            th = (9, 8, 7, 5.6, 4.6, 4)[i]
            tp.line([(52, y), (300, y + v_ - (15 * g if on and i == 1 else -15 * g if on else 0) * -1), (438, y)], th + 3, B)
            tp.line([(52, y), (300, y + v_ - (15 * g if on and i == 1 else -15 * g if on else 0) * -1), (438, y)], th, c)
        for i, y in ((1, 170), (4, 290)):
            d = 1 if i == 1 else -1
            yy = y + 15 * g * d
            tp.line([(420, yy - 30 * d + 14), (350, yy - 22 * d), (306, yy - 9 * d)], 30, B)
            tp.line([(420, yy - 30 * d + 14), (350, yy - 22 * d), (306, yy - 9 * d)], 22, (196, 138, 98))
        for y, n, m_ in ((170, "LA", "GRAVE"), (290, "LA", "AGUDA")):
            tp.rect(60, y - 25, 170, y + 25, fill=WHITE, outline=B, w=5, r=10)
            tp.text(115, y - 6, n, "arialblack", 26, (200, 40, 40))
            tp.text(115, y + 14, m_, "arialblack", 14, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(96, 100, 170))
        for i in range(14):
            tp.circle(58 + (i * 67) % 380, 92 + (i * 31) % 70, 2, fill=WHITE)
        tp.rect(44, 326, 446, 360, fill=(120, 80, 70))
        P.figura(tp, 108, 354, 0.86, (40, 30, 44), pelo=(30, 22, 24), piel=(196, 138, 98), brazos=(-115, 98), codos=(-5, 70), boca=0.2, falda=None, largo=False, pant=(40, 30, 44), borde=B)
        P.trompeta(tp, 108 + 92, 354 - 139, 0.62, (255, 206, 70), B, -7)
        sombrero(108, 354 - 158, 0.66)
        P.figura(tp, 254, 354, 0.86, (40, 30, 44), pelo=(30, 22, 24), piel=(160, 104, 72), brazos=(-30, -30), codos=(-30, -30), boca=0.9, falda=None, largo=False, pant=(40, 30, 44), borde=B)
        sombrero(254, 354 - 158, 0.66)
        g_ = P.giro(280, 286, 0.58, 58 + 2 * s)
        guitarron(g_, 0.58)
        manga(((234, 240), (212, 276), (262, 284 + 5 * math.sin(t * 8))), 0.78, (160, 104, 72))
        manga(((274, 238), (306, 256), g_(-6, -120)), 0.78, (160, 104, 72))
        P.figura(tp, 384, 354, 0.86, (40, 30, 44), pelo=(30, 22, 24), piel=(196, 138, 98), brazos=(-60, 60), codos=(-30, 60), boca=0.5, falda=None, largo=False, pant=(40, 30, 44), borde=B)
        z = P.giro(392, 226, 0.5, 76)
        tp.poly(P.suave([z(0, 44), z(24, 34), z(26, 12), z(13, 0), z(20, -16), z(14, -34), z(0, -40), z(-14, -34), z(-20, -16), z(-13, 0), z(-26, 12), z(-24, 34)]), fill=(200, 110, 60), outline=B, w=3)
        tp.poly([z(-4, -38), z(4, -38), z(4, -84), z(-4, -84)], fill=(70, 40, 30), outline=B, w=2)
        a = 10 * math.sin(t * 7)
        tp.line([(364 + a, 184), (416 + a, 262)], 4, (250, 236, 200))
        sombrero(384, 354 - 158, 0.56)
        r = 5 * abs(math.sin(t * 5))
        tp.text(262, 128, "¡BUM!", "arialblack", 33 + r, (255, 206, 90))


SPEC = P.spec(
    677, "rojo", "folk", ['ES EL BAJO', 'DEL MARIACHI Y', 'NO SE ENCHUFA'], 'Es el guitarron', 'no se enchufa', '¿¡SIN CABLE!?',
    fondos=[(None, 116), ('El truco', 80), ('Asi se', 100)],
    poses=[(None, 'señala'), ('no se enchufa', 'susto'), ('Es el guitarron', 'explica'), ('panza', 'explica'), ('El truco', 'explica'), ('Asi se', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es el guitarron', 'El truco', 'SU PANZA ES', 'EL PARLANTE'), ('El truco', 'Asi se', 'DOS CUERDAS', 'A LA VEZ'), ('Asi se', 'Te animas', 'ENTRE TROMPETAS', 'Y VIOLINES')],
    preg=('Te animas', '¿Te animás a cargarlo', 'toda la noche?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'o': 'El truco', 'e': 'Así se esc'})
