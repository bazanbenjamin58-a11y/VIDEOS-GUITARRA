"""496 El logo de rock que costó 50 libras."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=496, nombre='El logo de rock que costó 50 libras', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 68),
           texto='¡El logo más famoso del rock costó cincuenta libras! En mil novecientos setenta, los Rolling Stones se lo pidieron a un estudiante de arte. Se inspiró en una diosa india, y en la boca de Mick Jagger. Después, un museo pagó cincuenta y un mil por el original. ¿Vos cuánto hubieras cobrado?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("dibu", "museo"), 2.0)
    B = (50, 30, 36)
    P.tit(tp, w, ("EL PEDIDO", "EL BOCETO", "38 AÑOS DESPUÉS")[k], AC, m=40)
    # hoja con el boceto: una cara burlona que se va dibujando
    f = P.giro(152, 224, 1, -5)
    tp.poly([f(-104, -132), f(104, -132), f(104, 132), f(-104, 132)], fill=(255, 255, 250), outline=B, w=5)
    for i in range(5):
        tp.circle(*f(-84 + i * 42, -132), 6, fill=(190, 190, 200), outline=B, w=2)
    u = 1.0 if k == 2 else (min(1, (t - TT["dibu"]) / 2.2) if TT and k == 1 else (t % 2.0) / 2.0 if k == 1 else 0.0)
    cx, cy = f(0, 0)
    pts = [(cx + 78 * math.cos(-1.57 + 6.283 * q / 40), cy + 78 * math.sin(-1.57 + 6.283 * q / 40)) for q in range(41)]
    m_ = max(2, int(40 * min(1, u * 2)) + 1)
    lap = pts[0]
    if u > 0:
        if u >= 0.5:
            tp.circle(cx, cy, 78, fill=(255, 214, 90))
        tp.line(pts[:m_], 6, B)
        lap = pts[m_ - 1]
    if u > 0.55:
        tp.circle(cx - 28, cy - 24, 9, fill=B)
        tp.arc(cx + 28, cy - 20, 14, 200, 340, 6, B)
    if u > 0.75:
        tp.arc(cx, cy - 2, 44, 20, 160, 7, B)
        lap = (cx + 30, cy + 34)
    if u > 0.9:
        L = 34 + 4 * math.sin(t * 6)
        tp.poly(P.suave([(cx - 4, cy + 38), (cx + 34, cy + 30), (cx + 38, cy + 30 + L), (cx + 20, cy + 42 + L), (cx + 2, cy + 36 + L)]), fill=(236, 80, 96), outline=B, w=5)
        tp.line([(cx + 17, cy + 40), (cx + 20, cy + 26 + L)], 3, (170, 40, 60))
    if k == 0:
        tp.text(cx, cy, "?", "arialblack", 110, (200, 200, 210))
        lap = (cx + 46 + 6 * math.sin(t * 5), cy + 50)
    if k < 2:
        a = P.giro(lap[0], lap[1], 1, 38 + 4 * math.sin(t * 9))
        tp.poly([a(0, 0), a(-8, -18), a(8, -18)], fill=(240, 210, 170), outline=B, w=3)
        tp.rect(0, 0, 0, 0, fill=B) if u < 0 else tp.poly([a(-8, -18), a(8, -18), a(8, -78), a(-8, -78)], fill=AC, outline=B, w=3)
    # etiquetas de precio
    for i, (yy, an, pr, col) in enumerate(((150, "1970", "50", (56, 116, 196)), (264, "2008", "51.000", (40, 140, 84)))):
        vis = i == 0 or k == 2
        g = P.giro(362, yy, 1 + (0.05 * math.sin(t * 6) if i == 1 and k == 2 else 0), 4 - 8 * i)
        tp.poly([g(-82, 0), g(-58, -42), g(82, -42), g(82, 42), g(-58, 42)], fill=col if vis else (224, 222, 226), outline=B, w=5)
        tp.circle(*g(-58, 0), 7, fill=WHITE, outline=B, w=3)
        tp.text(*g(14, -20), an, "arialblack", 22, (255, 226, 130) if vis else B)
        tp.text(*g(14, 14), "£ " + pr if vis else "£ ?", "arialblack", 31 if i else 38, WHITE if vis else (150, 150, 160))
    if k == 2:
        P.rayos(tp, 362, 264, 92, 98, 16, (250, 190, 60), t, 5)


SPEC = P.spec(
    496, "rojo", "rock", ['EL LOGO MÁS', 'FAMOSO COSTÓ', '50 LIBRAS'], 'Rolling', 'libras', '¿50 NOMÁS?',
    fondos=[(None, 83), ('estudiante', 99), ('museo', 107)],
    poses=[(None, 'señala'), ('libras', 'susto'), ('Rolling', 'explica'), ('diosa', 'explica'), ('museo', 'festeja'), ('cobrado', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Rolling', 'diosa', 'JOHN PASCHE,', 'ESTUDIANTE DE ARTE'), ('diosa', 'museo', 'UNA DIOSA Y LA', 'BOCA DE JAGGER'), ('museo', 'Vos', 'EN 2008, UN MUSEO', 'PAGÓ 51.000')],
    preg=('Vos', '¿Cuánto', 'hubieras cobrado?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'dibu': 'diosa', 'museo': 'un museo'})
