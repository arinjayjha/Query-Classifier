import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


import streamlit as st
from dotenv import load_dotenv
from classifier.rule_based import classify_with_rules
from classifier.genai_fallback import classify_with_genai
from classifier.utils import env_float

load_dotenv()

st.set_page_config(
    page_title="Support Query Classifier",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Support Query Classifier")
st.caption("Production-aligned support query classifier using rule-based logic with GenAI fallback")

query = st.text_area("Enter a support query:", height=100, placeholder="e.g., I was charged twice for my invoice last month")
threshold = env_float("CLASSIFIER_THRESHOLD", 0.6)

if st.button("Classify Query", use_container_width=True):
    if not query.strip():
        st.warning("Please enter a query first.")
    else:
        with st.spinner("Classifying..."):
            label, conf, trace = classify_with_rules(query)
            source = "rules"
            explanation = f"Rules matched with confidence={conf:.2f}"

            if conf < threshold:
                genai_result = classify_with_genai(query)
                label = genai_result["label"]
                explanation = genai_result["explanation"]
                source = "genai"

        st.subheader("📊 Classification Result")
        st.success(f"**Label:** {label.capitalize()}")
        st.write(f"**Source:** {source}")
        st.write(f"**Confidence (rule-based):** {conf:.2f}")
        st.write(f"**Explanation:** {explanation}")

        with st.expander("Show rule-based category scores"):
            st.json(trace["scores"])
