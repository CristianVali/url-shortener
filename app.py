import sqlite3
import os

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI()

def db():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect("data/links.db")
    conn.execute("CREATE TABLE IF NOT EXISTS links (id INTEGER PRIMARY KEY, url TEXT)")
    return conn

@app.post("/shorten")
def shorten(url: str):
    with db() as conn:
        code = conn.execute("INSERT INTO links (url) VALUES (?)", (url,)).lastrowid
    return {"code": code}

@app.get("/{code}")
def go(code: int):
    with db() as conn:
        row = conn.execute("SELECT url FROM links WHERE id = ?", (code,)).fetchone()
    if row is None:
        return {"error": "Nu există"}
    return RedirectResponse(row[0])