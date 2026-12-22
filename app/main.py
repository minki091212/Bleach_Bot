from fastapi import FastAPI
from obot_rag import obot_router
from obot_rag.router import router as obot_router

app = FastAPI()

app.include_router(obot_router)
