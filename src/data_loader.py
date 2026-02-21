import pandas as pd

def load_data(csv_path, keyword, limit=10000):
    """
    Load Sentiment140-style data with columns: sentence, sentiment
    """
    df = pd.read_csv(csv_path, encoding="latin-1")

    # Ensure sentence is string
    df["sentence"] = df["sentence"].astype(str)

    # Filter by keyword
    df = df[df["sentence"].str.contains(keyword, case=False, na=False)]

    return df.head(limit)