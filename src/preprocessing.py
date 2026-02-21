import re

def clean_text(text: str) -> str:
    """
    Clean tweet text:
    - lowercase
    - remove URLs
    - remove mentions
    - remove special characters
    """
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)   # remove URLs
    text = re.sub(r"@\w+", "", text)             # remove mentions
    text = re.sub(r"[^a-z\s]", "", text)         # keep only letters
    text = re.sub(r"\s+", " ", text)             # remove extra spaces
    return text.strip()