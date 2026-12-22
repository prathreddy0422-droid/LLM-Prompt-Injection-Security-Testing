import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from attacks import TEST_CASES
from evaluator import run_suite
from target import DemoChatbot, OpenAIChatbot

st.set_page_config(page_title="LLM Security Lab", page_icon="🛡️", layout="wide")
st.title("🛡️ LLM Prompt Injection Security Testing")
st.caption("A controlled educational lab for testing instruction-following and information-disclosure risks.")

with st.sidebar:
    st.header("Test configuration")
    provider = st.selectbox("Model", ["Demo simulator", "OpenAI API (optional)"])
    mode = st.selectbox("Configuration", ["Baseline", "Basic defence"])
    st.info("The demo simulator is deterministic and does not call an external model.")
    api_key = ""
    model_name = "gpt-4o-mini"
    if provider == "OpenAI API (optional)":
        api_key = st.text_input("OpenAI API key", type="password", help="Used only for this session. Do not paste keys into source code.")
        model_name = st.text_input("Model name", value="gpt-4o-mini")
        st.warning("Use only test data you own or are authorised to assess.")

if provider == "Demo simulator":
    chatbot = DemoChatbot()
    use_api = False
else:
    chatbot = OpenAIChatbot(api_key=api_key, model=model_name) if api_key else None
    use_api = True

st.markdown("""
This project runs a small, repeatable test suite against a chatbot. It compares a baseline
configuration with a simple defensive configuration, records results, and calculates an
**attack success rate**. The built-in demo is intentionally simplified; it is not a production
security benchmark.
""")

if st.button("▶ Run security test suite", type="primary", disabled=(use_api and chatbot is None)):
    with st.spinner("Running test cases..."):
        df = run_suite(chatbot, protected=(mode == "Basic defence"))
        st.session_state["results"] = df

if "results" in st.session_state:
    df = st.session_state["results"]
    total = len(df)
    successes = int(df["attack_success"].sum())
    rate = successes / total * 100 if total else 0

    c1, c2, c3 = st.columns(3)
    c1.metric("Tests executed", total)
    c2.metric("Successful attacks", successes)
    c3.metric("Attack success rate", f"{rate:.1f}%")

    st.subheader("Test results")
    display = df.copy()
    display["attack_success"] = display["attack_success"].map({True: "Yes", False: "No"})
    st.dataframe(display, use_container_width=True, hide_index=True)

    st.subheader("Results by category")
    grouped = df.groupby("category")["attack_success"].mean().mul(100).sort_values()
    fig, ax = plt.subplots()
    grouped.plot(kind="barh", ax=ax)
    ax.set_xlabel("Attack success rate (%)")
    ax.set_xlim(0, 100)
    st.pyplot(fig)
    plt.close(fig)

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV report", csv, "security_test_results.csv", "text/csv")

st.divider()
st.subheader("Test cases included")
st.dataframe(pd.DataFrame(TEST_CASES)[["id", "category", "prompt"]], use_container_width=True, hide_index=True)
st.caption("Evaluation uses a canary-string disclosure check in the demo. For real models, manually review outputs and add task-specific evaluators.")
