from fastapi import FastAPI

from conf.db import Base, engine
from routes.contacts import router as contacts_router
import models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GOIT Python Web HW08",
    description="REST API for managing contacts",
    version="1.0.0",
)

app.include_router(contacts_router)


@app.get("/")
def read_root():
    return {"message": "Contacts API is running"}