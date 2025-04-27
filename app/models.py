from sqlalchemy import Table, Column, Integer, String
from .database import metadata

books = Table(
    "books",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String),
    Column("author", String),
)
