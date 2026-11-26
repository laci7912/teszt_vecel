# teszt_vercel

Egyszerű Flask oldal, Vercel deployra felkészítve.

## Fájlok

```
app.py                  # Flask app (a Vercel innen veszi az "app" példányt)
templates/index.html    # kezdőlap
static/style.css        # stílus
requirements.txt
run.py                  # helyi futtatás
```

## Helyi futtatás

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python run.py
```

Ezután: http://127.0.0.1:5000

## Végpontok

| Metódus | Útvonal      | Leírás                       |
| ------- | ------------ | ---------------------------- |
| GET     | `/`          | Kezdőlap                     |
| GET     | `/api/hello` | JSON üdvözlés időbélyeggel   |
| POST    | `/api/greet` | `{"name": "..."}` → üdvözlés |

## Deploy Vercelre

```bash
npx vercel            # előnézet
npx vercel --prod     # éles
```

A Vercel Python runtime a projekt gyökerében keresi az `app` nevű
Flask példányt és minden kérést annak ad át, ezért **nem kell**
`vercel.json` és nem kell `rewrites`. A korábbi `api/index.py` +
`rewrites` felállás azért adott 404-et, mert a rewrite lecserélte a
kérés útvonalát (`/` → `/api/index`), így a Flask egyik saját route-ját
sem találta.
