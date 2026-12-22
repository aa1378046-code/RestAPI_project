from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

categories = []
next_id = 1


class Category(BaseModel):
    id: int
    name: str


class CategoryCreate(BaseModel):
    name: str


class CategoryUpdate(BaseModel):
    name: str


@app.post("/categories", response_model=Category)
def create_category(data: CategoryCreate):
    global next_id
    category = Category(id=next_id, name=data.name)
    next_id += 1
    categories.append(category)
    return category


@app.get("/categories", response_model=List[Category])
def get_categories():
    return categories


@app.patch("/categories/{category_id}", response_model=Category)
def update_category(category_id: int, data: CategoryUpdate):
    for category in categories:
        if category.id == category_id:
            category.name = data.name
            return category
    raise HTTPException(status_code=404, detail="Category not found")


@app.delete("/categories/{category_id}")
def delete_category(category_id: int):
    for category in categories:
        if category.id == category_id:
            categories.remove(category)
            return {"message": "Deleted"}
    raise HTTPException(status_code=404, detail="Category not found")