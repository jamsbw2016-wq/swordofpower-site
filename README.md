# SwordOfPower — Site

Site institucional/landing page do minijogo **SwordOfPower** (TikTok), com
`Política de Privacidade` (LGPD) e `Termos de Serviço`.

Stack: **Python + Flask 3** (templates Jinja2), CSS/JS próprios em `static/`,
servidor de produção **Gunicorn**.

## Estrutura

```
app.py                  # rotas: /, /privacidade, /termos
templates/              # base.html, index.html, privacy.html, terms.html
static/
  icon.png
  css/style.css
  js/main.js
requirements.txt        # Flask + gunicorn
Procfile                # comando de inicialização (web)
render.yaml             # Blueprint do Render
.python-version
.env.example            # variáveis de ambiente (modelo)
```

## Rodando localmente

```bash
pip install -r requirements.txt
python app.py
# abre http://127.0.0.1:5000
```

Com debug (recarga automática): defina `FLASK_DEBUG=1` antes de rodar ou use
`flask --app app run --debug`.

> No Windows, o Gunicorn não roda — use `python app.py` localmente.
> Ele é usado apenas em produção (Linux/Render).

## Variáveis de ambiente

| Variável         | Padrão                          | Descrição                     |
| ---------------- | ------------------------------- | ----------------------------- |
| `GAME_URL`       | `#`                             | Link oficial do jogo (TikTok) |
| `CONTACT_EMAIL`  | `empreedimentosms20@gmail.com`  | E-mail de contato             |
| `DPO_EMAIL`      | `empreedimentosms20@gmail.com`  | Encarregado (DPO/LGPD)        |
| `CONTROLLER_NAME`| `EmpreendimentosMS`             | Controlador dos dados         |
| `FORUM_CITY`     | `Ribeirão Preto/SP`             | Foro dos Termos               |
| `PORT`           | `5000`                          | Porta (o Render injeta a dele)|
| `FLASK_DEBUG`    | desligado                       | `1` liga o debug local        |

## Deploy no Render

O projeto já está pronto: `render.yaml` + `Procfile` configuram o serviço.

1. Suba esta pasta para um repositório no **GitHub** (com o `.gitignore`
   incluso; **não** suba `.env` nem `__pycache__`).
2. Em [dashboard.render.com](https://dashboard.render.com) → **New +** →
   **Blueprint** (recomendado: o Render lê o `render.yaml` sozinho) ou
   **Web Service** apontando para o repositório.
3. Se criar manualmente como Web Service, use:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 120`
   - **Python Version:** `3.12.4` (já está em `.python-version`/`render.yaml`)
4. Em **Settings → Environment**, defina `GAME_URL` com o link oficial do
   jogo no TikTok (e ajuste os demais e-mails/cidade, se necessário).
5. O **Deploy** é disparado automaticamente; a URL pública será exibida no
   topo do serviço (algo como `https://swordofpower-site.onrender.com`).

Notas:

- O plano **free** do Render "dorme" após inatividade — a primeira visita
  após esse período pode demorar ~30–60s para acordar. É esperado.
- `healthCheckPath: /` já está definido no `render.yaml`.
- Cada novo `push` na branch principal gera um novo deploy.

## Hospedagem na HostGator (cPanel compartilhado)

Hospedagem compartilhada **não roda Flask/Python** — use a versão estática:

```bash
python scripts/export_static.py   # gera static-site/ e swordofpower-site-hostgator.zip
```

1. Ative o SSL grátis: cPanel → **SSL/TLS Status → Run AutoSSL** (o `.htaccess`
   gerado força HTTPS; se der erro de certificado, aguarde/conclua o AutoSSL).
2. cPanel → **Gerenciador de Arquivos → `public_html`** (se o domínio for
   adicional, crie-o antes em **Domínios → Domínios Adicionais**).
3. Envie `swordofpower-site-hostgator.zip`, clique em **Extrair** e verifique
   se `index.html` ficou na raiz de `public_html` (não dentro de uma subpasta).
4. Acesse o domínio e confira `/`, `/privacidade/` e `/termos/`.
