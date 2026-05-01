from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def retrieve_faq_answer(customer_message: str, faq_df):
    if faq_df.empty:
        return "No FAQ data available."

    questions = faq_df["question"].fillna("").tolist()
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(questions + [customer_message])
    scores = cosine_similarity(matrix[-1], matrix[:-1])[0]
    best_idx = scores.argmax()
    return faq_df.iloc[best_idx]["answer"]
