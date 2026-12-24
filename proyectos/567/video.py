"""567 La zamba prohibida que pidió el público."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=567, nombre='La zamba prohibida que pidió el público', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 62),
           texto='¡El autor de Zamba de mi esperanza era un empresario, no un músico! El mendocino Luis Profili la firmó con otro nombre. Después, la dictadura la prohibió. Pero en Cosquín, en enero de mil novecientos setenta y ocho, la gente se la pidió a gritos a Jorge Cafrune. ¡Y él la cantó igual! ¿Vos te la sabés entera?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "c"), 2.2)
    B = (58, 32, 20)
    P.tit(tp, w, ("¿QUIÉN LA ESCRIBIÓ?", "¡SHHH! PROHIBIDA", "¡Y LA CANTÓ!")[k], AC, m=38)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(250, 220, 160))
        tp.poly([(28, 236), (96, 150), (150, 206), (222, 128), (300, 216), (372, 160), (452, 226), (452, 300), (28, 300)], fill=(176, 150, 170))
        for x, y in ((96, 150), (222, 128), (372, 160)):
            tp.poly([(x, y), (x + 21, y + 24), (x + 7, y + 19), (x - 4, y + 27), (x - 19, y + 24)], fill=WHITE)
        for r in range(3):
            for i in range(9):
                x, y = 46 + i * 48 + (r % 2) * 14, 262 + r * 13
                if x < 440:
                    tp.circle(x, y, 9, fill=(110, 150, 80))
        tp.rect(28, 300, 452, 360, fill=(160, 104, 66), outline=B, w=4)
        s = math.sin(t * 6)
        P.monigote(tp, 124, 302, 1.18, (60, 66, 90), pelo=(80, 60, 50), brazos=(20, 40), borde=B)
        tp.poly([(118, 218), (130, 218), (127, 256), (124, 262), (121, 256)], fill=(200, 60, 50), outline=B, w=2)
        z = P.giro(312, 262, 1, 4)
        tp.poly([z(-118, -62), z(118, -62), z(118, 74), z(-118, 74)], fill=(255, 250, 234), outline=B, w=5)
        tp.text(*z(0, -40), "ZAMBA DE MI ESPERANZA", "arialblack", 14, B)
        for i in range(3):
            tp.line([z(-98, -16 + i * 15), z(96 - i * 22, -16 + i * 15)], 3, (200, 180, 150))
        tp.text(*z(-66, 46), "FIRMA:", "arialblack", 13, (150, 120, 90))
        n = min(1, (t % 2.2) / 1.1) if not TT else min(1, max(0, (t - TT["f"]) / 0.9))
        m_ = "L. H. MORALES"[:int(13 * n + 0.01)]
        if m_:
            tp.text(*z(-34, 47), m_, "arialblack", 17, (40, 70, 170), anchor="lm")
        px, py = z(-30 + 134 * n, 38)
        tp.line([(px, py), (px + 22 + 3 * s, py - 36)], 7, B)
        tp.line([(px, py), (px + 22 + 3 * s, py - 36)], 3.5, (60, 110, 200))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(120, 110, 110))
        for i in range(12):
            tp.rect(28 + i * 36, 82, 28 + i * 36 + 18, 360, fill=(130, 120, 120)) if i < 11 else None
        z = P.giro(240, 220, 1, -3 + math.sin(t * 2))
        P.disco(tp, 240, 218, 112, (240, 150, 60), t, 0.25)
        tp.text(240, 205, "ZAMBA DE MI", "arialblack", 9.6, B)
        tp.text(240, 224, "ESPERANZA", "arialblack", 11.5, B)
        u = 1 + 0.5 * max(0, 1 - ((t - TT["p"]) if TT else (t % 2.2)) / 0.22)
        z = P.giro(240, 222, u, -2)
        tp.poly([z(-168, -34), z(168, -34), z(168, 34), z(-168, 34)], fill=(255, 246, 236), outline=(206, 40, 36), w=9)
        tp.text(*z(0, 0), "PROHIBIDA", "arialblack", 45 * u, (206, 40, 36))
    else:
        tp.rect(28, 82, 452, 360, fill=(44, 40, 90))
        for i in range(20):
            tp.circle(40 + (i * 83) % 400, 90 + (i * 37) % 100, 1.8, fill=(240, 236, 210))
        for x, d in ((64, 1), (416, -1)):
            tp.poly([(x - 7, 88), (x + 7, 88), (240 + d * 60 + 26, 306), (240 + d * 60 - 60, 306)], fill=(70, 62, 124))
        tp.rect(116, 90, 364, 124, fill=(240, 120, 50), outline=B, w=4, r=8)
        tp.text(240, 107, "COSQUÍN 1978", "arialblack", 24, WHITE)
        tp.rect(28, 300, 452, 322, fill=(170, 110, 70), outline=B, w=4)
        s = math.sin(t * 4)
        P.figura(tp, 240, 310, 0.78, (150, 50, 40), pelo=(36, 28, 26), brazos=(0, 0), boca=0.4 + 0.6 * abs(math.sin(t * 5)), barba=(36, 28, 26), falda=None, largo=False, pant=(40, 36, 50), sombrero=(50, 40, 40), guita="criolla", borde=B)
        P.notas(tp, t, 50, 130, 150, 270, 3, (255, 214, 110), 1.0)
        P.notas(tp, t + 1.5, 350, 430, 150, 270, 3, (255, 214, 110), 1.0)
        for i in range(11):
            x = 48 + i * 38.4
            y = 356 - 6 * abs(math.sin(t * 6 + i * 1.1))
            tp.circle(x, y - 14, 13, fill=((90, 60, 50), (50, 36, 40), (120, 80, 50))[i % 3], outline=B, w=3)
            for d in (-1, 1):
                tp.line([(x + d * 11, y - 2), (x + d * 15, y - 32)], 6, (226, 176, 140))


SPEC = P.spec(
    567, "naranja", "folk", ['LA ZAMBA', 'PROHIBIDA…', '¡Y LA CANTÓ!'], 'mendocino', 'empresario', '¿¡UN EMPRESARIO!?',
    fondos=[(None, 97), ('Cosquin', 103), ('Jorge', 93)],
    poses=[(None, 'señala'), ('empresario', 'susto'), ('mendocino', 'explica'), ('prohibio', 'explica'), ('canto igual', 'festeja'), ('Vos te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('mendocino', 'la dictadura', 'LUIS PROFILI,', 'CON SEUDÓNIMO'), ('la dictadura', 'Jorge', 'PROHIBIDA POR', 'LA DICTADURA'), ('Jorge', 'Vos te', 'JORGE CAFRUNE,', 'COSQUÍN 1978')],
    preg=('Vos te', '¿Te la sabés', 'entera?'),
    lado='der', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'f': 'firmo', 'p': 'prohibio', 'c': 'Jorge'})
