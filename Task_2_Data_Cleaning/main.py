
import pandas as pd
import re


# ==========================================
# 1. LOAD RAW DATASET
# ==========================================

input_file = "data/raw/raw_data.csv"

df = pd.read_csv(input_file, dtype="str")

original_rows = len(df)

print("\n========== RAW DATASET ==========")
print("Dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

print("\nInitial missing values:")
print(df.isnull().sum())


# ==========================================
# 2. CREATE A WORKING COPY
# ==========================================

cleaned_df = df.copy()


# ==========================================
# 3. CLEAN TEXT COLUMNS
# ==========================================

text_columns = [
    "order_id",
    "customer_name",
    "product",
    "category",
    "quantity",
    "order_date",
    "shipping_date",
    "payment_method",
    "customer_email"
]

for column in text_columns:
    cleaned_df[column] = cleaned_df[column].str.strip()

    cleaned_df[column] = cleaned_df[column].replace(
        "", pd.NA
    )


# ==========================================
# 4. HANDLE MISSING CUSTOMER NAMES
# ==========================================

missing_names_before = int(
    cleaned_df["customer_name"].isna().sum()
)

cleaned_df["customer_name"] = cleaned_df[
    "customer_name"
].fillna("Unknown")


# ==========================================
# 5. NORMALIZE CURRENCY / PRICE
# ==========================================

cleaned_df["price"] = (
    cleaned_df["price"]
    .str.replace(r"₹|Rs\.?|INR", "", regex=True)
    .str.replace(",", "", regex=False)
    .str.strip()
)

cleaned_df["price"] = pd.to_numeric(
    cleaned_df["price"],
    errors="coerce"
)

# Identify negative prices
negative_price_mask = cleaned_df["price"] < 0

negative_price_count = int(
    negative_price_mask.sum()
)

# Negative prices are invalid, so convert them to missing values
cleaned_df.loc[negative_price_mask, "price"] = pd.NA


# ==========================================
# 6. NORMALIZE QUANTITY
# ==========================================

cleaned_df["quantity"] = (
    cleaned_df["quantity"]
    .str.lower()
    .replace({
        "two": "2"
    })
)

cleaned_df["quantity"] = pd.to_numeric(
    cleaned_df["quantity"],
    errors="coerce"
)

cleaned_df["quantity"] = cleaned_df[
    "quantity"
].astype("Int64")


# ==========================================
# 7. NORMALIZE DATES
# ==========================================

def clean_date(value):

    if pd.isna(value):
        return pd.NaT

    value = str(value).strip()

    # ISO format: YYYY-MM-DD
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return pd.to_datetime(
            value,
            format="%Y-%m-%d",
            errors="coerce"
        )

    # Other formats: DD/MM/YYYY or textual month formats
    return pd.to_datetime(
        value,
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )


cleaned_df["order_date"] = cleaned_df[
    "order_date"
].apply(clean_date)

cleaned_df["shipping_date"] = cleaned_df[
    "shipping_date"
].apply(clean_date)

invalid_order_dates = int(
    cleaned_df["order_date"].isna().sum()
)

invalid_shipping_dates = int(
    cleaned_df["shipping_date"].isna().sum()
)


# ==========================================
# 8. VALIDATE CUSTOMER EMAILS
# ==========================================

email_pattern = (
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)

invalid_email_mask = (
    cleaned_df["customer_email"].notna()
    & ~cleaned_df["customer_email"].str.match(
        email_pattern,
        na=False
    )
)

invalid_email_count = int(
    invalid_email_mask.sum()
)

# Replace invalid email addresses with missing values
cleaned_df.loc[
    invalid_email_mask,
    "customer_email"
] = pd.NA


# ==========================================
# 9. REMOVE DUPLICATE RECORDS
# ==========================================

# Compare all columns except order_id.
# This identifies records with identical order details.

duplicate_subset = [
    column
    for column in cleaned_df.columns
    if column != "order_id"
]

duplicates_found = int(
    cleaned_df.duplicated(
        subset=duplicate_subset
    ).sum()
)

cleaned_df = cleaned_df.drop_duplicates(
    subset=duplicate_subset,
    keep="first"
)

rows_after_deduplication = len(cleaned_df)


# ==========================================
# 10. SCHEMA VALIDATION
# ==========================================

expected_columns = [
    "order_id",
    "customer_name",
    "product",
    "category",
    "price",
    "quantity",
    "order_date",
    "shipping_date",
    "payment_method",
    "customer_email"
]

column_check = cleaned_df.columns.tolist() == expected_columns

order_id_check = (
    cleaned_df["order_id"].notna().all()
    and cleaned_df["order_id"].is_unique
)

price_type_check = pd.api.types.is_numeric_dtype(
    cleaned_df["price"]
)

quantity_type_check = pd.api.types.is_integer_dtype(
    cleaned_df["quantity"]
)

date_type_check = (
    pd.api.types.is_datetime64_any_dtype(
        cleaned_df["order_date"]
    )
    and pd.api.types.is_datetime64_any_dtype(
        cleaned_df["shipping_date"]
    )
)

nonnegative_price_check = (
    cleaned_df["price"].dropna().ge(0).all()
)

positive_quantity_check = (
    cleaned_df["quantity"].dropna().gt(0).all()
)

date_order_check = (
    (
        cleaned_df["order_date"].isna()
        | cleaned_df["shipping_date"].isna()
        | (
            cleaned_df["order_date"]
            <= cleaned_df["shipping_date"]
        )
    ).all()
)

validation_checks = {
    "Column names and order are correct": column_check,
    "Order IDs are present and unique": order_id_check,
    "Price column has a numeric data type": price_type_check,
    "Quantity column has an integer data type": quantity_type_check,
    "Date columns have datetime data types": date_type_check,
    "Valid prices are non-negative": nonnegative_price_check,
    "Valid quantities are positive": positive_quantity_check,
    "Order dates do not occur after shipping dates": date_order_check
}


# ==========================================
# 11. GENERATE DATA VALIDATION REPORT
# ==========================================

missing_values = cleaned_df.isna().sum()

report_lines = []

report_lines.append("DATA CLEANING AND VALIDATION REPORT")
report_lines.append("=" * 45)

report_lines.append(
    f"Original number of rows: {original_rows}"
)

report_lines.append(
    f"Rows after duplicate removal: {rows_after_deduplication}"
)

report_lines.append(
    f"Duplicate records removed: {duplicates_found}"
)

report_lines.append(
    f"Missing customer names replaced: {missing_names_before}"
)

report_lines.append(
    f"Negative prices corrected: {negative_price_count}"
)

report_lines.append(
    f"Invalid email addresses corrected: {invalid_email_count}"
)

report_lines.append(
    f"Invalid or missing order dates: {invalid_order_dates}"
)

report_lines.append(
    f"Invalid or missing shipping dates: {invalid_shipping_dates}"
)

report_lines.append("\nSCHEMA VALIDATION")
report_lines.append("-" * 45)

for check_name, result in validation_checks.items():

    status = "PASS" if result else "FAIL"

    report_lines.append(
        f"{check_name}: {status}"
    )

report_lines.append("\nMISSING VALUES AFTER CLEANING")
report_lines.append("-" * 45)

report_lines.append(
    missing_values.to_string()
)

report_lines.append("\nFINAL DATA TYPES")
report_lines.append("-" * 45)

report_lines.append(
    cleaned_df.dtypes.to_string()
)

report_lines.append("\nEND OF REPORT")


# Save the validation report
with open(
    "validation_report.txt",
    "w",
    encoding="utf-8"
) as report_file:

    report_file.write("\n".join(report_lines))


# ==========================================
# 12. SAVE CLEANED DATASET
# ==========================================

output_file = "data/cleaned/cleaned_data.csv"

cleaned_df.to_csv(
    output_file,
    index=False
)


# ==========================================
# 13. DISPLAY FINAL RESULTS
# ==========================================

print("\n========== CLEANING SUMMARY ==========")

print("Original rows:", original_rows)

print(
    "Rows after cleaning:",
    len(cleaned_df)
)

print(
    "Duplicate records removed:",
    duplicates_found
)

print(
    "Negative prices corrected:",
    negative_price_count
)

print(
    "Invalid emails corrected:",
    invalid_email_count
)

print(
    "Invalid order dates:",
    invalid_order_dates
)

print("\nFinal missing values:")
print(cleaned_df.isnull().sum())

print("\nFinal data types:")
print(cleaned_df.dtypes)

print("\n========== SCHEMA VALIDATION ==========")

for check_name, result in validation_checks.items():

    status = "PASS" if result else "FAIL"

    print(f"{check_name}: {status}")

print("\nCleaned dataset saved to:", output_file)

print("Validation report saved to: validation_report.txt")

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")


