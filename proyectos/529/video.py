"""529 Shazam nació antes que el iPhone."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=529, nombre='Shazam nació antes que el iPhone', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 70),
           texto='¡Shazam es cinco años más viejo que el iPhone! Arrancó en el Reino Unido, en dos mil dos. Marcabas dos, cinco, ocho, cero, acercabas el teléfono al parlante, y te llegaba un mensaje de texto con el nombre del tema. ¡Era la columna del medio del teclado! ¿Qué canción te volvió loco buscar?')


def dibujo(tp, w, h, t, ki):
    B = (24, 40, 34)
    if TT:
        seq = [TT["m"] + 0.55 + i * 0.32 for i in range(4)]
        n = sum(t >= q for q in seq)
        ult = max([q for q in seq if q <= t] or [-9])
        sms = P.paso(t, TT, "s", dur=0.3)
        col = t >= TT["c"]
    else:
        c = t % 5.0
        n = max(0, min(4, int((c - 0.4) / 0.4)))
        ult = t - ((c - 0.4) % 0.4) if 0.8 <= c < 2.4 else -9
        sms = 1 if 2.8 < c < 4.2 else 0
        col = c >= 4.2
    P.tit(tp, w, "¡LA DEL MEDIO!" if col else "¡TE LLEGÓ!" if sms > 0.5 else "MARCÁ 2 - 5 - 8 - 0", AC, m=36 if not col and sms <= 0.5 else 44)
    tp.rect(28, 82, 452, 362, fill=(214, 240, 226))
    # el teléfono
    x0, x1 = 170, 314
    tp.line([(x1 - 22, 96), (x1 - 22, 80)], 12, B)
    tp.rect(x0, 88, x1, 360, fill=(58, 84, 140), outline=B, w=6, r=26)
    tp.rect(x0 + 14, 104, x1 - 14, 180, fill=(176, 206, 130), outline=B, w=4, r=8)
    OS = (40, 60, 30)
    if sms > 0.5:
        tp.rect(x0 + 34, 114, x0 + 70, 138, fill=(176, 206, 130), outline=OS, w=3)
        tp.line([(x0 + 34, 114), (x0 + 52, 128), (x0 + 70, 114)], 3, OS)
        tp.text(x0 + 92, 126, "1", "arialblack", 18, OS)
        tp.text((x0 + x1) / 2, 153, "T. REX", "arialblack", 16, OS)
        tp.text((x0 + x1) / 2, 169, "JEEPSTER", "arialblack", 14, OS)
    else:
        tp.text((x0 + x1) / 2, 146, "2580"[:n] + ("_" if int(t * 3) % 2 and n < 4 else ""), "arialblack", 32, OS)
        for i in range(4):
            tp.rect(x0 + 22 + i * 7, 122 - i * 3, x0 + 27 + i * 7, 124, fill=OS)
    for i, c in enumerate("123456789*0#"):
        f, q = divmod(i, 3)
        x = x0 + 34 + q * 38
        y = 210 + f * 38
        on = c in "2580"[:n] or col and c in "2580"
        da = c == ("2580"[n - 1] if n else "") and t - ult < 0.18
        r = 16 + (4 if da else 0) + (1.5 * math.sin(t * 7 - f) if on else 0)
        tp.circle(x, y, r, fill=(255, 208, 70) if on else (226, 232, 240), outline=B, w=3)
        tp.text(x, y, c, "arialblack", 19 if on else 17, B)
    if col:
        tp.rect(x0 + 50, 190, x0 + 94, 346, outline=(230, 60, 60), w=6, r=20)
    # parlante y ondas
    tp.rect(48, 196, 128, 340, fill=(104, 66, 44), outline=B, w=5, r=6)
    g = abs(math.sin(t * 9))
    for y, r in ((228, 18), (290, 31)):
        tp.circle(88, y, r + 3, fill=B)
        tp.circle(88, y, r - 1 + 1.6 * g, fill=(214, 214, 220))
        tp.circle(88, y, r * 0.4, fill=(70, 70, 84))
    if n >= 4 and sms < 0.5 or col:
        for i in range(3):
            u = (t * 1.3 + i / 3) % 1
            tp.arc(120, 262, 22 + 40 * u, -34, 34, 5, AC)
    # la pregunta y la respuesta
    if sms > 0.5:
        for i in range(2):
            u = (t * 0.6 + i * 0.5) % 1
            P.nota(tp, 356 + i * 46 + 6 * math.sin(u * 7), 300 - 150 * u, 0.95, AC)
        tp.poly([(332, 176), (314, 190), (344, 194)], fill=WHITE, outline=B, w=4)
        tp.rect(328, 126, 444, 190, fill=WHITE, outline=B, w=5, r=12)
        tp.text(386, 158, "¡ES ESE!", "arialblack", 20, AC)
    else:
        z = P.giro(388, 200 + 4 * math.sin(t * 3), 1, 6 * math.sin(t * 2.4))
        tp.text(*z(0, 0), "?", "arialblack", 120, (110, 180, 140))
        tp.text(388, 300, "2002", "arialblack", 34, AC)


SPEC = P.spec(
    529, "verde", "lofi", ['SHAZAM ES MÁS', 'VIEJO QUE', 'EL IPHONE'], 'Reino Unido', 'viejo', '¡MÁS VIEJO!',
    fondos=[(None, 142), ('Marcabas', 141), ('columna', 117)],
    poses=[(None, 'señala'), ('viejo', 'susto'), ('Reino Unido', 'explica'), ('mensaje', 'festeja'), ('columna', 'explica'), ('volvio', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Reino Unido', 'mensaje', 'MARCABAS 2-5-8-0', 'Y ESCUCHABA'), ('mensaje', 'columna', 'LA RESPUESTA,', 'POR MENSAJE'), ('columna', 'volvio', '2580: LA COLUMNA', 'DEL MEDIO')],
    preg=('volvio', '¿Qué canción te', 'volvió loco?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'Marcabas', 's': 'mensaje', 'c': 'columna'})
