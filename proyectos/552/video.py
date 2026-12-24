"""552 El brazo que Les Paul pidió dejar doblado."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=552, nombre='El brazo que Les Paul pidió dejar doblado', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='¡Este guitarrista pidió que le dejaran el brazo doblado para siempre! En mil novecientos cuarenta y ocho, Les Paul chocó en una ruta helada, y se destrozó el codo. No iba a moverlo nunca más. Entonces pidió que se lo fijaran en el ángulo justo para sostener la guitarra. ¿Vos qué harías?')


def dibujo(tp, w, h, t, ki):
    B = (18, 32, 60)
    f = P.fase(t, TT, ("x", "x"), 2.4) and 1
    P.tit(tp, w, "¡ASÍ, DOCTOR!" if f else "¿EN QUÉ ÁNGULO?", AC, m=42)
    tp.rect(28, 82, 452, 360, fill=(20, 42, 78))
    for i in range(1, 9):
        tp.line([(28 + i * 47, 84), (28 + i * 47, 358)], 1.5, (32, 60, 104))
    for i in range(1, 6):
        tp.line([(30, 82 + i * 46), (450, 82 + i * 46)], 1.5, (32, 60, 104))
    q = min(1, max(0, (t - TT["x"]) / 0.6)) if TT else f
    a = math.radians((-13 + 31 * math.sin(t * 2.2)) * (1 - q) - 26 * q)
    hx, hy, cx, cy = 104, 122, 172, 262
    mx, my = cx + 168 * math.cos(a), cy + 168 * math.sin(a)
    if q > 0:
        z = P.giro(308, 238, 0.62 * q, 62)
        cu = P.suave([z(-34, -96), z(-78, -86), z(-92, -40), z(-66, 0), z(-96, 50), z(-92, 116), z(-40, 146), z(40, 146), z(92, 116), z(96, 50), z(66, 0), z(92, -40), z(78, -86), z(34, -96)])
        tp.poly(cu, fill=(30, 76, 128), outline=(110, 200, 255), w=4)
        tp.poly([z(-14, -92), z(14, -92), z(11, -240), z(-11, -240)], fill=(30, 76, 128), outline=(110, 200, 255), w=4)
        tp.circle(*z(0, 14), 26 * q, fill=(20, 42, 78), outline=(110, 200, 255), w=4)
        for i in range(4):
            tp.line([z(-7 + i * 4.6, 92), z(-6 + i * 4, -238)], 1.6, (170, 224, 255))
    for x0, y0, x1, y1, g in ((hx, hy, cx, cy, 66), (cx, cy, mx, my, 54)):
        tp.line([(x0, y0), (x1, y1)], g, (58, 98, 150))
        tp.circle(x0, y0, g / 2, fill=(58, 98, 150))
        tp.circle(x1, y1, g / 2, fill=(58, 98, 150))
    H = (226, 240, 252)
    nx, ny = -math.sin(a), math.cos(a)
    tp.line([(hx, hy), (cx, cy)], 21, H)
    tp.circle(hx - 7, hy - 4, 16, fill=H)
    tp.circle(hx + 9, hy - 4, 13, fill=H)
    for d in (-9, 9):
        tp.line([(cx + nx * d, cy + ny * d), (mx + nx * d * 0.9, my + ny * d * 0.9)], 11, H)
    for i in range(4):
        d = -18 + i * 12
        p0 = (mx + nx * d * 0.7, my + ny * d * 0.7)
        p1 = (p0[0] + 26 * math.cos(a) + nx * d * 0.2, p0[1] + 26 * math.sin(a) + ny * d * 0.2)
        p2 = (p1[0] + 20 * math.cos(a + 0.5 * q), p1[1] + 20 * math.sin(a + 0.5 * q))
        tp.line([p0, p1], 9, H)
        tp.line([p1, p2], 7, H)
        tp.circle(*p1, 5.5, fill=(150, 186, 220))
    tp.circle(cx, cy, 19, fill=H, outline=(150, 186, 220), w=3)
    if q < 1:
        for i in range(3):
            an = 0.6 + i * 1.9
            tp.line([(cx + 5 * math.cos(an), cy + 5 * math.sin(an)), (cx + 13 * math.cos(an + 0.5), cy + 13 * math.sin(an + 0.5)), (cx + 21 * math.cos(an), cy + 21 * math.sin(an))], 4, (232, 70, 66))
        P.rayos(tp, cx, cy, 30, 44, 9, (255, 110, 96), t, 5)
        tp.text(392, 128, "?", "arialblack", 62 + 6 * math.sin(t * 5), (255, 214, 90))
    else:
        for i in (0, 1):
            tp.circle(cx + (8 if i else -8), cy + (7 if i else -7), 4.5, fill=(255, 214, 90), outline=B, w=2)
        a0 = math.degrees(math.atan2(hy - cy, hx - cx))
        tp.arc(cx, cy, 62, a0, math.degrees(a), 5, (255, 214, 90))
        tp.rect(196, 130, 296, 176, fill=(255, 214, 90), outline=B, w=4, r=12)
        tp.text(246, 153, "≈ 90°", "arialblack", 26, B)
        P.notas(tp, t, 330, 430, 190, 111, 3, (255, 214, 90), 0.8)
    tp.text(74, 342, "LES PAUL", "arialblack", 15, (150, 190, 230))
    tp.text(414, 342, "1948", "arialblack", 15, (150, 190, 230))


SPEC = P.spec(
    552, "azul", "rock", ['PIDIÓ QUE LE', 'DEJARAN EL BRAZO', 'DOBLADO'], 'cuarenta', 'doblado', '¡¿DOBLADO?!',
    fondos=[(None, 111), ('cuarenta', 101), ('Entonces', 87)],
    poses=[(None, 'señala'), ('doblado', 'susto'), ('cuarenta', 'explica'), ('codo', 'explica'), ('Entonces', 'festeja'), ('Vos que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('cuarenta', 'No iba', 'LES PAUL CHOCÓ', 'EN UNA RUTA HELADA'), ('No iba', 'Entonces', 'EL CODO, ROTO:', 'SIN MOVIMIENTO'), ('Entonces', 'Vos que', '¡FIJO, PERO PARA', 'TOCAR LA GUITARRA!')],
    preg=('Vos que', '¿Y vos qué', 'harías?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'angulo'})
