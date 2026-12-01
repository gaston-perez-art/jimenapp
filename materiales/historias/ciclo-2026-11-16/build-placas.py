"""Genera las dos placas (1080x1920) a partir de placa-1.html y placa-2.html.
Se corre desde cualquier lado: python3 materiales/historias/ciclo-2026-11-16/build-placas.py
Necesita Playwright con Chromium y las fuentes Lora y Poppins instaladas en el sistema
(la ruta de Lora está en base.css)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

AQUI = Path(__file__).resolve().parent
SALIDA = {
    "placa-1": "historia-01-movimiento-y-bienestar.jpg",
    "placa-2": "historia-02-5-habitos.jpg",
}
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for html, jpg in SALIDA.items():
        pg.goto((AQUI / f"{html}.html").as_uri())
        pg.wait_for_timeout(400)
        png = AQUI / f"{html}.tmp.png"
        pg.screenshot(path=str(png))
        Image.open(png).convert("RGB").save(AQUI / jpg, quality=90)
        png.unlink()
    b.close()
