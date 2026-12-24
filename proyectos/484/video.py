"""484 Tu oído ya sabe intervalos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=484, nombre='Tu oído ya sabe intervalos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 66),
           texto='¡Tu oído ya reconoce intervalos, y no lo sabías! La marcha de la novia arranca con una cuarta. Estrellita, ¿dónde estás?, salta una quinta. Y el Feliz cumpleaños sube apenas un tono. Cantala en tu cabeza, ¡y encontrás la distancia en la guitarra! ¿Qué canción te sirve a vos?')


def dibujo(tp, w, h, t, ki):
    casos = (("CUARTA: DO - FA", "¡AHÍ VIENE LA NOVIA!", 5, (255, 170, 200)), ("QUINTA: DO - SOL", "ESTRELLITA…", 7, (255, 222, 110)), ("UN TONO: DO - RE", "¡QUE LOS CUMPLAS!", 2, (130, 220, 255)))
    k = P.fase(t, TT, ("b", "c"), 3)
    f = ((t - (0, TT.get("b", 3), TT.get("c", 6))[k]) / 3) % 1
    ti, so, st, col = casos[k]
    P.tit(tp, w, ti, col, m=38)
    B = (20, 40, 32)
    nom = ("Do", "", "Re", "", "Mi", "Fa", "", "Sol")
    alto = lambda s: 316 - s * 25
    x = 60
    for s in range(8):
        y = alto(s)
        on0 = s == 0
        on1 = s == st and f > 0.3
        cc = col if (on0 or on1) else (50, 84, 68)
        X = x + s * 31
        tp.rect(X, y, X + 31, 346, fill=cc, outline=B, w=3)
        if nom[s]:
            tp.text(X + 15.5, 333, nom[s], "arialblack", 14 if len(nom[s]) < 3 else 12, B if (on0 or on1) else (170, 200, 180))
    if f < 0.3:
        bx, by = x + 15.5, alto(0) - 17
    elif f < 0.45:
        u = (f - 0.3) / 0.15
        bx = x + 15.5 + 31 * st * u
        by = alto(st * u) - 17 - (24 + 5 * st) * math.sin(math.pi * u)
    else:
        bx, by = x + 15.5 + 31 * st, alto(st) - 17 - 3 * abs(math.sin(t * 6))
    tp.circle(bx, by, 15, fill=col, outline=WHITE, w=4)
    tp.circle(bx - 5, by - 3, 2.5, fill=B)
    tp.circle(bx + 5, by - 3, 2.5, fill=B)
    tp.arc(bx, by + 2, 5, 20, 160, 2.5, B)
    cx, cy = 376, 226
    if k == 0:
        tp.poly(P.suave([(cx - 10, cy - 24), (cx + 10, cy - 24), (cx + 52, cy + 92), (cx - 52, cy + 92)], 4), fill=WHITE, outline=B, w=4)
        for d in (-22, 0, 22):
            tp.line([(cx + d * 0.4, cy + 14), (cx + d, cy + 84)], 3, (220, 224, 232))
        tp.poly(P.suave([(cx - 20, cy - 62), (cx + 20, cy - 62), (cx + 48, cy + 20), (cx - 48, cy + 20)], 4), fill=(236, 242, 250), outline=B, w=3)
        tp.circle(cx, cy - 46, 23, fill=(240, 196, 160), outline=B, w=4)
        tp.poly(P.suave([(cx - 24, cy - 44), (cx - 18, cy - 66), (cx + 18, cy - 66), (cx + 24, cy - 44), (cx, cy - 56)]), fill=(90, 56, 40))
        for d in (-8, 8):
            tp.arc(cx + d, cy - 45, 4, 200, 340, 3, B)
        tp.arc(cx, cy - 37, 6, 20, 160, 3, B)
        for j in range(5):
            q = j * 1.26 + 0.3
            tp.circle(cx + 13 * math.cos(q), cy + 22 + 11 * math.sin(q), 8, fill=((255, 120, 150), (255, 200, 220), (255, 150, 90), (255, 120, 150), (255, 220, 120))[j], outline=B, w=2)
    elif k == 1:
        r = 52 + 4 * math.sin(t * 5)
        pts = [(cx + (r if j % 2 == 0 else r * 0.5) * math.sin(j * math.pi / 5 + 0.08 * math.sin(t * 3)), cy + 6 - (r if j % 2 == 0 else r * 0.5) * math.cos(j * math.pi / 5 + 0.08 * math.sin(t * 3))) for j in range(10)]
        tp.poly(pts, fill=col, outline=B, w=5)
        for d in (-11, 11):
            tp.circle(cx + d, cy + 2, 4, fill=B)
        tp.arc(cx, cy + 10, 9, 15, 165, 4, B)
        for j in range(5):
            tp.circle(330 + (j * 53) % 110, 116 + (j * 31) % 60, 3 + 2 * abs(math.sin(t * 3 + j)), fill=WHITE)
    else:
        tp.rect(cx - 52, cy + 26, cx + 52, cy + 84, fill=(255, 190, 200), outline=B, w=4, r=7)
        tp.poly(P.suave([(cx - 52, cy + 26), (cx + 52, cy + 26), (cx + 46, cy + 44), (cx + 24, cy + 36), (cx + 4, cy + 50), (cx - 18, cy + 36), (cx - 40, cy + 48)]), fill=WHITE, outline=B, w=3)
        tp.rect(cx - 64, cy + 82, cx + 64, cy + 92, fill=(200, 214, 224), outline=B, w=3, r=4)
        for d in (-28, 0, 28):
            tp.rect(cx + d - 5, cy - 12, cx + d + 5, cy + 28, fill=(120, 200, 250), outline=B, w=3)
            tp.poly(P.suave([(cx + d - 7, cy - 18), (cx + d + 2 * math.sin(t * 9 + d), cy - 38), (cx + d + 7, cy - 18), (cx + d, cy - 12)]), fill=(255, 190, 60), outline=(230, 110, 40), w=2)
    tp.text(196 if len(so) > 14 else 170, 98, so, "arialblack", 17, WHITE)


SPEC = P.spec(
    484, "pizarra", "pop", ['TU OÍDO SABE', 'MÁS MÚSICA DE', 'LA QUE CREÉS'], 'novia', 'reconoce', '¡YA LO SABÉS!',
    fondos=[(None, 102), ('Estrellita', 125), ('Canta', 109)],
    poses=[(None, 'señala'), ('reconoce', 'festeja'), ('novia', 'explica'), ('Estrellita', 'explica'), ('encontras', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('novia', 'Estrellita', 'MARCHA DE LA NOVIA:', 'CUARTA'), ('Estrellita', 'cumpleaños', 'ESTRELLITA:', 'QUINTA'), ('cumpleaños', 'Que cancion', 'FELIZ CUMPLEAÑOS:', 'UN TONO')],
    preg=('Que cancion', '¿Qué canción', 'te sirve?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Estrellita', 'c': 'Feliz'})
