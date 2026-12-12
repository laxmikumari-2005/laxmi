
# Sentiment Analysis of Product Reviews

A machine learning project that classifies product reviews as **Positive, Neutral or Negative**, with a live web demo built using Streamlit.

**Best model:** TF-IDF + Linear SVM (84.10% accuracy)

## Project Flow
Review Text → Clean Text → TF-IDF → Train 3 Models → Best Model → Prediction

## Dataset
Amazon Fine Food Reviews (Kaggle). 30,000 reviews were used.
Labels from star ratings: 4-5 = Positive, 3 = Neutral, 1-2 = Negative.

## Results

| Model | Accuracy | F1 Score |
|---|---|---|
| Naive Bayes | 76.72% | 67.16% |
| Logistic Regression | 83.57% | 80.47% |
| Linear SVM (best) | 84.10% | 82.21% |

## Tech Stack
Python, Pandas, Scikit-learn, Matplotlib, Joblib, Streamlit

## Files
- `train_model.py` - cleans data, trains 3 models, saves the best one in `model/`
- `app.py` - Streamlit web app for the live demo
- `requirements.txt` - libraries needed
- `model/` - saved model, TF-IDF, results table and charts

## How to Run
1. Download `Reviews.csv` from Kaggle ("Amazon Fine Food Reviews") and keep it in this folder
2. Install libraries: `python -m pip install -r requirements.txt`
3. Train the model (once): `python train_model.py`
4. Start the app: `python -m streamlit run app.py`

If the `model/` folder is already present, skip step 3 and run step 4 directly.

## Limitations
- Weaker on the Neutral class (imbalanced data)
- Cannot understand sarcasm
- Works only on English text

## Future Scope
BERT (deep learning), Hindi/Hinglish support, bulk CSV analysis, online deployment
BERT = Bidirectional Encoder Representations from Transformers


## Team
 1.Anisha kumari
 2.Kanishka Raj
 3.Laxmi Kumari
 4.Prem Kr. Mahato
 5.Rahul Kr. Hansda

B.Tech CSE (Data Science), Guru Gobind Singh Educational Society's Technical Campus, Bokaro
