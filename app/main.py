from fastapi import FastAPI
from obot_rag import obot_router

app = FastAPI()

app.include_router(obot_router)
