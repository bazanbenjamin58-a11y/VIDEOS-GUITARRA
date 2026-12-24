"""447 La cuerda que dirige una pelea."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=447, nombre='La cuerda que dirige una pelea', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 64),
           texto='¡Un instrumento de una sola cuerda manda en esta pelea! El berimbau es un arco con un alambre, a veces sacado de un neumático viejo, y una calabaza que hace de caja. En la capoeira, si toca lento, juegan lento. ¡Si acelera, a volar! ¿Te animás con una cuerda?')


def dibujo(tp, w, h, t, ki):
    lento = P.paso(t, TT, "x") < 0.5
    P.tit(tp, w, "TOCA LENTO…" if lento else "¡TOCA RÁPIDO!", AC)
    B = (28, 32, 16)
    tp.rect(32, 82, 448, 362, fill=(255, 224, 150))
    tp.poly([(32, 270)] + [(32 + i * 20.8, 238 + 5 * math.sin(i * 0.9 + t * 2)) for i in range(21)] + [(448, 270)], fill=(70, 180, 200))
    tp.rect(32, 262, 448, 362, fill=(240, 196, 120))
    tp.ellipse(196, 318, 444, 358, fill=(226, 176, 98))
    v_ = 5 if lento else 17
    g = math.sin(t * v_)
    f = P.giro(112, 226, 1, 9)
    arco = [f(34 - 34 * math.cos(math.radians(a)) - 34, a * 1.42) for a in range(-84, 85, 7)]
    arco = [f(-46 * math.cos(math.radians(a * 1.03)) + 8, a * 1.5) for a in range(-84, 85, 7)]
    m = 4 * g
    tp.line([arco[0], f(12 + m, 0), arco[-1]], 3.4, (120, 130, 140))
    tp.line(arco, 13, B)
    tp.line(arco, 8, (196, 130, 60))
    c = f(-28, 78)
    tp.poly(P.suave([(c[0] - 6, c[1] - 30), (c[0] - 44, c[1] - 16), (c[0] - 46, c[1] + 24), (c[0] - 6, c[1] + 36), (c[0] + 6, c[1] + 4)]), fill=(236, 150, 50), outline=B, w=4)
    tp.ellipse(c[0] - 9, c[1] - 28, c[0] + 11, c[1] + 34, fill=(110, 64, 30), outline=B, w=3)
    hx = 178 - 26 * max(0, g)
    tp.line([(hx, 214), (hx + 58, 176)], 8, B)
    tp.line([(hx, 214), (hx + 58, 176)], 4, (230, 190, 110))
    for j in range(2 if lento else 4):
        u = (t * (0.5 if lento else 1.6) + j / (2 if lento else 4)) % 1
        tp.arc(118, 214, 24 + 60 * u, -50, 14, 5 * (1 - u) + 1.5, P.lerp3((200, 80, 30), (255, 224, 150), u))
    k = t * (1.6 if lento else 5.2)
    for d, x, col, piel in ((1, 262, (250, 250, 250), (110, 72, 50)), (-1, 388, (250, 250, 250), (206, 150, 110))):
        q = math.sin(k + (0 if d > 0 else math.pi))
        if lento or d > 0:
            y = 268 + 8 * abs(q)
            x2 = x + 14 * q
            tp.line([(x2, y + 24), (x2 + d * 26, y + 48), (x2 + d * 18, 346)], 17, B)
            tp.line([(x2, y + 24), (x2 + d * 26, y + 48), (x2 + d * 18, 346)], 11, col)
            tp.line([(x2, y + 24), (x2 - d * 30, y + 46), (x2 - d * (50 + 8 * q), 348)], 17, B)
            tp.line([(x2, y + 24), (x2 - d * 30, y + 46), (x2 - d * (50 + 8 * q), 348)], 11, col)
            tp.line([(x2, y + 22), (x2 + d * 6, y - 22)], 32, B)
            tp.line([(x2, y + 22), (x2 + d * 6, y - 22)], 25, piel)
            tp.line([(x2 + d * 6, y - 16), (x2 + d * 34, y - 4), (x2 + d * 30, y - 32)], 13, B)
            tp.line([(x2 + d * 6, y - 16), (x2 + d * 34, y - 4), (x2 + d * 30, y - 32)], 8, piel)
            tp.line([(x2 + d * 2, y - 14), (x2 - d * 26, y + 4 * q)], 13, B)
            tp.line([(x2 + d * 2, y - 14), (x2 - d * 26, y + 4 * q)], 8, piel)
            tp.circle(x2 + d * 12, y - 44, 17, fill=piel, outline=B, w=4)
            tp.circle(x2 + d * 18, y - 46, 2.8, fill=B)
            tp.poly([(x2 + d * 12 - 17, y - 46), (x2 + d * 12 - 10, y - 60), (x2 + d * 12 + 10, y - 60), (x2 + d * 12 + 17, y - 46)], fill=(40, 28, 26))
        else:
            a = (t * 230) % 360
            z = P.giro(x - 8, 262, 1, a)
            for s in (-1, 1):
                tp.line([z(0, -20), z(s * 26, -46), z(s * 34, -74)], 17, B)
                tp.line([z(0, -20), z(s * 26, -46), z(s * 34, -74)], 11, col)
                tp.line([z(0, 18), z(s * 26, 50)], 13, B)
                tp.line([z(0, 18), z(s * 26, 50)], 8, piel)
            tp.line([z(0, -20), z(0, 22)], 32, B)
            tp.line([z(0, -20), z(0, 22)], 25, piel)
            tp.circle(*z(0, 40), 17, fill=piel, outline=B, w=4)
            tp.arc(x - 8, 262, 88, a, a + 70, 4, (214, 150, 70)) if x + 80 < 440 else None


SPEC = P.spec(
    447, "lima", "reggae", ['UNA SOLA CUERDA', 'MANDA EN', 'ESTA PELEA'], 'berimbau', 'cuerda', '¡UNA CUERDA!',
    fondos=[(None, 92), ('calabaza', 85), ('capoeira', 98)],
    poses=[(None, 'señala'), ('cuerda', 'susto'), ('berimbau', 'explica'), ('calabaza', 'explica'), ('acelera', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('berimbau', 'calabaza', 'UN ARCO CON ALAMBRE', 'DE NEUMÁTICO'), ('calabaza', 'capoeira', 'LA CALABAZA HACE', 'DE CAJA'), ('capoeira', 'Te animas', 'EL BERIMBAU MARCA', 'LA VELOCIDAD')],
    preg=('Te animas', '¿Te animás con', 'una cuerda?'),
    lado='der', transicion='barrido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Si acelera'})
