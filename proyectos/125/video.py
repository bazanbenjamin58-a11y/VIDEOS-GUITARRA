"""125 Jubilosos te adoramos en guitarra rock — Beethoven, 1824 (dominio público), en versión rock"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=125,
    titulo='JUBILOSOS TE ADORAMOS',
    bajada='VERSIÓN ROCK',
    cierre='GUARDALO Y PRACTICALO',
    bpm=134,
    estilo='rock',
    compas=4,
    cuerpo=(34, 36, 46),
    luces=((150, 30, 40), (120, 60, 20)),
    notas='B3:1 B3:1 C4:1 D4:1 D4:1 C4:1 B3:1 A3:1 G3:1 G3:1 A3:1 B3:1 B3:1.5 A3:.5 A3:2 B3:1 B3:1 C4:1 D4:1 D4:1 C4:1 B3:1 A3:1 G3:1 G3:1 A3:1 B3:1 A3:1.5 G3:.5 G3:2 A3:1 A3:1 B3:1 G3:1 A3:1 B3:.5 C4:.5 B3:1 G3:1 A3:1 B3:.5 C4:.5 B3:1 A3:1 G3:1 A3:1 D3:2 B3:1 B3:1 C4:1 D4:1 D4:1 C4:1 B3:1 A3:1 G3:1 G3:1 A3:1 B3:1 A3:1.5 G3:.5 G3:2',
    acordes='SOL:4 RE:4 SOL:4 RE:4 SOL:4 RE:4 SOL:4 RE:2 SOL:2 RE:4 RE:2 SOL:2 RE:4 SOL:2 RE:2 SOL:4 RE:4 SOL:4 RE:2 SOL:2')
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/125 Jubilosos te adoramos en guitarra rock.mp4")
