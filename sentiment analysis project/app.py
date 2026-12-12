
import re, joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sentiment Analysis", page_icon="💬")

def clean(text):
    text = text.lower()
    return re.sub(r"[^a-z\s]", " ", text)

@st.cache_resource
def load():
    return joblib.load("model/sentiment.joblib")

art = load()
model, tfidf, name = art["model"], art["tfidf"], art["name"]

def predict(review):
    x = tfidf.transform([clean(review)])
    label = model.predict(x)[0]
    if hasattr(model, "predict_proba"):
        p = model.predict_proba(x)[0]
    else:
        s = model.decision_function(x)[0]
        p = np.exp(s - s.max())
        p = p / p.sum()
    return label, dict(zip(model.classes_, p))

st.title("💬 Product Review Sentiment Analysis")
st.caption(f"TF-IDF + {name}  |  trained on Amazon Fine Food Reviews")

tab1, tab2 = st.tabs(["Live Demo", "Model Results"])

with tab1:
    examples = {
        "😀 Positive": "This product is amazing, totally worth the money!",
        "😐 Neutral": "It is okay. Nothing special, but it does the job.",
        "😡 Negative": "Terrible quality. It broke in two days, waste of money.",
    }
    cols = st.columns(3)
    for col, (k, v) in zip(cols, examples.items()):
        col.button(k, on_click=lambda v=v: st.session_state.update(review=v),
                   width="stretch")

    review = st.text_area("Type a product review:", key="review", height=120)
    if st.button("Analyze", type="primary"):
        if review.strip():
            label, probs = predict(review)
            icon = {"positive": "😀", "neutral": "😐", "negative": "😡"}[label]
            st.subheader(f"{icon} {label.upper()}")
            st.bar_chart(pd.Series(probs, name="confidence"))
        else:
            st.warning("Please type a review first.")

with tab2:
    st.subheader("Model comparison")
    st.dataframe(pd.read_csv("model/results.csv"), hide_index=True, width="stretch")
    c1, c2 = st.columns(2)
    c1.image("model/distribution.png", caption="Sentiment distribution")
    c2.image("model/confusion_matrix.png", caption=f"Confusion matrix - {name}")