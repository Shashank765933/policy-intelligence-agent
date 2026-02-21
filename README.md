# Policy Intelligence Agent

An end-to-end **NLP-based Policy Intelligence System** that analyzes public sentiment and discussion themes from social media–style text data and generates executive-level insights. The system combines **sentiment analysis, topic modeling, semantic search (RAG)**, and a lightweight **agent** to route user queries.

---

## 📌 Project Overview

This project was built as an assignment to demonstrate practical NLP engineering skills using Python. It processes a real-world text dataset (Sentiment140-style), extracts insights, and presents them in a form suitable for **policy analysis and decision-making**.

The system answers questions like:
- *What is the overall public sentiment?*
- *What topics are people talking about?*
- *What are people feeling about work-related issues?*

---

## 🧠 Key Features

- **Data Ingestion**: Load and filter large text datasets
- **Text Preprocessing**: Clean and normalize raw text
- **Sentiment Analysis**: Classify text as Positive / Negative / Neutral (VADER)
- **Topic Modeling**: Discover discussion themes using LDA
- **Semantic Search (RAG)**:
  - Sentence embeddings using `sentence-transformers`
  - FAISS vector database for similarity search
- **Agent Logic**: Automatically route queries to the correct analysis tool
- **Executive Policy Report**: Human-readable summary with risk insights

---

## 🗂️ Project Structure

```
policy-intelligence-agent/
│
├── data/
│   └── sentiment140.csv
│
├── src/
│   ├── data_loader.py        # Load and filter dataset
│   ├── preprocessing.py     # Text cleaning
│   ├── sentiment.py          # Sentiment analysis (VADER)
│   ├── topic_modeling.py     # LDA topic extraction
│   ├── embeddings.py         # Sentence embeddings
│   ├── vector_store.py       # FAISS index
│   ├── rag.py                # Semantic retrieval
│   ├── agent.py              # Query routing logic
│   └── report.py             # Executive insight report
│
├── main.py                   # Entry point
├── requirements.txt          # Dependencies
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone <your-repo-url>
cd policy-intelligence-agent
```

### 2️⃣ Create Virtual Environment (Windows)

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

```bash
python main.py
```

On first run, required NLP models will be downloaded automatically.

---

## 📊 Sample Output

- Sentiment distribution (counts + percentages)
- Key discussion topics
- Semantic search results for a user query
- Executive policy insight report

Example insight:
> *High negative sentiment around work-related topics may indicate public dissatisfaction and stress.*

---

## 🧪 Dataset

- Sentiment140-style dataset
- Columns:
  - `sentence`: text content
  - `sentiment`: numeric sentiment label

---

## ⚠️ Limitations

- Topic modeling quality depends on preprocessing choices
- VADER is lexicon-based and may misinterpret sarcasm
- Dataset reflects historical Twitter language
- Confidence score is heuristic (not a probabilistic guarantee)

---

## 🚀 Future Improvements

- Add transformer-based sentiment classifier
- Improve preprocessing (lemmatization, emoji handling)
- Interactive CLI or web dashboard
- Real-time data ingestion

---

## 👤 Author

**Shashank Verma**  
Computer Science (AI) – Final Year

---

## ✅ Status

✔ Assignment requirements fully implemented
✔ Ready for submission and demo

