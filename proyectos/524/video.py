"""524 Lo que decían los cascabeles de los caballos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=524, nombre='Lo que decían los cascabeles de los caballos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 64),
           texto='¡La Biblia dice qué iban a tener escrito los cascabeles de los caballos! El profeta Zacarías imaginó un día en que iban a llevar grabado: Santidad al Señor. ¡Son las mismas palabras que el sumo sacerdote usaba en la frente, en una lámina de oro! Lo más común, tan especial como lo sagrado. ¿Qué le grabarías a tu guitarra?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.5)
    B = (38, 30, 30)
    P.tit(tp, w, "SANTIDAD AL SEÑOR", AC, m=36)
    tp.rect(42, 82, 446, 360, fill=(206, 236, 232))
    oro, os_ = (246, 196, 76), (206, 146, 40)

    def cascabel(x, y, r, a):
        f = P.giro(x, y, 1, a)
        tp.arc(*f(0, r * 0.12), r * 0.32, 180 + a, 360 + a, 5, B)
        cc = f(0, r * 1.18)
        tp.circle(cc[0], cc[1], r, fill=oro, outline=B, w=4)
        tp.line([f(-r * 0.86, r * 1.3), f(r * 0.86, r * 1.3)], 4, os_)
        tp.line([f(0, r * 1.36), f(0, r * 2.0)], 5, B)
        tp.circle(*f(0, r * 1.5), r * 0.17, fill=B)
        tp.circle(*f(-r * 0.36, r * 0.8), r * 0.18, fill=(255, 236, 170))
    if c <= 0.5:
        m = 3 * math.sin(t * 3)
        h = lambda a, b: (a + 34, b + (m if b < 270 else 0))
        cu = (166, 104, 62)
        tp.poly(P.suave([h(250, 100), h(330, 150), h(372, 250), h(388, 354), h(330, 330), h(318, 240), h(274, 150)]), fill=(70, 44, 36), outline=B, w=4)
        tp.poly([h(262, 122), h(278, 84), h(290, 128)], fill=(140, 84, 50), outline=B, w=4)
        tp.poly(P.suave([h(224, 122), h(262, 112), h(296, 144), h(326, 220), h(342, 300), h(346, 356), h(212, 356), h(228, 306), h(222, 256), h(190, 268), h(158, 288), h(124, 288), h(108, 264), h(118, 236), h(168, 176)]), fill=cu, outline=B, w=5)
        tp.poly([h(226, 126), h(236, 82), h(254, 122)], fill=cu, outline=B, w=4)
        tp.poly(P.suave([h(230, 108), h(258, 104), h(246, 138), h(214, 168), h(218, 138)]), fill=(70, 44, 36), outline=B, w=3)
        tp.poly(P.suave([h(106, 262), h(118, 238), h(140, 246), h(150, 272), h(134, 288), h(114, 284)]), fill=(196, 140, 104))
        tp.ellipse(h(0, 0)[0] + 120, h(0, 250)[1], h(0, 0)[0] + 130, h(0, 262)[1], fill=B)
        tp.line([h(118, 280), h(148, 274)], 4, B)
        par = (t % 3.4) > 3.2
        ex, ey = h(204, 172)
        if par:
            tp.line([(ex - 8, ey), (ex + 8, ey)], 4, B)
        else:
            tp.ellipse(ex - 8, ey - 8, ex + 8, ey + 8, fill=B)
            tp.circle(ex - 3, ey - 3, 2.6, fill=WHITE)
        for a, b in ((h(156, 188), h(188, 266)), (h(214, 126), h(230, 252)), (h(174, 214), h(222, 212))):
            tp.line([a, b], 10, B)
            tp.line([a, b], 5, (200, 60, 60))
        ba = [(232 + i * 22 + 34, 292 + 20 * math.sin(math.pi * i / 5) - i * 3) for i in range(6)]
        tp.line(ba, 13, B)
        tp.line(ba, 7, (200, 60, 60))
        for i, (x, y) in enumerate(ba[:-1]):
            cascabel(x + 11, y + 4, 13, 16 * math.sin(t * 7 + i * 0.9))
        # el cascabel de cerca
        z = P.giro(114, 128, 1, 7 * math.sin(t * 3.4))
        cx, cy = z(0, 62)
        tp.arc(*z(0, 8), 13, 180, 360, 7, B)
        tp.circle(cx, cy, 57, fill=oro, outline=B, w=5)
        tp.line([z(-56, 74), z(56, 74)], 5, os_)
        tp.line([z(0, 80), z(0, 114)], 7, B)
        tp.circle(*z(0, 86), 7, fill=B)
        tp.text(*z(0, 40), "SANTIDAD", "arialblack", 14, B)
        tp.text(*z(0, 58), "AL SEÑOR", "arialblack", 14.5, B)
        for d in (-1, 1):
            for r in (0, 11):
                tp.arc(cx, cy, 66 + r, -18 + (180 if d < 0 else 0), 18 + (180 if d < 0 else 0), 4, AC)
    else:
        x, y = 244, 236 + 2 * math.sin(t * 2)
        P.rayos(tp, x, y - 43, 102, 116, 20, (250, 200, 80), t, 6)
        tp.poly([(x - 128, 360), (x - 104, 322), (x - 40, 304), (x + 40, 304), (x + 104, 322), (x + 128, 360)], fill=(60, 110, 190), outline=B, w=5)
        tp.circle(x, y, 80, fill=(214, 160, 118), outline=B, w=5)
        tp.poly(P.suave([(x - 80, y + 2), (x - 66, y + 74), (x, y + 116), (x + 66, y + 74), (x + 80, y + 2), (x + 34, y + 38), (x - 34, y + 38)]), fill=(80, 58, 50), outline=B, w=4)
        tp.poly(P.suave([(x - 24, y + 52), (x, y + 47), (x + 24, y + 52), (x, y + 64)]), fill=(200, 100, 90), outline=B, w=3)
        for d in (-1, 1):
            tp.ellipse(x + d * 30 - 9, y - 6, x + d * 30 + 9, y + 14, fill=WHITE, outline=B, w=3)
            tp.circle(x + d * 30, y + 4, 5, fill=B)
            tp.line([(x + d * 16, y - 12), (x + d * 44, y - 14)], 6, (80, 58, 50))
        tp.poly(P.suave([(x - 88, y - 26), (x - 84, y - 92), (x, y - 118), (x + 84, y - 92), (x + 88, y - 26), (x, y - 36)]), fill=(246, 244, 238), outline=B, w=5)
        for i in range(3):
            tp.arc(x, y + 60 + i * 26, 142 + i * 10, 236, 304, 3, (206, 204, 210))
        tp.rect(x - 86, y - 62, x + 86, y - 24, fill=oro, outline=B, w=5, r=5)
        tp.text(x, y - 43, "SANTIDAD AL SEÑOR", "arialblack", 14, B)


SPEC = P.spec(
    524, "turquesa", "folk", ['¿QUÉ DECÍAN LOS', 'CASCABELES DE', 'LOS CABALLOS?'], 'Zacarias', 'cascabeles', '¡TILÍN!',
    fondos=[(None, 94), ('grabado', 164), ('sumo', 153)],
    poses=[(None, 'señala'), ('cascabeles', 'susto'), ('Zacarias', 'explica'), ('mismas', 'festeja'), ('comun', 'explica'), ('grabarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Zacarias', 'mismas', 'ZACARÍAS 14:20,', 'EN LOS CASCABELES'), ('mismas', 'comun', 'IGUAL QUE EL', 'SUMO SACERDOTE'), ('comun', 'grabarias', 'LO COMÚN TAMBIÉN', 'ES ESPECIAL')],
    preg=('grabarias', '¿Qué grabarías', 'en tu guitarra?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'mismas palabras'})
