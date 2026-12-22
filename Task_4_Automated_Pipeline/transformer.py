import pandas as pd

def transform_books(books):

    df = pd.DataFrame(books)

    print("\nStarting data transformation...")

    df["price"] = (
        df["price"]
        .str.replace("£", "", regex=False)
        .astype(float)
    )

    rating_mapping = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    df["rating"] = df["rating"].map(rating_mapping)

    df.drop_duplicates(subset=["title"], inplace=True)

    df.dropna(inplace=True)

    df.reset_index(drop=True, inplace=True)

    print("Data transformation completed!")
    print("Total cleaned records:", len(df))

    return df

