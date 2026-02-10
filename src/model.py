import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

class EmailClassifier:
    def __init__(self):
        self.model = Pipeline([
            ('tfidf', TfidfVectorizer(stop_words='english', ngram_range=(1, 2))),
            ('clf', MultinomialNB())
        ])

    def train(self, data_path):
        if not os.path.exists(data_path):
            print(f"Error: {data_path} not found.")
            return
        
        df = pd.read_csv(data_path)
        self.model.fit(df['text_body'], df['label'])
        print("Model Training Successful.")

    def save(self, path='models/email_model.pkl'):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        joblib.dump(self.model, path)

    def load_and_predict(self, text_list, path='models/email_model.pkl'):
        loaded_model = joblib.load(path)
        return loaded_model.predict(text_list)

if __name__ == "__main__":
    clf = EmailClassifier()
    clf.train('data/emails.csv')
    clf.save()