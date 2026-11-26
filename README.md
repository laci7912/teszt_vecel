# teszt_vercel

Egyszerű Flask oldal, Vercel deployra felkészítve.

## Fájlok

```
api/index.py            # Flask app (Vercel entrypoint)
api/templates/index.html
api/static/style.css
requirements.txt
vercel.json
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

| Metódus | Útvonal      | Leírás                          |
| ------- | ------------ | ------------------------------- |
| GET     | `/`          | Kezdőlap                        |
| GET     | `/api/hello` | JSON üdvözlés időbélyeggel      |
| POST    | `/api/greet` | `{"name": "..."}` → üdvözlés    |

## Deploy Vercelre

```bash
npm i -g vercel   # ha még nincs
vercel            # előnézet
vercel --prod     # éles
```

A `vercel.json` minden kérést az `api/index.py` Flask apphoz irányít,
így a Flask maga szolgálja ki a sablonokat és a statikus fájlokat.
