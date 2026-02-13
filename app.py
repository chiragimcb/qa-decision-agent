import streamlit as st
import numpy as np

st.title("QA Decision Agent – 5 Mock Analysis")

st.subheader("Enter Last 5 Mock Data")

scores = []
attempts = []
accuracy = []

for i in range(1, 6):
    st.markdown(f"### Mock {i}")
    scores.append(st.number_input(f"Score {i}", key=f"s{i}"))
    attempts.append(st.number_input(f"Attempts {i}", key=f"a{i}"))
    accuracy.append(st.number_input(f"Accuracy % {i}", key=f"ac{i}"))

if st.button("Evaluate"):

    score_variance = np.var(scores)
    acc_variance = np.var(accuracy)
    avg_attempts = np.mean(attempts)
    avg_accuracy = np.mean(accuracy)

    diagnosis = ""
    recommendation = ""

    # ---- Rule Hierarchy ----

    # 1️⃣ Volatility Detection
    if score_variance > 25 or acc_variance > 400:
        diagnosis = "Execution Instability Detected"
        recommendation = (
            "Your performance shows high volatility. "
            "Fix your attempt range (8–10 questions) for the next 5 mocks. "
            "Do not optimise yet. Stabilise first."
        )

    # 2️⃣ Aggressive Selection
    elif avg_accuracy < 60 and avg_attempts > 12:
        diagnosis = "Aggressive Question Selection"
        recommendation = (
            "You are over-attempting difficult questions. "
            "Shift to elimination-first scanning and prioritise medium-confidence problems."
        )

    # 3️⃣ Risk Aversion
    elif avg_accuracy > 75 and avg_attempts < 8:
        diagnosis = "Risk Aversion Pattern"
        recommendation = (
            "You are under-attempting solvable medium questions. "
            "Increase controlled exposure to medium-level problems."
        )

    # 4️⃣ Stable Low Band
    elif np.mean(scores) < 10 and score_variance < 15:
        diagnosis = "Stable Low Plateau"
        recommendation = (
            "Your performance is consistently low but stable. "
            "A structural shift in question selection strategy is required."
        )

    else:
        diagnosis = "No Major Structural Issue"
        recommendation = (
            "Performance is within expected variance. "
            "Maintain approach and monitor trend over next mocks."
        )

    st.subheader("Diagnosis")
    st.write(diagnosis)

    st.subheader("Strategic Recommendation")
    st.write(recommendation)

    st.subheader("Metrics Snapshot")
    st.write(f"Score Variance: {score_variance:.2f}")
    st.write(f"Accuracy Variance: {acc_variance:.2f}")
    st.write(f"Average Attempts: {avg_attempts:.2f}")
    st.write(f"Average Accuracy: {avg_accuracy:.2f}")
