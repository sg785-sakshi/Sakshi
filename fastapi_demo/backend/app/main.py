from fastapi import FastAPI
from api import user

app = FastAPI()

app.include_router(user.router, prefix="/v1", tags=["Users"])
