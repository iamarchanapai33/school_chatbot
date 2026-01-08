import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class NLPModel:
    def __init__(self, faq_path):
        self.faq = pd.read_csv(faq_path)
        self.vectorizer = TfidfVectorizer()
        self.faq_vectors = self.vectorizer.fit_transform(self.faq["question"])

    def get_response(self, user_query):
        query_vector = self.vectorizer.transform([user_query])
        similarity = cosine_similarity(query_vector, self.faq_vectors)
        idx = similarity.argmax()
        score = similarity[0][idx]

        if score > 0.3:
            return self.faq.iloc[idx]["answer"]
        else:
            return "Sorry, I couldn’t understand that. Please contact support."
