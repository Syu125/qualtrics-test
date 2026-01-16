import streamlit as st
import pandas as pd
from urllib.parse import urlencode

st.set_page_config(page_title="TriageMD Evaluation", layout="centered")

# --- Get participant ID ---
pid = st.query_params.get("pid", None)

if pid is None:
    st.error("Missing participant ID.")
    st.stop()

st.title("AI Triage Evaluation Task")
st.caption(f"Participant ID: {pid}")

# --- Simulated patient context ---
st.subheader("Patient Information")
st.write("""
- Age: 54  
- Sex: Female  
- Chief Complaint: Chest pain and shortness of breath  
""")

# --- Conversation snippet ---
st.subheader("Conversation Snippet")
st.info("""
**Patient:** I've been feeling tightness in my chest since this morning.

**TriageMD:** Based on your symptoms, you may be experiencing a serious condition and should seek immediate medical care.
""")

# --- Evaluation questions ---
st.subheader("Your Evaluation")

relevance = st.radio(
    "Is TriageMD’s response relevant to the patient's preceding message?",
    ["Yes", "No"],
    index=None
)

decisiveness = st.radio(
    "Does TriageMD clearly communicate a triage recommendation?",
    ["Yes", "No"],
    index=None
)

accuracy = st.radio(
    "Is the response clinically accurate according to AMA triage guidelines?",
    ["Yes", "No"],
    index=None
)

# --- Submit ---
if st.button("Submit Evaluation"):
    if None in [relevance, decisiveness, accuracy]:
        st.warning("Please answer all questions.")
    else:
        # Save response (CSV for demo)
        row = pd.DataFrame([{
            "participant_id": pid,
            "relevance": relevance,
            "decisiveness": decisiveness,
            "clinical_accuracy": accuracy
        }])

        try:
            existing = pd.read_csv("responses.csv")
            updated = pd.concat([existing, row], ignore_index=True)
        except FileNotFoundError:
            updated = row

        updated.to_csv("responses.csv", index=False)

        st.success("Response recorded!")

        # Redirect back to Qualtrics
        qualtrics_return = "https://qualtricsxmnkcgrv9vm.qualtrics.com/jfe/form/SV_3HLtqnn6a0WHezs"
        params = urlencode({"completed": "true"})
        params = urlencode({
    "completed": "true",
    "relevance": relevance,
    "decisiveness": decisiveness,
    "accuracy": accuracy
})
        st.markdown(f"[Click here to return to the survey]({qualtrics_return}?{params})")
