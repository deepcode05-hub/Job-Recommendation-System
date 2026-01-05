from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_job_recommendations(resume_text, job_descriptions):
    vectorizer = TfidfVectorizer()

    all_text = [resume_text] + job_descriptions
    vectors = vectorizer.fit_transform(all_text)

    scores = cosine_similarity(vectors[0:1], vectors[1:])
    return scores[0]