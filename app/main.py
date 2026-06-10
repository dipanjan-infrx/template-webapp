"""A deliberately tiny Azure App Service web app (the platform demo prop).

Reads its environment name from config (env var), never hardcoded, so the same
code runs in dev and prod and just reports where it is.
"""
import os

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Web App")

ENVIRONMENT = os.getenv("ENVIRONMENT", "local")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "env": ENVIRONMENT}


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Web App</title>
    <style>
      body {{ font-family: -apple-system, system-ui, sans-serif; display: grid;
              place-items: center; height: 100vh; margin: 0; background: #0f172a;
              color: #e2e8f0; }}
      .card {{ text-align: center; }}
      h1 {{ font-size: 2.5rem; margin: 0 0 .5rem; }}
      .env {{ font-size: 1.25rem; color: #34d399; }}
      code {{ background: #1e293b; padding: .15rem .4rem; border-radius: 4px; }}
    </style>
  </head>
  <body>
    <div class="card">
      <h1>🌐 Web App</h1>
      <p class="env">running in <strong>{ENVIRONMENT}</strong></p>
      <p>health: <code>/health</code></p>
    </div>
  </body>
</html>"""
