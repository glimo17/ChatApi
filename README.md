# FastAPI Simple CRUD API

Simple Python Web API using FastAPI with automatic Swagger docs.

## Features
- Create item
- Read all items
- Read item by ID
- Update item
- Delete item
- Upload PDF file to project folder
- Swagger UI at `/docs`

## Requirements
- Python 3.10+

## Setup and Run (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Open in Browser
- API root: http://127.0.0.1:8000/
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints
- `POST /items`
- `GET /items`
- `GET /items/{item_id}`
- `PUT /items/{item_id}`
- `DELETE /items/{item_id}`
- `POST /upload-pdf` (form-data key: `file`)
