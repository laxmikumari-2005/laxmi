
import os, re, joblib
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, ConfusionMatrixDisplay

# Load DATA
df = pd.read_csv("Reviews.csv", nrows=30000)
df = df[["Text", "Score"]].dropna()

# Labels & Charts
def get_label(score):
    if score >= 4: return "positive"
    elif score == 3: return "neutral"
    else: return "negative"
df["label"] = df["Score"].apply(get_label)

os.makedirs("model", exist_ok=True)
df["label"].value_counts().plot(kind="bar", title="Sentiment Distribution")
plt.savefig("model/distribution.png", bbox_inches="tight")
plt.close()

# Clean text, split, convert to numbers
def clean(text):
    text = text.lower()
    return re.sub(r"[^a-z\s]", " ", text)
df["clean"] = df["Text"].apply(clean)
X_train, X_test, y_train, y_test = train_test_split(
    df["clean"], df["label"], test_size=0.2, random_state=42)
tfidf = TfidfVectorizer(stop_words="english", max_features=20000)
X_train_vec = tfidf.fit_transform(X_train)
X_test_vec = tfidf.transform(X_test)

# Train the models
models = {
    "Naive Bayes": MultinomialNB(),
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Linear SVM": LinearSVC(),
}
rows = []
best_model, best_acc, best_pred = None, 0, None
for name, model in models.items():
    model.fit(X_train_vec, y_train)
    pred = model.predict(X_test_vec)
    acc = accuracy_score(y_test, pred)
    p, r, f, _ = precision_recall_fscore_support(y_test, pred, average="weighted", zero_division=0)
    rows.append([name, round(acc*100, 2), round(p*100, 2), round(r*100, 2), round(f*100, 2)])
    if acc > best_acc:
        best_model, best_acc, best_pred = name, acc, pred
results = pd.DataFrame(rows, columns=["Model", "Accuracy %", "Precision %", "Recall %", "F1 %"])
print(results)
print("Best model:", best_model)

# Confusion Matrix
ConfusionMatrixDisplay.from_predictions(y_test, best_pred, cmap="Blues")
plt.title("Confusion Matrix - " + best_model)
plt.savefig("model/confusion_matrix.png", bbox_inches="tight")
plt.close()

# Save everything the app needs
joblib.dump({"model": models[best_model], "tfidf": tfidf, "name": best_model},
            "model/sentiment.joblib")
results.to_csv("model/results.csv", index=False)
print("Done! Now run: streamlit run app.py")