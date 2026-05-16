from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

training_data = [
("How to create AI chatbot","Artificial Intelligence"),
("How to build website","Web Development"),
("How to deploy on vercel","Deployment"),
("How to secure application","Cyber Security"),
("How to optimize database","Database"),
("How to become data scientist","Data Science"),
("How to create mobile app","Mobile Development"),
("How to learn python","Programming"),
("How to train ML model","Machine Learning"),
("How to prepare resume","Career Guidance")
]

def train_model():
    texts = [x[0] for x in training_data]
    labels = [x[1] for x in training_data]

    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(texts)

    model = LogisticRegression()
    model.fit(X, labels)

    return model, vectorizer

def predict_category(question, model, vectorizer):
    X = vectorizer.transform([question])
    return model.predict(X)[0]