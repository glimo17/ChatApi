from pathlib import Path
from typing import Dict, List
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile, status
from pydantic import BaseModel, Field


app = FastAPI(
    title="Simple CRUD API",
    description="A simple in-memory CRUD API built with FastAPI",
    version="1.0.0",
)


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    price: float = Field(..., ge=0)


class Item(ItemCreate):
    id: int


items_db: Dict[int, Item] = {}
next_id = 1
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "FastAPI CRUD is running. Open /docs for Swagger UI."}


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate) -> Item:
    global next_id

    item = Item(id=next_id, **payload.model_dump())
    items_db[next_id] = item
    next_id += 1
    return item


@app.get("/items", response_model=List[Item])
def list_items() -> List[Item]:
    return list(items_db.values())


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    item = items_db.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, payload: ItemCreate) -> Item:
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")

    updated = Item(id=item_id, **payload.model_dump())
    items_db[item_id] = updated
    return updated


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int) -> None:
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")

    del items_db[item_id]
    return None


@app.post("/upload-pdf", status_code=status.HTTP_201_CREATED)
async def upload_pdf(file: UploadFile = File(...)) -> dict[str, str]:
    filename = file.filename or "uploaded.pdf"
    if not filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    safe_name = f"{uuid4().hex}_{Path(filename).name}"
    destination = UPLOAD_DIR / safe_name

    content = await file.read()
    if not content.startswith(b"%PDF"):
        raise HTTPException(status_code=400, detail="Invalid PDF file")

    destination.write_bytes(content)
    await file.close()

    return {
        "message": "PDF uploaded successfully",
        "filename": safe_name,
        "path": str(destination),
    }
