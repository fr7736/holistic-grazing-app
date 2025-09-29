from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from backend.db import init_db, SessionLocal
import backend.models as models

app = FastAPI()

# Database
init_db()

@app.get("/api/herds")
def get_herds():
    db = SessionLocal()
    herds = db.query(models.Herd).all()
    return [{"id": h.id, "name": h.name, "lsu": h.lsu} for h in herds]

@app.get("/api/fields")
def get_fields():
    db = SessionLocal()
    fields = db.query(models.Field).all()
    return [{"id": f.id, "name": f.name, "area_ha": f.area_ha} for f in fields]

# Serve React build folder
app.mount("/", StaticFiles(directory="build", html=True), name="frontend")

@app.get("/{full_path:path}")
def serve_react(full_path: str):
    return FileResponse(os.path.join("build", "index.html"))
