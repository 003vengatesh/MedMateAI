from fastapi import FastAPI
from app.api import routes
from .db import users_collection

app = FastAPI(title="MedMetAI API")
app.include_router(routes.router)

@app.get("/")
def root():
    return {"message" : "MedMetAI Backend Running"}

@app.get("/test-db")
def test_db():
    users_collection.insert_one({"name" : "Test User"})
    count = users_collection.count_documents({})
    return {"total_users": count}