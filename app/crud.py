from .models import books
from .database import database
from .schemas import Book
from typing import List

async def create_book(book: Book):
    query = books.insert().values(id=book.id, title=book.title, author=book.author)
    await database.execute(query)
    return book

async def get_books() -> List[Book]:
    query = books.select()
    return await database.fetch_all(query)

async def get_book(book_id: int):
    query = books.select().where(books.c.id == book_id)
    return await database.fetch_one(query)

async def update_book(book_id: int, book: Book):
    query = books.update().where(books.c.id == book_id).values(title=book.title, author=book.author)
    await database.execute(query)
    return book

async def delete_book(book_id: int):
    query = books.delete().where(books.c.id == book_id)
    await database.execute(query)
