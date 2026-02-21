from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def evaluate_answer(question, answer):

    if not answer.strip():
        return 0

    documents = [question, answer]

    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]

    score = round(similarity * 10)  # 10 marks scale

    return score