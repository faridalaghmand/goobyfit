# Gooby Bar

Gooby Bar is a Persian-language bakery storefront for New York-style cookies, brownies, handmade chocolates, and gift boxes. The site uses a right-to-left layout and runs on Python, Flask, Jinja, CSS, and vanilla JavaScript.

[Visit the live storefront](https://goobyfit.com/) · [Browse the catalogue](https://goobyfit.com/shop)

[![Gooby Bar homepage featuring cookies, brownies, and chocolate truffles](docs/screenshots/homepage.jpg)](https://goobyfit.com/)

## Features

- Browse 20 sample products across four categories, search by name, and sort by price.
- See package sizes, prices in Iranian toman, ingredients, and allergens on product pages.
- Build a basket in the browser and get a quote with quantities and totals validated by the server.
- Coordinate orders through an optional WhatsApp link. Payment is handled outside the application.

The catalogue starts in demo mode with illustrative products, prices, and photos. The application uses a file-based catalogue and a browser-stored basket.

## Catalogue preview

[![Gooby Bar catalogue showing category filters, search, and four sample products](docs/screenshots/catalogue.jpg)](https://goobyfit.com/shop)

## Run locally

Requires Python 3.10 or later. Run these commands from the repository root.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run_local.py
```

**macOS or Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run_local.py
```

Open [the local storefront](http://127.0.0.1:5000). The local server runs on Waitress and listens on the loopback interface.

## Catalogue and configuration

Edit [catalog.py](catalog.py) to update the catalogue. HTML templates are in [templates/](templates/) and storefront styles, scripts, fonts, and images are in [static/](static/). See [ASSETS.md](ASSETS.md) for asset credits and image sources.

| Environment variable | Purpose |
| --- | --- |
| `DEMO_CATALOG` | Defaults to `1`. Set to `0` after replacing the sample catalogue and verifying business, ingredient, and fulfilment details. |
| `WHATSAPP_NUMBER` | An international-format number containing digits only. With demo mode off, it enables the WhatsApp link after basket review. |
| `SECRET_KEY` | The Flask session signing key. Set a private random value in production. By default, the app generates a key in `instance/secret.key`. |
| `COOKIE_SECURE` | Set to `1` on HTTPS deployments to mark session cookies as secure. |

## Deploy

On cPanel or CloudLinux, place the application in a dedicated directory outside the public document root. In **Setup Python App**, choose Python 3.10 or later, set the startup file to `passenger_wsgi.py` and the entry point to `application`, then install `requirements.txt`. Set the production environment variables, enable HTTPS, and restart the app. Keep the local virtual environment, instance directory, and credentials out of deployment bundles.

On a VPS, serve `app:app` through a production WSGI server behind an HTTPS reverse proxy. After deployment, check `/health`, the homepage, product browsing, and basket quotes.

## Run tests

With the virtual environment active and dependencies installed, run:

```sh
python -m pip install pytest
python -m pytest -q
```
