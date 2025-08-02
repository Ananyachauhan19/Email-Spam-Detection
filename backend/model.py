import os
import pickle

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = pickle.load(open(os.path.join(BASE_DIR, 'model.pkl'), 'rb'))
vectorizer = pickle.load(open(os.path.join(BASE_DIR, 'vectorizer.pkl'),'rb'))

def predict_spam(text):
    # Transform the text input using the loaded vectorizer
    text_vector = vectorizer.transform([text])

    # Make prediction
    prediction = model.predict(text_vector)[0]

     # If model supports probability
    if hasattr(model, 'predict_proba'):
        proba = model.predict_proba(text_vector)[0]
        confidence = max(proba)
    else:
        confidence = None

    return {
            'prediction': 'spam' if prediction == 1 else 'ham',
            'confidence': confidence
        }
    