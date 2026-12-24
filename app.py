import re
from collections import Counter
import streamlit as st

st.set_page_config(
    page_title="OpenStudy AI",
    page_icon="📚",
    layout="wide"
)

def split_sentences(text):
    return [
        s.strip()
        for s in re.split(r"[.!?؟\n]+", text)
        if s.strip()
    ]

def summarize(text, limit=5):
    sentences = split_sentences(text)
    words = re.findall(r"\w+", text.lower())
    frequencies = Counter(words)

    scores = [
        sum(frequencies[w] for w in re.findall(
            r"\w+", sentence.lower()
        ))
        for sentence in sentences
    ]

    selected = sorted(
        range(len(sentences)),
        key=lambda i: scores[i],
        reverse=True
    )[:limit]

    return "\n\n".join(
        sentences[i] for i in sorted(selected)
    )

def generate_flashcards(text, limit=5):
    cards = []

    for sentence in split_sentences(text):
        words = re.findall(r"\w+", sentence)

        if len(words) < 4:
            continue

        keyword = max(words, key=len)

        question = re.sub(
            r"\b" + re.escape(keyword) + r"\b",
            "________",
            sentence,
            count=1
        )

        cards.append((question, keyword))

        if len(cards) >= limit:
            break

    return cards

st.title("📚 OpenStudy AI")

language = st.sidebar.selectbox(
    "Language / اللغة",
    ["English", "العربية"]
)

arabic = language == "العربية"

st.write(
    "أداة تعليمية مفتوحة المصدر للطلاب"
    if arabic else
    "An open-source educational toolkit for students."
)

text = st.text_area(
    "أدخل نص المحاضرة" if arabic
    else "Enter your lecture notes",
    height=250
)

limit = st.slider(
    "عدد العناصر" if arabic else "Number of items",
    1, 10, 5
)

if st.button("تلخيص" if arabic else "Summarize"):
    if text.strip():
        st.subheader(
            "ملخص المحاضرة" if arabic else "Summary"
        )
        st.write(summarize(text, limit))
    else:
        st.warning("Please enter lecture notes.")

if st.button(
    "إنشاء اختبار" if arabic else "Generate Quiz"
):
    if text.strip():
        for i, (question, answer) in enumerate(
            generate_flashcards(text, limit), 1
        ):
            st.write(f"{i}. {question}")
            with st.expander(
                "الإجابة" if arabic else "Show answer"
            ):
                st.write(answer)
    else:
        st.warning("Please enter lecture notes.")

st.divider()
st.caption(
    "OpenStudy AI | MIT License | Version 0.1.0"
)
