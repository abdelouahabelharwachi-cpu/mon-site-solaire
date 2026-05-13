from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models

app = FastAPI()

# Dependency – obtient la session DB depuis models.get_db()
@app.get("/api/items")
def list_items(db: Session = Depends(models.get_db)):
    return db.query(models.Item).all()

@app.post("/api/items")
def create_item(item: models.ItemCreate, db: Session = Depends(models.get_db)):
    db_item = models.Item(name=item.name)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item
