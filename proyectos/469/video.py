"""469 El platillo de la carta de Pablo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=469, nombre='El platillo de la carta de Pablo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡Pablo comparó hablar sin amor con un platillo ruidoso! En Primera de Corintios trece, dice que puedo hablar todos los idiomas, pero si no tengo amor, soy un metal que resuena. ¡Podés tocar perfecto, y sonar vacío! ¿Quién toca con el corazón en tu banda?')


def dibujo(tp, w, h, t, ki):
    c = (t % 5) / 5
    am = TT["a"] - 0.1 < t < TT["b"] - 0.1 if TT else c >= 0.52
    P.tit(tp, w, "SIN AMOR: RUIDO" if not am else "CON AMOR: MÚSICA", AC if not am else (255, 120, 140), m=37)
    B = (22, 16, 12)
    tp.rect(34, 82, 446, 360, fill=(46, 34, 40) if not am else (70, 34, 50))
    f = (t * 1.7) % 1
    g = max(0, 1 - f * 1.3)
    s = 9 * math.sin(t * 40) * g if not am else 4 * math.sin(t * 4)
    if not am:
        for j in range(3):
            u = (f + j / 3) % 1
            r = 60 + 100 * u
            pts = [(240 + (r + (9 if k % 2 else -9)) * 1.18 * math.cos(k * math.pi / 18), 176 + (r + (9 if k % 2 else -9)) * 0.52 * math.sin(k * math.pi / 18)) for k in range(37)]
            pts = [(min(442, max(38, a)), min(300, max(86, b))) for a, b in pts]
            tp.line(pts, 4 * (1 - u) + 1, P.lerp3((255, 210, 110), (46, 34, 40), u))
    else:
        P.rayos(tp, 240, 176, 96, 118, 18, (150, 60, 80), t * 0.5, 9) if False else None
        for j in range(3):
            P.onda(tp, 44, 436, 128 + j * 34, 15 - 3 * j, t * (3 + j), ((255, 120, 140), (255, 206, 90), (255, 160, 110))[j], 5, 0.035 + 0.01 * j)
    tp.line([(240, 196), (240, 330)], 9, (150, 156, 172))
    for d in (-1, 1):
        tp.line([(240, 316), (240 + d * 54, 352)], 9, (150, 156, 172))
    z = P.giro(240, 182, 1, s)
    disco = [z(126 * math.cos(math.radians(a)), 27 * math.sin(math.radians(a))) for a in range(0, 360, 10)]
    tp.poly(disco, fill=(236, 180, 60), outline=B, w=5)
    for r in (100, 74, 50):
        q = [z(r * math.cos(math.radians(a)), r * 0.2 * math.sin(math.radians(a))) for a in range(0, 361, 12)]
        tp.line(q, 2, (196, 140, 36))
    tp.poly(P.suave([z(-28, -3), z(-20, -20), z(0, -26), z(20, -20), z(28, -3), z(0, 4)]), fill=(250, 206, 96), outline=B, w=4)
    tp.circle(*z(0, -28), 7, fill=(200, 206, 220), outline=B, w=3)
    if not am:
        hx, hy = 356 + 46 * min(1, f * 2.4) * (1 - 0) , 172 - 60 * min(1, f * 2.4)
        tp.line([(hx, hy), (min(442, hx + 58), hy - 40)], 10, B)
        tp.line([(hx, hy), (min(442, hx + 58), hy - 40)], 6, (226, 180, 120))
        if g > 0.3:
            P.rayos(tp, 352, 176, 14, 40, 9, WHITE, 0, 6)
        tp.text(110, 128, "TSSS", "arialblack", 31 + 6 * g, (255, 226, 150))
        for i, (n, x) in enumerate((("HOLA", 92), ("HELLO", 192), ("OLÁ", 288), ("CIAO", 384))):
            y = 330 + 3 * math.sin(t * 6 + i)
            tp.rect(x - 45, y - 16, x + 45, y + 16, fill=(250, 246, 236), outline=B, w=3, r=9)
            tp.text(x, y, n, "arialblack", 19, B)
    else:
        k = 1 + 0.09 * math.sin(t * 6)
        P.corazon(tp, 240, 118, 27 * k, (240, 60, 90))
        P.notas(tp, t, 70, 410, 300, 100, 6, (255, 220, 150), 0.8)
        tp.rect(98, 314, 382, 350, fill=(250, 246, 236), outline=B, w=4, r=10)
        tp.text(240, 332, "1 CORINTIOS 13", "arialblack", 25, B)


SPEC = P.spec(
    469, "oro", "rock", ['SIN ESTO, SOS', 'UN PLATILLO', 'QUE HACE RUIDO'], 'Primera', 'platillo', '¡TSSSS!',
    fondos=[(None, 129), ('idiomas', 95), ('perfecto', 87)],
    poses=[(None, 'señala'), ('platillo', 'susto'), ('Primera', 'explica'), ('idiomas', 'explica'), ('perfecto', 'festeja'), ('Quien toca', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Primera', 'tengo', '1 CORINTIOS 13:1:', 'TODOS LOS IDIOMAS'), ('tengo', 'perfecto', 'SIN AMOR: METAL', 'QUE RESUENA'), ('perfecto', 'Quien toca', 'TOCAR PERFECTO', 'Y SONAR VACÍO')],
    preg=('Quien toca', '¿Quién toca', 'con el corazón?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'Corintios', 'b': 'pero si'})
