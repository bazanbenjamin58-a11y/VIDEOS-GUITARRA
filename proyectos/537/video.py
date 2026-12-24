"""537 Amanda y Manuel existieron de verdad."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=537, nombre='Amanda y Manuel existieron de verdad', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 70),
           texto='¡Amanda y Manuel existieron de verdad! Son los enamorados de la canción de Víctor Jara: ella corre hasta la fábrica, para verlo solo cinco minutos. ¿Y de dónde sacó los nombres? ¡De su mamá y su papá! Y la mamá, Amanda, era cantora: tocaba la guitarra en las bodas del campo. ¿Qué nombres pondrías vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (24, 32, 60)
    P.tit(tp, w, "¡SU MAMÁ Y SU PAPÁ!" if k else "CINCO MINUTOS", AC, m=33 if k else 43)
    if not k:
        tp.rect(28, 82, 452, 362, fill=(190, 206, 226))
        # fábrica
        for i, x in enumerate((262, 312)):
            tp.rect(x, 108, x + 26, 220, fill=(170, 96, 80), outline=B, w=4)
            for q in range(3):
                u = (t * 0.35 + q / 3 + i * 0.17) % 1
                r = 8 + 13 * u
                tp.circle(min(452 - r, x + 13 + 56 * u), max(82 + r, 104 - 16 * u), r, fill=P.lerp3((236, 240, 248), (190, 206, 226), u))
        tp.poly([(214, 344), (214, 214), (274, 180), (274, 214), (334, 180), (334, 214), (394, 180), (394, 214), (452, 180), (452, 344)], fill=(206, 130, 104), outline=B, w=5)
        for i in range(4):
            tp.rect(232 + i * 54, 230, 266 + i * 54, 258, fill=(255, 228, 140), outline=B, w=3)
        tp.rect(342, 272, 406, 344, fill=(80, 60, 66), outline=B, w=4)
        tp.rect(28, 344, 452, 362, fill=(120, 130, 156))
        # reloj con los cinco minutos
        cx, cy = 86, 138
        tp.circle(cx, cy, 45, fill=WHITE, outline=B, w=6)
        a = t * 0.9 % 1
        tp.poly([(cx, cy)] + [(cx + 36 * math.sin(math.radians(q)), cy - 36 * math.cos(math.radians(q))) for q in range(0, 31, 5)], fill=(255, 150, 120))
        for q in range(12):
            tp.circle(cx + 36 * math.sin(q * math.pi / 6), cy - 36 * math.cos(q * math.pi / 6), 2.6, fill=B)
        tp.line([(cx, cy), (cx, cy - 32)], 5, B)
        tp.line([(cx, cy), (cx + 32 * math.sin(math.radians(30 * a)), cy - 32 * math.cos(math.radians(30 * a)))], 3, (220, 50, 50))
        tp.text(160, 118, "5", "arialblack", 44, AC)
        tp.text(170, 154, "MIN", "arialblack", 21, AC)
        # Manuel en el portón
        s = math.sin(t * 9)
        P.figura(tp, 374, 350, 0.72, (70, 110, 170), pelo=(40, 30, 28), brazos=(18, 140 + 14 * s), falda=None, largo=False, pant=(60, 80, 120), borde=B, boca=0.3)
        # Amanda corriendo
        x = 96 + (108 * min(1, max(0, t / TT["x"])) if TT else 50 + 40 * math.sin(t))
        P.figura(tp, x, 352 - 7 * abs(math.sin(t * 9)), 0.86, (226, 74, 86), pelo=(56, 36, 30), brazos=(38 + 26 * s, 38 - 26 * s), codos=(40, 40), falda="corta", borde=B, paso_=11 * s, gira=1, boca=0.4)
        for i in range(16):
            u = (t * 1.4 + i * 0.31) % 1
            a0, b0 = 34 + (i * 71) % 410, 90 + 240 * u
            tp.line([(a0, b0), (a0 - 4, b0 + 13)], 2, (120, 150, 200))
    else:
        tp.rect(28, 82, 452, 362, fill=(214, 228, 246))
        g = 1.2 * math.sin(t * 1.4)
        f = P.giro(240, 218, 1, g)
        tp.poly([f(-176, -128), f(176, -128), f(176, 128), f(-176, 128)], fill=(166, 108, 60), outline=B, w=5)
        tp.poly([f(-160, -112), f(160, -112), f(160, 112), f(-160, 112)], fill=(252, 238, 206), outline=B, w=4)
        tp.poly([f(-157, 40), f(-90, 18), f(0, 34), f(80, 12), f(157, 36), f(157, 109), f(-157, 109)], fill=(190, 206, 140))
        s = math.sin(t * 5)
        P.figura(tp, 160, 318, 0.9, (226, 74, 86), pelo=(56, 36, 30), brazos=(40 * s, 0), boca=0.35 + 0.5 * abs(math.sin(t * 6)), guita="criolla", falda="larga", largo=False, borde=B)
        P.figura(tp, 318, 318, 0.9, (240, 232, 214), pelo=(40, 30, 28), brazos=(16, 16), falda=None, largo=False, pant=(110, 84, 60), sombrero=(200, 160, 100), borde=B)
        for x, s_ in ((160, "AMANDA"), (318, "MANUEL")):
            tp.rect(x - 60, 318, x + 60, 348, fill=AC, outline=B, w=4, r=8)
            tp.text(x, 333, s_, "arialblack", 21, WHITE)
        P.notas(tp, t, 222, 262, 220, 128, 3, AC, 0.9)
        z = 1 + 0.1 * math.sin(t * 6)
        P.corazon(tp, 250, 262, 13 * z, (226, 74, 86))


SPEC = P.spec(
    537, "azul", "folk", ['AMANDA Y', 'MANUEL', 'EXISTIERON'], 'Victor', 'verdad', '¡DE VERDAD!',
    fondos=[(None, 158), ('nombres', 110), ('cantora', 138)],
    poses=[(None, 'señala'), ('verdad', 'susto'), ('Victor', 'explica'), ('nombres', 'explica'), ('mama', 'festeja'), ('pondrias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Victor', 'nombres', 'TE RECUERDO', 'AMANDA'), ('nombres', 'cantora', 'SON LOS NOMBRES', 'DE SUS PADRES'), ('cantora', 'pondrias', 'SU MAMÁ CANTABA', 'CON GUITARRA')],
    preg=('pondrias', '¿Qué nombres', 'pondrías vos?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'nombres'})
