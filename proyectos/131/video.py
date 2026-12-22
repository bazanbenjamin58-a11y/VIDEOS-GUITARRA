"""131 Renuévame en guitarra con 4 acordes — estrofa en Re (solo progresión, sin melodía ni letra)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=131,
    tipo='acordes',
    cierre='GUARDALO Y PRACTICALO',
    compas=4,
    titulo='RENUÉVAME',
    bajada='CON 4 ACORDES',
    bpm=68,
    estilo='balada',
    cuerpo=(196, 120, 60),
    luces=((120, 60, 40), (60, 40, 110)),
    acordes='RE:4 SOL:2 LA:2 RE:4 SOL:4 MI_m:4 LA:4',
    golpes=((0, 'd'), (2, 'd'), (3, 'd'), (3.5, 'u')))
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/131 Renuévame en guitarra con 4 acordes.mp4")
