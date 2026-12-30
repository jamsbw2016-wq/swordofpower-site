import os
from datetime import date

from flask import Flask, render_template

app = Flask(__name__)

# Valores padrão limpos; em produção podem ser sobrescritos por variáveis
# de ambiente no painel do Render (Settings > Environment), sem editar código.
SITE = {
    "game_name": "SwordOfPower",
    "tagline": "Empunhe sua espada, enfrente inimigos e prove seu poder.",
    "game_url": os.environ.get("GAME_URL", "#"),
    "controller": os.environ.get("CONTROLLER_NAME", "EmpreendimentosMS"),
    "contact_email": os.environ.get("CONTACT_EMAIL", "empreedimentosms20@gmail.com"),
    "dpo_email": os.environ.get("DPO_EMAIL", "empreedimentosms20@gmail.com"),
    "forum": os.environ.get("FORUM_CITY", "Ribeirão Preto/SP"),
    "updated_at": "30/12/2026",
}


@app.context_processor
def inject_globals():
    return {"site": SITE, "year": date.today().year}


@app.route("/")
def index():
    return render_template("index.html", title="Início")


@app.route("/privacidade")
def privacy():
    return render_template("privacy.html", title="Política de Privacidade")


@app.route("/termos")
def terms():
    return render_template("terms.html", title="Termos de Serviço")


if __name__ == "__main__":
    # Local: python app.py | Produção: Gunicorn (ver Procfile/render.yaml)
    debug = os.environ.get("FLASK_DEBUG", "").lower() in {"1", "true", "yes"}
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=debug)
