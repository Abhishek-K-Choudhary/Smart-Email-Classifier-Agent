# Smart-Email Classifier Agent
An NLP-based tool designed to automate the classification of high-volume maritime operations emails (e.g., Sedna/SmartCon traffic).

### Features
- **Categorization:** Auto-tags emails as New Fixture, Urgent, Invoice, or Spam.
- **Entity Extraction:** Uses Regex to pull Vessel Names directly from unstructured text.
- **Production-Ready:** Built using a modular Scikit-Learn Pipeline.

### Impact
Reduces manual triage time for operations managers, ensuring "New Fixtures" are prioritized immediately.

# Smart-Email Classifier Agent (Maritime Operations)

## The Problem
In Dry Bulk shipping operations, teams handle 500+ emails daily (via Sedna/SmartCon). Critical "New Fixtures" or "Urgent" port issues often get buried under "Invoices" and "Spam."

## The Solution
This project is an **NLP-based Classification Agent** built in Python. It automatically tags incoming emails to streamline workflow priority.

## Tech Stack
- **Language:** Python 3.x
- **Libraries:** Pandas, Scikit-Learn, Joblib
- **Model:** Multinomial Naive Bayes with TF-IDF Vectorization

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Train the model: `python src/model.py`
3. Run the agent: `python src/app.py`