"""550 Se mudaron con doscientos cantantes."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=550, nombre='Se mudaron con doscientos cantantes', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 70),
           texto='¡Se mudaron de país, y se llevaron doscientos cantantes! Cuando el pueblo volvió de Babilonia a Jerusalén, alguien anotó todo: setecientos treinta y seis caballos, doscientas cuarenta y cinco mulas… ¡y doscientos cantores y cantoras! El templo seguía destruido, pero música no iba a faltar. ¿Qué no puede faltar en tu mudanza?')


def dibujo(tp, w, h, t, ki):
    B = (62, 24, 26)
    P.tit(tp, w, "LA LISTA DEL VIAJE", AC, m=40)
    tp.rect(40, 210, 446, 358, fill=(250, 214, 160))
    tp.circle(398, 238, 17, fill=(255, 240, 190))
    tp.poly([(40, 330)] + [(40 + i * 10.15, 286 - 15 * math.sin(i * 0.19 + 0.5)) for i in range(41)] + [(446, 330)], fill=(228, 176, 112))
    tp.rect(40, 324, 446, 358, fill=(204, 144, 88))

    def animal(x, y, z, col, camello):
        G = lambda a, b: (x + a * z, y + b * z)
        q = 9 * math.sin(t * 6)
        for a, d in ((-32, 1), (-20, -1), (22, 1), (32, -1)):
            tp.line([G(a, -34), G(a + q * d, 0)], 11 * z, B)
            tp.line([G(a, -34), G(a + q * d, -2)], 6 * z, col)
        lomo = [(-46, -46), (-34, -66), (-20, -70), (-4, -98), (12, -70), (30, -66), (42, -50), (34, -32), (-36, -30)] if camello else [(-46, -48), (-34, -64), (0, -62), (30, -66), (42, -52), (34, -34), (-36, -32)]
        cue = [(32, -46), (50, -58), (56, -96), (66, -106), (86, -98), (84, -88), (70, -86), (62, -50), (44, -36)] if camello else [(28, -48), (48, -92), (60, -100), (82, -78), (76, -68), (62, -74), (46, -42)]
        tp.poly(P.suave([G(*c) for c in cue]), fill=col, outline=B, w=4)
        tp.poly(P.suave([G(*c) for c in lomo]), fill=col, outline=B, w=4)
        for a in ((58, 62) if camello else (54, 64)):
            tp.poly([G(a, -100), G(a + 2, -118), G(a + 8, -98)], fill=col, outline=B, w=2)
        tp.circle(*G(70, -97) if camello else G(66, -85), 2.8, fill=B)
        tp.line([G(-45, -48), G(-55, -30 + q * 0.4)], 5 * z, B)
        tp.poly([G(-22, -72), G(18, -72), G(24, -42), G(-26, -42)], fill=(196, 60, 60), outline=B, w=3)
        tp.line([G(-24, -56), G(21, -56)], 4 * z, (250, 206, 84))
    x = 4 * math.sin(t * 1.2)
    animal(364 + x, 348, 0.8, (222, 166, 104), True)
    animal(262 + x, 350, 0.72, (150, 126, 118), False)
    for i, (a, ro, pi) in enumerate(((86, (90, 130, 180), (222, 170, 130)), (134, (214, 110, 80), (236, 190, 150)), (182, (90, 150, 110), (190, 134, 98)))):
        q = 10 * math.sin(t * 6 + i)
        P.figura(tp, a + x, 354 - 4 * abs(math.sin(t * 6 + i)), 0.62, ro, pelo=((60, 40, 30), (90, 54, 34), (34, 26, 26))[i], piel=pi, brazos=(26 + q, 26 - q), codos=(66, 66), falda="larga", largo=i == 1, faja=(250, 224, 150), panio=(250, 240, 220) if i == 0 else None, barba=(60, 40, 32) if i == 2 else None,
                 boca=0.4 + 0.6 * abs(math.sin(t * 5 + i)), borde=B, paso_=6 * math.sin(t * 6 + i), gira=1)
    P.notas(tp, t, 218, 330, 262, 226, 3, AC, 0.55)
    # la lista
    tp.rect(56, 78, 430, 206, fill=(246, 230, 192), outline=(150, 100, 60), w=4)
    for y in (78, 206):
        tp.rect(46, y - 8, 440, y + 8, fill=(214, 178, 124), outline=(150, 100, 60), w=3, r=8)
    for i, (q, n, s_) in enumerate((("a", "736", "CABALLOS"), ("b", "245", "MULAS"), ("c", "200", "CANTORES"))):
        y = 110 + i * 34
        ve = not TT or t < TT["h"] or t > TT[q] - 0.1
        if ve:
            r_ = 1 + (0.12 * math.exp(-max(0, t - TT[q]) * 4) if TT and t >= TT[q] - 0.1 else 0)
            tp.text(172, y, n, "arialblack", 33 * r_, AC if i == 2 else B, anchor="rm")
            tp.text(190, y, s_, "arialblack", 29 * r_, AC if i == 2 else B, anchor="lm")
        tp.rect(74, y - 10, 94, y + 10, outline=B, w=3, r=3)
        if ve:
            tp.line([(77, y - 1), (83, y + 7), (98, y - 13)], 5, (40, 150, 80))


SPEC = P.spec(
    550, "rojo", "folk", ['SE MUDARON', 'CON DOSCIENTOS', 'CANTANTES'], 'Cuando', 'cantantes', '¡DOSCIENTOS!',
    fondos=[(None, 154), ('caballos', 94), ('El templo', 164)],
    poses=[(None, 'señala'), ('cantantes', 'susto'), ('Cuando', 'explica'), ('setecientos', 'explica'), ('cantoras', 'festeja'), ('en tu', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Cuando', 'setecientos', 'DE BABILONIA', 'A JERUSALÉN'), ('setecientos', 'El templo', 'CABALLOS, MULAS…', '¡Y 200 CANTORES!'), ('El templo', 'Que no', 'ESDRAS 2:65,', 'MÚSICA NO FALTÓ')],
    preg=('Que no', '¿Qué no puede', 'faltar en la tuya?'),
    lado='izq', transicion='persiana', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'h': 'Cuando', 'a': 'setecientos', 'b': 'doscientas', 'c': 'cantores'})
