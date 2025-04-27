from sqlalchemy import create_engine, MetaData
import databases

DATABASE_URL = "postgresql+asyncpg://postgres:postgres@localhost:5432/bookdb"

database = databases.Database(DATABASE_URL)
metadata = MetaData()

engine = create_engine(
    DATABASE_URL.replace('+asyncpg', ''),
)

# create tables later from models.py
