import pandas as pd
from sqlalchemy import create_engine, Column, String, Float, Integer
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.dialects.sqlite import insert


DATABASE_URL = "sqlite:///database/books.db"

engine = create_engine(DATABASE_URL)

Base = declarative_base()

class Book(Base):

    __tablename__ = "books"

    title = Column(String, primary_key=True)
    price = Column(Float)
    availability = Column(String)
    rating = Column(Integer)


Base.metadata.create_all(engine)


def load_books(df):

    print("\nStarting database loading...")

    records = df.to_dict(orient="records")

    if not records:
        print("No records available to load.")
        return 0

    with engine.begin() as connection:

        statement = insert(Book).values(records)

        statement = statement.on_conflict_do_update(
            index_elements=["title"],
            set_={
                "price": statement.excluded.price,
                "availability": statement.excluded.availability,
                "rating": statement.excluded.rating
            }
        )

        connection.execute(statement)

    print("Database loading completed!")
    print("Total records processed:", len(records))

    return len(records)
