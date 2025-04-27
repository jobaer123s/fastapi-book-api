from fastapi import FastAPI, HTTPException
from . import database, crud, schemas
from typing import List

app = FastAPI()

@app.on_event("startup")
async def startup():
    await database.database.connect()
    database.metadata.create_all(database.engine)

@app.on_event("shutdown")
async def shutdown():
    await database.database.disconnect()

@app.post("/books", response_model=schemas.Book)
async def create_book(book: schemas.Book):
    return await crud.create_book(book)

@app.get("/books", response_model=List[schemas.Book])
async def get_books():
    return await crud.get_books()

@app.get("/books/{book_id}", response_model=schemas.Book)
async def get_book(book_id: int):
    result = await crud.get_book(book_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return result

@app.put("/books/{book_id}", response_model=schemas.Book)
async def update_book(book_id: int, book: schemas.Book):
    return await crud.update_book(book_id, book)

@app.delete("/books/{book_id}")
async def delete_book(book_id: int):
    await crud.delete_book(book_id)
    return {"message": "Book deleted successfully"}
