from fastapi import FastAPI, HTTPException, Depends, Request
from sqlalchemy.orm import Session
from typing import List

from database import engine, get_db
from models import Base, CategoryDB
from schemas import Category, CategoryCreate, CategoryUpdate


# Base.metadata.create_all(bind=engine)

app = FastAPI(title="Categories API")
request_count = 0


@app.middleware("http")
async def count_requests_middleware(request: Request, call_next):
    global request_count
    request_count += 1
    response = await call_next(request)
    response.headers["X-Request-Number"] = str(request_count)
    return response






@app.post("/categories", response_model=Category)
def create_category(data: CategoryCreate, db: Session = Depends(get_db)):
    category = CategoryDB(name=data.name)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


@app.get("/categories", response_model=List[Category])
def get_categories(db: Session = Depends(get_db)):
    return db.query(CategoryDB).all()


@app.get("/categories/{category_id}", response_model=Category)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(CategoryDB).filter(CategoryDB.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


@app.patch("/categories/{category_id}", response_model=Category)
def update_category(
    category_id: int,
    data: CategoryUpdate,
    db: Session = Depends(get_db),
):
    category = db.query(CategoryDB).filter(CategoryDB.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    category.name = data.name
    db.commit()
    db.refresh(category)
    return category


@app.delete("/categories/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(CategoryDB).filter(CategoryDB.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    db.delete(category)
    db.commit()
    return {"message": "Deleted"}