"""476 Lutero tocaba el laúd."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=476, nombre='Lutero tocaba el laúd', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡El que cambió la iglesia para siempre era músico! Martín Lutero tocaba la flauta y el laúd, un primo de la guitarra. Antes cantaba el coro, y él quiso que cantara toda la gente en su idioma. Escribió casi cuarenta himnos, como Castillo fuerte. ¿Se canta en tu iglesia?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "95 TESIS Y 6 CUERDAS", AC, m=31)
    B = (58, 32, 18)
    tp.rect(40, 84, 440, 356, fill=(206, 196, 178))
    for r in range(6):
        for i in range(6):
            x = 40 + i * 72 - (36 if r % 2 else 0)
            tp.rect(max(40, x), 84 + r * 46, min(440, x + 72), min(356, 130 + r * 46), outline=(184, 172, 152), w=2)
    tp.poly([(238, 350), (238, 176)] + [(238 + 86 * (1 - math.cos(math.pi * k / 12)), 176 - 82 * math.sin(math.pi * k / 12)) for k in range(13)] + [(410, 350)], fill=(150, 96, 56), outline=B, w=6)
    tp.line([(324, 96), (324, 350)], 4, B)
    for y in (166, 300):
        for d in (-1, 1):
            tp.line([(324 + d * 80, y), (324 + d * 30, y)], 9, (70, 66, 70))
    for d in (-1, 1):
        tp.circle(324 + d * 14, 246, 7, fill=(230, 180, 80), outline=B, w=3)
    u = min(1, (t % 4) / 0.5)
    y0 = 186 - 30 * (1 - smooth(u))
    tp.poly([(270, y0), (380, y0 + 2), (376, y0 + 96), (272, y0 + 94)], fill=(255, 250, 232), outline=B, w=4)
    tp.circle(325, y0 + 8, 5, fill=(90, 90, 96), outline=B, w=2)
    for j in range(2):
        for i in range(5):
            tp.line([(280, y0 + 24 + j * 38 + i * 5), (368, y0 + 25 + j * 38 + i * 5)], 1.6, (120, 90, 70))
        for i in range(4):
            on = int(t * 3) % 8 == i + j * 4
            x, y = 290 + i * 21, y0 + 24 + j * 38 + ((i * 7 + j * 5) % 4) * 5
            tp.circle(x, y, 4.6, fill=AC if on else B)
            tp.line([(x + 4, y), (x + 4, y - 16)], 2.4, AC if on else B)
    m = math.sin(t * 6)
    x, y = 138, 176 + abs(m)
    tp.poly(P.suave([(x - 38, y + 30), (x + 38, y + 30), (x + 56, 350), (x - 58, 350)], 4), fill=(44, 40, 46), outline=B, w=5)
    tp.poly([(x - 14, y + 26), (x + 14, y + 26), (x + 8, y + 42), (x - 8, y + 42)], fill=WHITE, outline=B, w=2)
    tp.circle(x, y, 32, fill=(240, 200, 166), outline=B, w=4)
    tp.poly(P.suave([(x - 33, y + 8), (x - 34, y - 12), (x - 20, y - 16), (x - 24, y + 14)]), fill=(90, 60, 42), outline=B, w=2)
    tp.poly(P.suave([(x + 33, y + 8), (x + 34, y - 12), (x + 20, y - 16), (x + 24, y + 14)]), fill=(90, 60, 42), outline=B, w=2)
    tp.poly(P.suave([(x - 42, y - 14), (x - 36, y - 40), (x, y - 50), (x + 36, y - 40), (x + 42, y - 14), (x, y - 20)]), fill=(44, 40, 46), outline=B, w=4)
    for d in (-11, 11):
        tp.circle(x + d, y - 2, 3.4, fill=B)
        tp.line([(x + d - 6, y - 11), (x + d + 6, y - 11)], 3, (90, 60, 42))
    tp.ellipse(x - 8, y + 11, x + 8, y + 14 + 7 * abs(math.sin(t * 5)), fill=(150, 50, 46), outline=B, w=2)
    z = P.giro(x + 2, y + 100, 1.0, 62)
    tp.poly([z(-9, -40), z(9, -40), z(8, -112), z(-8, -112)], fill=(110, 70, 44), outline=B, w=3)
    tp.poly([z(-8, -112), z(8, -112), z(36, -138), z(24, -148)], fill=(110, 70, 44), outline=B, w=3)
    tp.poly(P.suave([z(-8, -46), z(-34, -16), z(-44, 18), z(-32, 48), z(0, 60), z(32, 48), z(44, 18), z(34, -16), z(8, -46)], 5), fill=(226, 170, 96), outline=B, w=5)
    tp.circle(*z(0, 6), 14, fill=(120, 70, 40), outline=B, w=3)
    for i in range(6):
        v_ = 1.5 * math.sin(t * 40 + i) if i % 2 == int(t * 6) % 2 else 0
        tp.line([z(-6 + i * 2.4 + v_, 44), z(-5 + i * 2, -110)], 1.4, B)
    tp.line([z(-14, 44), z(14, 44)], 6, (110, 70, 44))
    hx, hy = z(4 + 9 * m, 18)
    tp.line([(x - 40, y + 60), (x - 46, y + 104), (hx, hy)], 21, B)
    tp.line([(x - 40, y + 60), (x - 46, y + 104), (hx, hy)], 15, (44, 40, 46))
    tp.circle(hx, hy, 11, fill=(240, 200, 166), outline=B, w=3)
    gx, gy = z(2, -82)
    tp.line([(x + 40, y + 52), (x + 62, y + 76), (gx, gy)], 20, B)
    tp.line([(x + 40, y + 52), (x + 62, y + 76), (gx, gy)], 14, (44, 40, 46))
    tp.circle(gx, gy, 11, fill=(240, 200, 166), outline=B, w=3)
    P.notas(tp, t, 52, 100, 200, 104, 3, AC, 0.75)


SPEC = P.spec(
    476, "lacre", "folk", ['EL QUE CAMBIÓ', 'LA IGLESIA', 'TOCABA EL LAÚD'], 'Lutero', 'musico', '¡ERA MÚSICO!',
    fondos=[(None, 157), ('coro', 81), ('Castillo', 132)],
    poses=[(None, 'señala'), ('musico', 'susto'), ('Lutero', 'explica'), ('coro', 'explica'), ('Escribio', 'festeja'), ('Se canta', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lutero', 'coro', 'MARTÍN LUTERO,', 'LAÚD Y FLAUTA'), ('coro', 'Escribio', 'QUE CANTE TODA LA', 'GENTE, EN SU IDIOMA'), ('Escribio', 'Se canta', 'CASI 40 HIMNOS:', '«CASTILLO FUERTE»')],
    preg=('Se canta', '¿Se canta fuerte', 'en tu iglesia?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
