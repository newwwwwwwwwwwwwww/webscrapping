from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from pathlib import Path

from .api import router as api_router

app = FastAPI(title="Freshservice RAG")

BASE_DIR = Path(__file__).resolve().parent.parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

app.include_router(api_router, prefix="/api")
