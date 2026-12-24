"""527 El Salmo 151 existe."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=527, nombre='El Salmo 151 existe', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 66),
           texto='¡El Salmo ciento cincuenta y uno existe! La mayoría de las Biblias llega hasta el ciento cincuenta, pero la antigua traducción griega trae uno más. Ahí David cuenta que era el más chico de la casa, y que con sus manos se fabricó un instrumento. ¡Y apareció en una cueva del mar Muerto! ¿Te harías tu propia guitarra?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("dav", "cue"), 1.8)
    OS = (30, 58, 46)
    P.tit(tp, w, ("¿150? ¡151!", "HECHO A MANO", "EN UNA CUEVA")[k], COLOR, m=44)
    mad, mad2 = (206, 140, 78), (236, 180, 110)
    if k == 0:
        # rollo con la numeración que pasa de 150 a 151
        tp.rect(96, 104, 384, 346, fill=(244, 232, 200), outline=OS, w=4)
        for y in (104, 346):
            tp.rect(80, y - 13, 400, y + 13, fill=mad, outline=OS, w=4, r=12)
            for x in (70, 410):
                tp.circle(x, y, 12, fill=mad2, outline=OS, w=4)
        u = P.paso(t, TT, "gri", dur=0.6) if TT else smooth(min(1, (t % 1.8) / 0.9))
        for i, n in enumerate(("149", "150", "151")):
            y = 160 + i * 56
            if i == 2:
                if u > 0.02:
                    z = 1 + 0.08 * math.sin(t * 7)
                    tp.rect(118, y - 24, 118 + 244 * u, y + 24, fill=(230, 110, 50), r=8)
                    if u > 0.8:
                        tp.text(182, y, "151", "arialblack", 36 * z, WHITE)
                        for e in range(3):
                            tp.line([(236, y - 12 + e * 12), (330 + 12 * ((e * 2) % 3) / 2, y - 12 + e * 12)], 5, (255, 224, 190))
            else:
                tp.text(182, y, n, "arialblack", 32, (110, 80, 50))
                for e in range(3):
                    tp.line([(236, y - 12 + e * 12), (324 + 14 * ((e + i) % 3) / 2, y - 12 + e * 12)], 4, (176, 150, 110))
    elif k == 1:
        # David arma la lira pieza por pieza
        v_ = ((t - TT["dav"]) / max(1.0, TT["cue"] - TT["dav"]) * 1.25) if TT else (t % 1.8) / 1.5
        v_ = max(0, min(1, v_))
        tp.rect(40, 326, 440, 346, fill=mad, outline=OS, w=4)
        for x in (76, 404):
            tp.rect(x - 9, 346, x + 9, 362, fill=(150, 98, 54), outline=OS, w=3)
        cx, cy = 300, 324

        def pz(i):
            return smooth(max(0, min(1, v_ * 5.2 - i)))
        a = pz(0)
        tp.poly([(cx + p * 1.2, cy + q * 1.2 - 130 * (1 - a)) for p, q in P.suave([(-58, 0), (-66, -42), (-30, -62), (30, -62), (66, -42), (58, 0)])], fill=mad2, outline=OS, w=5) if a > 0 else None
        for i, d in ((1, -1), (2, 1)):
            a = pz(i)
            if a > 0:
                o = 120 * (1 - a) * d
                pts = [(cx + d * 48 + o, cy - 66), (cx + d * 82 + o, cy - 130), (cx + d * 62 + o, cy - 204)]
                tp.line(P.suave(pts + pts[::-1])[:13], 20, OS)
                tp.line(P.suave(pts + pts[::-1])[:13], 12, mad)
        a = pz(3)
        if a > 0:
            y = cy - 200 - 60 * (1 - a)
            tp.line([(cx - 84, y), (cx + 84, y)], 19, OS)
            tp.line([(cx - 82, y), (cx + 82, y)], 11, mad2)
        a = pz(4)
        for i in range(7):
            if a * 7 > i:
                am = 3 * math.sin(t * 38 + i)
                x = cx - 45 + i * 15
                tp.line([(x, cy - 198), ((x + cx - 27 + i * 9) / 2 + am, cy - 120), (cx - 27 + i * 9, cy - 42)], 3, WHITE)
        if v_ > 0.95:
            P.notas(tp, t, 380, 430, 200, 100, 3, COLOR, 0.8)
        # David, chico
        x, y = 112, 326
        g = abs(math.sin(t * 8)) if v_ < 0.95 else 0
        P.monigote(tp, x, y, 1.14, (220, 110, 80), pelo=(150, 78, 40), brazos=(24, 86 - 46 * g), boca=0, pant=(150, 98, 54))
        q = math.radians(86 - 46 * g)
        hx, hy = x + 1.14 * (18 + 36 * math.sin(q)), y - 1.14 * 84 + 1.14 * 36 * math.cos(q)
        f = P.giro(hx, hy, 1, 40 - 50 * g)
        tp.line([f(0, 4), f(0, -40)], 9, OS)
        tp.line([f(0, 4), f(0, -40)], 5, mad2)
        tp.poly([f(-16, -50), f(16, -50), f(16, -34), f(-16, -34)], fill=(190, 196, 206), outline=OS, w=3)
    else:
        # la cueva con las vasijas
        tp.poly(P.suave([(60, 346), (74, 220), (130, 128), (240, 100), (350, 128), (406, 220), (420, 346)]), fill=(150, 112, 78), outline=TIZA, w=4)
        tp.poly(P.suave([(112, 344), (124, 246), (170, 172), (240, 150), (310, 172), (356, 246), (368, 344)]), fill=(44, 34, 34), outline=TIZA, w=3)
        lx = 240 + 60 * math.sin(t * 1.6)
        tp.poly([(240, 164), (lx - 66, 342), (lx + 66, 342)], fill=(92, 74, 52))
        for i, (x, s) in enumerate(((166, 0.86), (316, 0.9), (240, 1.12))):
            y = 342
            tp.poly(P.suave([(x - 22 * s, y), (x - 36 * s, y - 44 * s), (x - 24 * s, y - 88 * s), (x - 15 * s, y - 98 * s), (x + 15 * s, y - 98 * s), (x + 24 * s, y - 88 * s), (x + 36 * s, y - 44 * s), (x + 22 * s, y)]), fill=(206, 130, 84), outline=OS, w=4)
            tp.line([(x - 31 * s, y - 62 * s), (x + 31 * s, y - 62 * s)], 5, (236, 176, 120))
            if i == 2:
                sb = 26 + 8 * math.sin(t * 2.4)
                tp.rect(x - 14, y - 110 - sb, x + 14, y - 100, fill=(244, 232, 200), outline=OS, w=3)
                for e in range(3):
                    tp.line([(x - 8, y - 104 - sb + e * 9), (x + 8, y - 104 - sb + e * 9)], 2.4, (150, 116, 80))
                P.rayos(tp, x, y - 126, 40, 54, 12, COLOR, t, 5)
            else:
                tp.ellipse(x - 18 * s, y - 106 * s, x + 18 * s, y - 92 * s, fill=(180, 104, 66), outline=OS, w=3)


SPEC = P.spec(
    527, "pizarra", "folk", ['EL SALMO 151', 'EXISTE Y HABLA', 'DE UN LUTHIER'], 'La mayoria', 'existe', '¡151!',
    fondos=[(None, 107), ('David', 159), ('cueva', 122)],
    poses=[(None, 'señala'), ('existe', 'susto'), ('La mayoria', 'explica'), ('David', 'explica'), ('cueva', 'festeja'), ('harias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La mayoria', 'David', 'ESTÁ EN LA ANTIGUA', 'BIBLIA GRIEGA'), ('David', 'aparecio', '«MIS MANOS HICIERON', 'UN INSTRUMENTO»'), ('aparecio', 'harias', 'Y EN UNA CUEVA', 'DEL MAR MUERTO')],
    preg=('harias', '¿Te harías tu', 'propia guitarra?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'gri': 'griega', 'dav': 'David', 'cue': 'cueva'})
