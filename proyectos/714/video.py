"""714 El disco que estaba prohibido grabar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=714, nombre='El disco que estaba prohibido grabar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 78),
           texto='¡Le prohibieron grabar este disco… y lo grabó igual! Milán, mil novecientos dos. Fred Gaisberg buscaba voces para un invento nuevo: el gramófono. Un tenor joven le pidió cien libras por diez arias. Gaisberg preguntó a Londres, y le contestaron: carísimo, te prohibimos grabar. ¡No hizo caso! Las grabó en una tarde, en un hotel. El tenor era Enrico Caruso. ¿Vos hubieras desobedecido?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "n"), 2.3)
    B = (76, 34, 26)
    P.tit(tp, w, ("EL GRAMÓFONO", "DESDE LONDRES…", "¡A GRABAR!")[k], AC, m=44)
    s = math.sin(t * 2.4)
    oro = (244, 190, 80)
    SK = (238, 194, 158)

    def bocina(x, y, e, d, a=0):
        z = P.giro(x, y, e, a)
        q = lambda u, v_: z(d * u, v_)
        tp.poly([q(0, 8), q(0, -8), q(40, -20), q(92, -58), q(92, 58), q(40, 20)], fill=oro, outline=B, w=5 * e)
        tp.poly([q(92 + 19 * math.cos(i * math.pi / 12), 62 * math.sin(i * math.pi / 12)) for i in range(24)], fill=(160, 90, 40), outline=B, w=6 * e)
        for i in (-1, 1):
            tp.line([q(20, i * 6), q(86, i * 30)], 3 * e, (200, 140, 50))
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(226, 190, 140))
        tp.rect(40, 330, 440, 360, fill=(170, 110, 74))
        for i in range(8):
            tp.rect(58 + i * 50, 82, 70 + i * 50, 330, fill=(216, 176, 124))
        P.figura(tp, 116, 354, 1.02, (90, 80, 100), pelo=(90, 60, 44), sombrero=(70, 60, 80), brazos=(22, 70), codos=(4, 20 + 6 * s), boca=0.7, falda=None, largo=False, pant=(60, 54, 70), borde=B)
        tp.rect(46, 300, 96, 348, fill=(150, 90, 56), outline=B, w=5, r=5)
        tp.line([(60, 300), (60, 290), (82, 290), (82, 300)], 5, B)
        tp.rect(210, 318, 384, 354, fill=(150, 90, 56), outline=B, w=5)
        tp.rect(228, 270, 366, 318, fill=(190, 120, 70), outline=B, w=6, r=4)
        tp.ellipse(222, 246, 372, 282, fill=(30, 26, 30), outline=B, w=4)
        tp.ellipse(276, 257, 318, 270, fill=(200, 60, 50))
        q = t * 5
        tp.line([(297 + 24 * math.cos(q), 263 + 6 * math.sin(q)), (297 + 66 * math.cos(q), 263 + 14 * math.sin(q))], 3, (120, 116, 126))
        tp.line([(368, 300), (392, 300), (392, 316)], 6, B)
        tp.line([(330, 258), (336, 226), (318, 214)], 9, B)
        bocina(322, 214, 1.02, 1, -42)
        P.notas(tp, t, 236, 300, 226, 128, 3, (180, 50, 40), 0.85)
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(150, 170, 176))
        z = P.giro(240, 222, 1, -3 + 1.5 * s)
        tp.poly([z(-160, -116), z(160, -116), z(160, 116), z(-160, 116)], fill=(255, 244, 208), outline=B, w=6)
        tp.poly([z(-160, -116), z(160, -116), z(160, -78), z(-160, -78)], fill=(60, 80, 130), outline=B, w=5)
        tp.text(*z(0, -97), "TELEGRAMA", "arialblack", 25, WHITE)
        u = (t / 2.3) % 1 if not TT else min(1, (t - TT["p"]) / 3.4)
        for i, (tx, sz) in enumerate((("MUY CARO.", 32), ("TE PROHIBIMOS", 32), ("GRABAR.", 32))):
            m = int(max(0, min(1, u * 3.2 - i)) * len(tx) + 0.5)
            if m:
                a, b = z(-138, -48 + i * 44)
                tp.text(a, b, tx[:m], "arialblack", sz, (190, 50, 40) if i else B, anchor="lm")
        a, b = z(140, 92)
        tp.text(a, b, "— LONDRES", "arialblack", 20, B, anchor="rm")
    else:
        tp.rect(40, 82, 440, 360, fill=(190, 90, 80))
        tp.rect(40, 334, 440, 360, fill=(120, 60, 50))
        for i in range(6):
            tp.rect(40 + i * 70, 82, 74 + i * 70, 334, fill=(176, 76, 68))
        g = 3 * abs(math.sin(t * 5))
        P.figura(tp, 128, 354, 1.12, (50, 44, 60), pelo=(40, 30, 30), brazos=(40, 74), codos=(20, 26 + 8 * s), boca=1.0, falda=None, largo=False, pant=(50, 44, 60), manga=(50, 44, 60), borde=B)
        tp.poly([(114, 200), (142, 200), (136, 232), (128, 240), (120, 232)], fill=WHITE, outline=B, w=3)
        tp.poly([(116, 200), (128, 206), (140, 200), (140, 212), (128, 206), (116, 212)], fill=(190, 40, 50), outline=B, w=2)
        tp.line([(118, 177), (128, 173), (138, 177)], 5, (40, 30, 30))
        tp.rect(286, 272, 420, 318, fill=(190, 120, 70), outline=B, w=6, r=4)
        tp.rect(296, 318, 410, 356, fill=(150, 90, 56), outline=B, w=5)
        tp.ellipse(290, 250, 416, 282, fill=(30, 26, 30), outline=B, w=4)
        tp.ellipse(334, 260, 372, 272, fill=(200, 60, 50))
        tp.line([(350, 262), (356, 214), (344, 200)], 9, B)
        bocina(348, 200, 1.0, -1, 6)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(160 + 60 * u, 184, 10 + 24 * u, -45, 45, 6, (255, 226, 150))
        tp.text(330, 112, "¡LAAAA!", "arialblack", 32, (255, 236, 190))


SPEC = P.spec(
    714, "lacre", "vals", ['LE PROHIBIERON', 'GRABAR… Y LO', 'GRABÓ IGUAL'], 'Milan', 'grabo igual', '¡PROHIBIDO!',
    fondos=[(None, 91), ('Un tenor', 90), ('El tenor era', 83)],
    poses=[(None, 'señala'), ('grabo igual', 'susto'), ('Milan', 'explica'), ('Un tenor', 'explica'), ('carisimo', 'susto'), ('No hizo', 'festeja'), ('El tenor era', 'festeja'), ('Vos hubieras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Milan', 'pregunto', 'MILÁN, 1902:', 'UN INVENTO NUEVO'), ('pregunto', 'El tenor era', '«CARÍSIMO:', 'PROHIBIDO GRABAR»'), ('El tenor era', 'Vos hubieras', 'EL TENOR ERA', 'ENRICO CARUSO')],
    preg=('Vos hubieras', '¿Vos hubieras', 'desobedecido?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'preguntó', 'n': 'No hizo'})
