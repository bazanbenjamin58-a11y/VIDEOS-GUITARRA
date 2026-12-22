"""128 Way Maker en guitarra con 4 acordes — acordes del coro, en Sol (solo progresión, sin la melodía)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=128,
    tipo='acordes',
    titulo='WAY MAKER',
    bajada='EL CORO: 4 ACORDES',
    cierre='GUARDALO Y PRACTICALO',
    bpm=72,
    estilo='pop',
    compas=4,
    cuerpo=(90, 60, 150),
    luces=((90, 40, 150), (150, 60, 90)),
    acordes='DO:4 SOL:4 RE:4 MI_m:4 DO:4 SOL:4 RE:4 MI_m:4',
    golpes=((0, 'd'), (1, 'd'), (1.5, 'u'), (2.5, 'u'), (3, 'd'), (3.5, 'u')))
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/128 Way Maker en guitarra con 4 acordes.mp4")
