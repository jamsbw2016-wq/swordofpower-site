"""Exporta o site Flask para HTML estatico (hospedagem compartilhada/cPanel).

Uso:  python scripts/export_static.py
Saida:
  static-site/                          arquivos prontos para public_html
  swordofpower-site-hostgator.zip       ZIP com os arquivos na raiz do ZIP
                                        (extrair direto dentro de public_html)
"""

import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app import app  # noqa: E402
OUT = ROOT / "static-site"
ZIP_PATH = ROOT / "swordofpower-site-hostgator.zip"

PAGES = {
    "/": "index.html",
    "/privacidade": "privacidade/index.html",
    "/termos": "termos/index.html",
}

HTACCESS = """\
DirectoryIndex index.html
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
"""


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    client = app.test_client()
    for route, rel in PAGES.items():
        response = client.get(route)
        assert response.status_code == 200, f"{route} retornou {response.status_code}"
        html = response.get_data(as_text=True)
        # og:image canonico do Flask (host padrao localhost) -> caminho relativo
        html = html.replace("http://localhost/static/", "/static/")
        # Pastas estaticas com barra final (evita redirect do Apache)
        html = html.replace('href="/privacidade"', 'href="/privacidade/"')
        html = html.replace('href="/termos"', 'href="/termos/"')

        dest = OUT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html, encoding="utf-8")
        print(f"  {route:15} -> {rel}")

    shutil.copytree(ROOT / "static", OUT / "static")
    (OUT / ".htaccess").write_text(HTACCESS, encoding="utf-8")

    if ZIP_PATH.exists():
        ZIP_PATH.unlink()
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in sorted(OUT.rglob("*")):
            if file.is_file():
                zf.write(file, file.relative_to(OUT))
    print(f"\nZIP pronto: {ZIP_PATH.name} ({ZIP_PATH.stat().st_size / 1e6:.2f} MB)")
    print("Suba este ZIP no cPanel > Gerenciador de Arquivos > public_html e extraia.")


if __name__ == "__main__":
    main()
