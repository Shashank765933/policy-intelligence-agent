from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation

def extract_topics(texts, n_topics=3, n_words=5):
    """
    Extract top topics using LDA
    """
    vectorizer = CountVectorizer(
        stop_words="english",
        max_df=0.95,
        min_df=10
    )
    X = vectorizer.fit_transform(texts)

    lda = LatentDirichletAllocation(
        n_components=n_topics,
        random_state=42
    )
    lda.fit(X)

    feature_names = vectorizer.get_feature_names_out()

    topics = []
    for topic_idx, topic in enumerate(lda.components_):
        top_words = [
            feature_names[i]
            for i in topic.argsort()[:-n_words - 1:-1]
        ]
        topics.append((topic_idx, top_words))

    return topics