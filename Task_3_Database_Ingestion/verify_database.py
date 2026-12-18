
from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    select,
    func,
    text,
)


# Step 1: Connect to database

DATABASE_URL = "sqlite:///database/ecommerce.db"

engine = create_engine(DATABASE_URL)

metadata = MetaData()

orders = Table(
    "orders",
    metadata,
    autoload_with=engine
)


# Step 2: Run verification queries

with engine.connect() as connection:

    print("=" * 45)
    print("DATABASE VERIFICATION REPORT")
    print("=" * 45)

    # Total records
    total_records = connection.execute(
        select(func.count()).select_from(orders)
    ).scalar_one()

    print("\n1. TOTAL RECORDS")
    print("Total orders:", total_records)


    # Duplicate primary keys
    duplicate_query = text("""
        SELECT order_id, COUNT(*)
        FROM orders
        GROUP BY order_id
        HAVING COUNT(*) > 1
    """)

    duplicates = connection.execute(
        duplicate_query
    ).fetchall()

    print("\n2. PRIMARY KEY VALIDATION")
    print("Duplicate order IDs:", len(duplicates))
    print("Status:", "PASS" if not duplicates else "FAIL")


    # Missing values
    null_query = text("""
        SELECT
            SUM(CASE WHEN customer_name IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN price IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN customer_email IS NULL THEN 1 ELSE 0 END)
        FROM orders
    """)

    null_values = connection.execute(
        null_query
    ).fetchone()

    print("\n3. MISSING VALUE CHECK")
    print("Missing customer names:", null_values[0])
    print("Missing prices:", null_values[1])
    print("Missing emails:", null_values[2])


    # Table structure
    columns = connection.execute(
        text("PRAGMA table_info(orders)")
    ).fetchall()

    print("\n4. TABLE STRUCTURE")
    for column in columns:
        print(column[1], "-", column[2])


    # Sample records
    print("\n5. SAMPLE RECORDS")

    sample_query = select(orders).limit(5)

    sample_records = connection.execute(
        sample_query
    ).fetchall()

    for record in sample_records:
        print(record)


    print("\n" + "=" * 45)
    print("VERIFICATION COMPLETED")
    print("=" * 45)


engine.dispose()
