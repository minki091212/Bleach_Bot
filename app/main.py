from pathlib import Path

from dotenv import load_dotenv
load_dotenv(Path(__file__).parent.parent / ".env")

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from obot_rag.router import router as obot_router

app = FastAPI()

app.include_router(obot_router)

_FRONTEND = Path(__file__).parent.parent / "frontend"
app.mount("/static", StaticFiles(directory=_FRONTEND), name="static")


@app.get("/")
def index():
    return FileResponse(_FRONTEND / "index.html")
