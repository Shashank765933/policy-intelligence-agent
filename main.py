from src.data_loader import load_data
from src.preprocessing import clean_text
from src.sentiment import get_sentiment
from src.topic_modeling import extract_topics
from src.embeddings import embed_texts, model
from src.vector_store import build_faiss_index
from src.rag import retrieve
from src.agent import route_query
from src.report import generate_report

print("Main started...")

# --------------------
# DATA LOADING
# --------------------
CSV_PATH = "data/sentiment140.csv"
KEYWORD = "i"

df = load_data(CSV_PATH, KEYWORD)

# --------------------
# PREPROCESSING
# --------------------
df["clean_sentence"] = df["sentence"].apply(clean_text)

# --------------------
# SENTIMENT
# --------------------
df["predicted_sentiment"] = df["clean_sentence"].apply(get_sentiment)

# --------------------
# TOPIC MODELING
# --------------------
topics = extract_topics(df["clean_sentence"])

print("\nTOPICS FOUND:")
for idx, words in topics:
    print(f"Topic {idx}: {words}")

# --------------------
# RAG (EMBEDDINGS + FAISS)
# --------------------
print("\nBuilding embeddings...")
embeddings = embed_texts(df["clean_sentence"])
index = build_faiss_index(embeddings)

query = "feeling bad at work"
query_embedding = model.encode([query])
results = retrieve(query_embedding, index, df["sentence"].tolist())

print("\nRAG RESULTS:")
for r in results:
    print("-", r)

# --------------------
# AGENT LOGIC
# --------------------
user_query = "What are people feeling about work?"
route = route_query(user_query)

print("\nAGENT ROUTE:", route)

if route == "sentiment":
    print("\nSENTIMENT SUMMARY:")
    print(df["predicted_sentiment"].value_counts())

elif route == "topics":
    print("\nTOPIC SUMMARY:")
    print(topics)

else:
    print("\nRAG RESPONSE:")
    for r in results:
        print("-", r)

# --------------------
# EXECUTIVE REPORT
# --------------------
print("\n" + generate_report(df, topics))