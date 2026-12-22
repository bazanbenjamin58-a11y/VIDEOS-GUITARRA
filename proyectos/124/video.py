"""124 Cuando los santos marchen en guitarra — góspel tradicional (dominio público)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=124,
    titulo='CUANDO LOS SANTOS',
    bajada='GÓSPEL CON 3 TRASTES',
    cierre='GUARDALO Y PRACTICALO',
    bpm=152,
    estilo='gospel',
    compas=4,
    anacrusa=3,
    cuerpo=(222, 128, 40),
    luces=((130, 60, 30), (90, 30, 80)),
    notas='G3:1 B3:1 C4:1 D4:5 G3:1 B3:1 C4:1 D4:5 G3:1 B3:1 C4:1 D4:2 B3:2 G3:2 B3:2 A3:5 B3:1 B3:1 A3:1 G3:3 G3:1 B3:2 D4:1 D4:1 D4:1 C4:5 B3:1 C4:1 D4:2 B3:2 G3:2 A3:2 G3:4',
    acordes='SOL:27 RE7:8 SOL:4 SOL7:4 DO:8 SOL:4 RE7:4 SOL:4')
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/124 Cuando los santos marchen en guitarra.mp4")
