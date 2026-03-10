import joblib

# load trained model
model = joblib.load("priority_model.pkl")

# load vectorizer
vectorizer = joblib.load("vectorizer_model.pkl")


def predict_priority(text):

    text_vector = vectorizer.transform([text])

    prediction = model.predict(text_vector)

    return prediction[0]
