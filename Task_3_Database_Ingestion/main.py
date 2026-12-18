import pandas as pd

from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    String,
    Float,
    Integer,
    Date,
    select,
)

from sqlalchemy.dialects.sqlite import insert


# STEP 1: Read cleaned dataset

file_path = "../Task_2_Data_Cleaning/data/cleaned/cleaned_data.csv"

df = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print("Total incoming records:", len(df))


# STEP 2: Create SQLite database engine

DATABASE_URL = "sqlite:///database/ecommerce.db"

engine = create_engine(DATABASE_URL)


# STEP 3: Define database schema

metadata = MetaData()

orders = Table(
    "orders",
    metadata,

    Column("order_id", String, primary_key=True),
    Column("customer_name", String),
    Column("product", String),
    Column("category", String),
    Column("price", Float),
    Column("quantity", Integer),
    Column("order_date", Date),
    Column("shipping_date", Date),
    Column("payment_method", String),
    Column("customer_email", String),
)


# STEP 4: Create table if it does not exist

metadata.create_all(engine)

print("\nOrders table is ready!")


# STEP 5: Prepare records for insertion

df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
).dt.date

df["shipping_date"] = pd.to_datetime(
    df["shipping_date"], errors="coerce"
).dt.date

records = df.astype(object).where(
    pd.notna(df), None
).to_dict(orient="records")


# STEP 6: Perform UPSERT

try:

    with engine.begin() as connection:

        statement = insert(orders)

        upsert_statement = statement.on_conflict_do_update(
            index_elements=["order_id"],
            set_={
                column: statement.excluded[column]
                for column in df.columns
                if column != "order_id"
            }
        )

        connection.execute(upsert_statement, records)

    print("\nUpsert completed successfully!")

except Exception as error:

    print("\nDatabase operation failed!")
    print("Error:", error)


# STEP 7: Verify database records

with engine.connect() as connection:

    query = select(orders)
    rows = connection.execute(query).fetchall()

    print("\nDATABASE VERIFICATION")
    print("---------------------")
    print("Total records in database:", len(rows))

    for row in rows[:5]:
        print(row)
