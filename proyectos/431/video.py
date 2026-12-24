"""431 El pez que reconoce a Bach."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=431, nombre='El pez que reconoce a Bach', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡Un pez dorado puede distinguir a Bach de Stravinski! En la Universidad de Keio, en Japón, les ponían música en la pecera: si sonaba Bach, mordían una bolita y había comida. Con Stravinski, nada. Acertaron el setenta y cinco por ciento. ¡Tienen oído! ¿Tu mascota reacciona a la música?')


def dibujo(tp, w, h, t, ki):
    q, e_, v_ = t if TT else t % 4.6, TT.get("x", 2.7), TT.get("y", 4.6)
    bach = not e_ <= q < v_
    c = (q if q < e_ else q - v_) if bach else q - e_
    P.tit(tp, w, "SUENA BACH" if bach else "STRAVINSKI", AC if bach else (206, 70, 50))
    B = (22, 44, 40)
    cx, cy, R = 190, 238, 122
    tp.circle(cx, cy, R, fill=(224, 244, 250), outline=B, w=6)
    top = cy - 62
    pts = [(cx + (R - 4) * math.cos(math.radians(a)), cy + (R - 4) * math.sin(math.radians(a))) for a in range(-28, 209, 6)]
    tp.poly(pts + [(pts[-1][0] + (pts[0][0] - pts[-1][0]) * i / 12, top + 4 * math.sin(i * 0.9 + t * 3)) for i in range(1, 12)], fill=(130, 206, 236))
    tp.poly([(cx + (R - 5) * math.cos(math.radians(a)), cy + (R - 5) * math.sin(math.radians(a))) for a in range(40, 141, 6)], fill=(236, 206, 140))
    for j, x in enumerate((116, 262, 246)):
        tp.line(P.suave([(x, 330), (x + 9 * math.sin(t * 2 + j), 300), (x - 6 * math.sin(t * 2 + j), 270 + j * 8), (x + 9 * math.sin(t * 2 + j + 1), 246 + j * 12)])[:19], 8, (60, 160, 90))
    k = smooth(min(1, c / 0.7)) if bach else 1 - smooth(min(1, c / 0.6))
    bx, by = 176, 214 + 4 * math.sin(t * 5) * k
    tp.line([(176, 104), (bx, by)], 3, B)
    tp.circle(bx, by, 12, fill=(226, 60, 70), outline=B, w=3)
    fx = 236 - 24 * k + 3 * math.sin(t * 3)
    fy = 246 - 30 * k + 5 * math.sin(t * 2.4) * (1 - k)
    m = 9 * math.sin(t * 12)
    f = P.giro(fx, fy, 1, 10 * (1 - k) + (4 * math.sin(t * 14) if k > 0.95 else 0))
    tp.poly(P.suave([f(34, 0), f(66, -24 + m), f(60, 0), f(66, 24 + m)]), fill=(255, 170, 60), outline=B, w=4)
    tp.poly(P.suave([f(-6, -22), f(14, -42), f(26, -18)]), fill=(255, 170, 60), outline=B, w=4)
    tp.poly(P.suave([f(-38, 0), f(-26, -20), f(4, -27), f(32, -12), f(40, 0), f(32, 12), f(4, 25), f(-26, 18)]), fill=(255, 128, 40), outline=B, w=4)
    tp.poly(P.suave([f(2, 4), f(20, 14 + m * 0.4), f(18, 0)]), fill=(255, 190, 90), outline=B, w=2)
    tp.circle(*f(-20, -6), 8, fill=WHITE, outline=B, w=2)
    tp.circle(*f(-22, -6), 4, fill=B)
    tp.circle(*f(-37, 5), 5 if k > 0.9 and math.sin(t * 14) > 0 else 3, fill=(170, 60, 30))
    for j in range(3):
        u = (t * 0.6 + j / 3) % 1
        tp.circle(fx - 44 + 7 * math.sin(u * 9), fy - 6 - (fy - top - 12) * u, 4 + 3 * u, outline=WHITE, w=2)
    if bach and c > 0.9:
        for j in range(7):
            u = (t * 0.5 + j / 7) % 1
            tp.rect(130 + j * 18 + 5 * math.sin(u * 8), top + 6 + 74 * u, 137 + j * 18 + 5 * math.sin(u * 8), top + 12 + 74 * u, fill=(200, 110, 50))
    tp.rect(332, 96, 448, 236, fill=(58, 54, 70), outline=B, w=5, r=8)
    b = 1 + 0.07 * math.sin(t * (9 if bach else 26))
    tp.circle(390, 188, 34 * b, fill=(150, 156, 172), outline=(20, 20, 28), w=4)
    tp.circle(390, 188, 14 * b, fill=(58, 54, 70))
    tp.circle(390, 124, 15, fill=(150, 156, 172), outline=(20, 20, 28), w=3)
    if bach:
        P.notas(tp, t, 300, 350, 150, 88, 2, AC, 0.6)
    s = P.giro(390, 300, 1, 5 * math.sin(t * 3))
    tp.poly([s(-56, -34), s(56, -34), s(56, 34), s(-56, 34)], fill=(110, 200, 120) if bach else (240, 200, 190), outline=B, w=4)
    if bach:
        tp.line([(364, 300), (384, 320), (418, 280)], 12, WHITE)
    else:
        tp.line([(370, 280), (410, 320)], 12, (206, 60, 50))
        tp.line([(410, 280), (370, 320)], 12, (206, 60, 50))


SPEC = P.spec(
    431, "verde", "vals", ['TU PEZ TIENE', 'MEJOR OÍDO DE', 'LO QUE CREÉS'], 'Keio', 'Bach', '¡UN PEZ!',
    fondos=[(None, 127), ('Con Stravinski', 91), ('Acertaron', 90)],
    poses=[(None, 'señala'), ('Bach', 'susto'), ('Keio', 'explica'), ('Con Stravinski', 'explica'), ('Acertaron', 'festeja'), ('mascota', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Keio', 'Con Stravinski', 'SONABA BACH:', 'MORDÍAN Y COMÍAN'), ('Con Stravinski', 'Acertaron', 'SONABA STRAVINSKI:', 'NO HABÍA COMIDA'), ('Acertaron', 'mascota', 'ACERTARON 3 DE', 'CADA 4 VECES')],
    preg=('mascota', '¿Tu mascota', 'reacciona?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Con Stravinski', 'y': 'Acertaron'})
