"""245 El instrumento que se afina cantando una fruta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=245, nombre='El instrumento que se afina cantando una fruta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 60),
           texto='¡Este instrumento se afina cantando una fruta! Es el cuatro venezolano, y sus cuatro cuerdas se cantan así: cam, bur, pin, tón. Son La, Re, Fa sostenido y Si. En Venezuela, un cambur pintón es una banana a medio madurar. ¿Qué frase le pondrías a tu guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CAM - BUR - PIN - TÓN", AC)
    i = P.fase(t, TT, ("b", "c", "d"), 0.6) if not TT or t < TT["e"] else P.fase(t, TT, ("f", "g", "h")) if t < TT["h"] + 0.8 else int(t * 1.7) % 4
    u = (t * 1.7) % 1
    for j, (s, n_) in enumerate((("CAM", "LA"), ("BUR", "RE"), ("PIN", "FA#"), ("TÓN", "SI"))):
        x = 98 + j * 74
        on = i == j
        a = 11 * math.exp(-u * 2.4) if on else 0
        tp.line([(x + a * math.sin(math.pi * q / 24) * math.sin(q * 0.8 + t * 44), 138 + q * 6.9) for q in range(25)], 4 + (3 - j) * 0.7, AC if on else (120, 140, 144))
        z = 1.12 if on else 0.94
        tp.circle(x, 112, 31 * z, fill=AC if on else (214, 232, 230), outline=TINTA, w=4)
        tp.text(x, 112, s, "arialblack", 20 * z, WHITE if on else TINTA)
        tp.text(x, 328, n_, "arialblack", 29 * z, AC if on else TINTA)
    f = P.giro(406, 222 - 5 * abs(math.sin(t * 5.3)), 1.05, -18 + 7 * math.sin(t * 2.6))
    ext = [f(46 * math.cos(a), 74 * math.sin(a)) for a in [math.radians(-86 + q * 172 / 16) for q in range(17)]]
    inn = [f(14 * math.cos(a) - 4, 66 * math.sin(a)) for a in [math.radians(82 - q * 164 / 16) for q in range(17)]]
    tp.poly(ext + inn, fill=(255, 214, 60), outline=TINTA, w=4)
    tp.line([f(24 * math.cos(a) + 8, 62 * math.sin(a)) for a in [math.radians(-66 + q * 132 / 12) for q in range(13)]], 4, (226, 168, 30))
    tp.poly([f(-6, -88), f(8, -90), f(8, -70), f(-3, -66)], fill=(120, 150, 50), outline=TINTA, w=3)
    tp.poly([f(-4, 66), f(5, 70), f(2, 80), f(-7, 78)], fill=(90, 66, 30))


SPEC = P.spec(
    245, "turquesa", "vals", ['SE AFINA', 'CANTANDO', 'UNA FRUTA'], 'cuatro venezolano', 'fruta', '¡UNA FRUTA!',
    fondos=[(None, 98), ('cuerdas', 92), ('Venezuela,', 133)],
    poses=[(None, 'señala'), ('fruta', 'susto'), ('cuatro venezolano', 'explica'), ('cam', 'festeja'), ('banana', 'explica'), ('frase', 'señala')],
    dibujo=dibujo,
    tarjetas=[('cuatro venezolano', 'Son La', 'CUATRO CUERDAS:', 'CUATRO SÍLABAS'), ('Son La', 'En Venezuela', 'LA - RE', 'FA# - SI'), ('En Venezuela', 'frase', 'CAMBUR PINTÓN:', 'BANANA CASI MADURA')],
    preg=('frase', '¿Qué frase le', 'pondrías a la tuya?'),
    lado='der', transicion='persiana', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'bur', 'c': 'pin', 'd': 'ton', 'e': 'Son La', 'f': ('Re', 0, 'exact'), 'g': ('Fa', 0, 'exact'), 'h': ('Si', 0, 'exact')})
