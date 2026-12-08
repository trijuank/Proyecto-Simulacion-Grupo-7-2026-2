"""Punto de entrada para ejecutar la simulacion completa."""

import os
import runpy
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent
SCRIPT_PATH = PROJECT_ROOT / "src" / "avanceiv_grupo7.py"
OUTPUT_DIR = PROJECT_ROOT / "resultados"


def main():
    if not SCRIPT_PATH.is_file():
        raise FileNotFoundError(f"No se encontro el script de simulacion: {SCRIPT_PATH}")

    OUTPUT_DIR.mkdir(exist_ok=True)
    os.environ.setdefault("MPLBACKEND", "Agg")
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    previous_directory = Path.cwd()
    try:
        os.chdir(OUTPUT_DIR)
        runpy.run_path(str(SCRIPT_PATH), run_name="__main__")
    finally:
        os.chdir(previous_directory)

    print(f"\nEjecucion completa. Graficas guardadas en: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
