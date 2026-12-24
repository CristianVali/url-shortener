# url-shortener

URL shortener cu FastAPI, SQLite și Docker.

## Funcționalități

- `POST /shorten?url=...` salvează un link și întoarce un cod
- `GET /{code}` redirecționează la linkul original
- datele persistă într-un Docker volume

## Rulare

```bash
docker build -t url-shortener .
docker run --rm -p 8000:8000 -v links-data:/app/data url-shortener
```

Documentația interactivă: http://localhost:8000/docs

În GitHub Codespaces, deschide portul 8000 din tabul **Ports** și adaugă `/docs`.

## Limitări

Linkurile primite nu sunt validate.
