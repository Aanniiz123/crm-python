### This is the database file for the project. It contains the database connection and session management.

## this is the library for the database connection and session management.

from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
)

from sqlalchemy.ext.declarative import declarative_base
from core.config import settings

Base = declarative_base()
engine = create_async_engine(
    settings.DATABASE_URL, echo=True)


## this is the seseion maker for the database connection and session management.

session = async_sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False
    )


async def get_db():
    async with session() as db:
        try:
            yield db
        finally:
            await db.close()