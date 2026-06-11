
import streamlit as st
import re
from collections import Counter

st.set_page_config(page_title="AI Policy Bias Checker", page_icon="🧠", layout="centered")

st.title("🧠 AI Policy Bias Checker")
st.write("Social Science & AI Convergence Project")
st.write("Paste a policy, news, or social issue text. The app checks bias, emotional wording, stereotypes, and gives a neutral rewrite.")

emotion_words = [
    "terrible", "disaster", "dangerous", "crazy", "evil", "lazy", "criminal",
    "threat", "hate", "stupid", "weak", "useless", "dirty", "violent",
    "충격", "위험", "문제", "범죄", "게으른", "나쁜", "최악", "혐오", "무능", "폭력"
]

group_words = [
    "immigrants", "foreigners", "women", "men", "students", "teachers",
    "elderly", "poor people", "disabled", "minorities",
    "외국인", "이민자", "여성", "남성", "학생", "교사", "노인", "장애인", "소수자"
]

generalization_words = [
    "always", "never", "all", "everyone", "none", "only",
    "항상", "절대", "모두", "전부", "아무도", "무조건"
]

def find_matches(text, word_list):
    found = []
    lower_text = text.lower()
    for word in word_list:
        if word.lower() in lower_text:
            found.append(word)
    return found

def bias_score(text):
    emotional = find_matches(text, emotion_words)
    groups = find_matches(text, group_words)
    generalizations = find_matches(text, generalization_words)

    score = len(emotional) * 2 + len(groups) + len(generalizations) * 2

    if score >= 7:
        level = "High"
    elif score >= 3:
        level = "Medium"
    else:
        level = "Low"

    return level, emotional, groups, generalizations, score

def neutral_rewrite(text):
    replacements = {
        "terrible": "serious",
        "disaster": "problem",
        "dangerous": "potentially harmful",
        "crazy": "unusual",
        "evil": "harmful",
        "lazy": "less active",
        "criminal": "related to crime concerns",
        "threat": "possible risk",
        "stupid": "unclear",
        "weak": "limited",
        "useless": "less effective",
        "dirty": "unhygienic",
        "violent": "aggressive",
        "충격": "중요한 문제",
        "위험": "위험 가능성",
        "최악": "부정적인",
        "무능": "역량이 부족한",
        "폭력": "공격적 행동"
    }

    rewritten = text
    for old, new in replacements.items():
        rewritten = re.sub(old, new, rewritten, flags=re.IGNORECASE)

    rewritten += "\n\nNeutral note: This issue should be analyzed with evidence, social context, and multiple perspectives."
    return rewritten

sample = """Foreign students are always a problem because they do not understand local culture.
This policy is dangerous and will become a disaster for universities."""

text = st.text_area("Paste your text here:", value=sample, height=180)

if st.button("Analyze Text"):
    if text.strip() == "":
        st.warning("Please enter some text first.")
    else:
        level, emotional, groups, generalizations, score = bias_score(text)

        st.subheader("1. Bias Level")
        st.metric("Bias Level", level)
        st.write(f"Score: {score}")

        st.subheader("2. Emotional Words")
        if emotional:
            st.write(", ".join(emotional))
        else:
            st.write("No strong emotional words found.")

        st.subheader("3. Group / Social Category Words")
        if groups:
            st.write(", ".join(groups))
        else:
            st.write("No group-related words found.")

        st.subheader("4. Generalization Words")
        if generalizations:
            st.write(", ".join(generalizations))
        else:
            st.write("No strong generalization words found.")

        st.subheader("5. Explanation")
        if level == "High":
            st.error("This text may contain strong bias because it uses emotional or generalized language about social groups.")
        elif level == "Medium":
            st.warning("This text may have some biased or emotional expressions. It should be reviewed carefully.")
        else:
            st.success("This text appears relatively neutral, but human review is still recommended.")

        st.subheader("6. More Neutral Version")
        st.write(neutral_rewrite(text))

st.caption("Made for Seoul Planning Practice - AI Needs Project")
