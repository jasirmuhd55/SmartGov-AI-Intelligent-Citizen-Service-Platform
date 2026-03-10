import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

#dataset loading

data = {
    "complaint": [
        "road accident blocking traffic",
        "fire in building",
        "water pipeline burst",
        "electricity power outage in hospital",
        "street light not working",
        "garbage not collected",
        "potholes on road",
        "slow internet in office",
        "broken traffic signal",
        "park cleaning needed",
        "sewage overflow",
        "illegal construction",
        "noise pollution at night",
        "public transport delay",
        "damaged bridge",
        "water leakage on street",
        "electric pole broken",
        "garbage smell in market",
        "road flooding after rain",
        "street dogs attacking people"
    ],

    "priority": [
        "High",
        "High",
        "High",
        "High",
        "Medium",
        "Medium",
        "Medium",
        "Low",
        "High",
        "Low",
        "High",
        "Medium",
        "Low",
        "Low",
        "High",
        "Medium",
        "High",
        "Medium",
        "High",
        "High"
    ]
}

# create dataframe 
df = pd.DataFrame(data)

# split data to train and test 
X_train, X_test, y_train, y_test = train_test_split(df["complaint"],df["priority"],test_size=0.2,random_state=42)

# vectorization using tfidf
vectorizer = TfidfVectorizer()

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# model training using Logistic Regression

model = LogisticRegression()
model.fit(X_train_vec, y_train)

# model testing and evaluation

prediction = model.predict(X_test_vec)

accuracy = accuracy_score(y_test,prediction)

print("Model Accuracy:", accuracy)

# save the model

joblib.dump(model, "priority_model.pkl")
joblib.dump(vectorizer, "vectorizer_model.pkl")

print("\nModel saved successfully!")







