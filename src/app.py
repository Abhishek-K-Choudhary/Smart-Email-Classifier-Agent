from model import EmailClassifier
from utils import extract_vessel_name
import os

def run_agent():
    clf = EmailClassifier()
    model_path = 'models/email_model.pkl'

    if not os.path.exists(model_path):
        print("Training model first...")
        clf.train('data/emails.csv')
        clf.save(model_path)

    print("\n" + "="*40)
    print("MARITIME SMART-EMAIL AGENT ACTIVE")
    print("="*40)
    
    while True:
        email_content = input("\nPaste Email Content (or 'exit'): ")
        if email_content.lower() == 'exit': break
        
        tag = clf.load_and_predict([email_content], path=model_path)[0]
        vessel = extract_vessel_name(email_content)
        
        print(f"\n[CLASSIFIED AS]: {tag.upper()}")
        print(f"[ENTITY FOUND]:  {vessel}")
        print("-" * 20)

if __name__ == "__main__":
    run_agent()