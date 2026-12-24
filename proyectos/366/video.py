"""366 Le dieron quince años y prometió tocar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=366, nombre='Le dieron quince años y prometió tocar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 70),
           texto='¡Le quedaban días de vida, y le regalaron quince años! El rey Ezequías se estaba muriendo. Lloró, oró, y Dios le dio quince años más. ¿Y qué hizo? Escribió una canción, y prometió tocarla con cuerdas todos los días de su vida. ¿Qué harías con quince años extra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡TIEMPO EXTRA!", AC)
    u = P.paso(t, TT, "q", dur=1.6) if TT else min(1, (t % 4.2) / 2.4)
    n = int(15 * smooth(u))
    cx, cy = 152, 222
    tp.circle(cx, cy, 104, fill=WHITE, outline=TINTA, w=7)
    for i in range(15):
        a0, a1 = -math.pi / 2 + i * 2 * math.pi / 15 + 0.03, -math.pi / 2 + (i + 1) * 2 * math.pi / 15 - 0.03
        c = P.lerp3((110, 210, 120), (255, 200, 70), i / 14) if i < n else (226, 236, 226)
        tp.poly([(cx + 60 * math.cos(a0), cy + 60 * math.sin(a0)), (cx + 94 * math.cos(a0), cy + 94 * math.sin(a0)), (cx + 95 * math.cos((a0 + a1) / 2), cy + 95 * math.sin((a0 + a1) / 2)), (cx + 94 * math.cos(a1), cy + 94 * math.sin(a1)), (cx + 60 * math.cos(a1), cy + 60 * math.sin(a1))], fill=c)
    tp.text(cx, cy - 6, "+%d" % n, "arialblack", 44, AC)
    tp.text(cx, cy + 30, "AÑOS", "arialblack", 20, TINTA)
    x, y = 354, 330
    a = 4 * math.sin(t * 6)
    P.monigote(tp, x - 20, y + 20, 1.36, (150, 60, 90), pelo=(90, 60, 40), brazos=(60, 74 + a * 2), boca=0.5, pant=(150, 60, 90))
    tp.poly([(x - 45, y - 153), (x - 48, y - 182), (x - 34, y - 168), (x - 20, y - 188), (x - 6, y - 168), (x + 8, y - 182), (x + 5, y - 153)], fill=(255, 206, 70), outline=TINTA, w=3)
    hx, hy = x + 42, y - 66
    for g, c in ((10, TINTA), (5, (226, 170, 60))):
        tp.line([(hx - 26, hy - 34), (hx - 24, hy + 12), (hx - 12, hy + 30), (hx + 16, hy + 30), (hx + 28, hy + 12), (hx + 30, hy - 34)], g, c)
        tp.line([(hx - 32, hy - 26), (hx + 36, hy - 26)], g, c)
    for k in range(5):
        d = 2 * math.sin(t * 40 + k)
        tp.line([(hx - 14 + k * 8, hy - 24), (hx - 14 + k * 8 + d, hy), (hx - 11 + k * 6.5, hy + 28)], 2, TINTA)
    P.notas(tp, t, 404, 440, 216, 112, 2, AC, 0.8)


SPEC = P.spec(
    366, "verde", "folk", ['LE REGALARON', '15 AÑOS Y', 'ELIGIÓ TOCAR'], 'El rey', 'quince', '¡15 MÁS!',
    fondos=[(None, 132), ('Lloro', 101), ('Escribio', 153)],
    poses=[(None, 'señala'), ('quince', 'susto'), ('El rey', 'explica'), ('Lloro', 'susto'), ('Escribio', 'festeja'), ('Que harias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El rey', 'Lloro', 'EZEQUÍAS SE', 'ESTABA MURIENDO'), ('Lloro', 'Escribio', 'DIOS LE DIO', '15 AÑOS MÁS'), ('Escribio', 'Que harias', 'ISAÍAS 38: CANTAR', 'CON CUERDAS')],
    preg=('Que harias', '¿Qué harías con', '15 años extra?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'q': 'regalaron'})
