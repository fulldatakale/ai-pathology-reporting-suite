import streamlit as st
import pandas as pd
from src.report_builder import build_reports

def main():
    st.title("Biomy AI Pathology Reporting Suite (Demo)")

    df = pd.read_csv("data/sample_predictions.csv")
    st.subheader("Raw model outputs")
    st.dataframe(df)

    rows = df.to_dict(orient="records")
    reports = build_reports(rows)

    st.subheader("Generated reports")
    for pid, rep in reports.items():
        st.markdown(f"### Patient {pid}")
        for i, summary in enumerate(rep["summaries"], start=1):
            st.write(f"{i}. {summary}")

if __name__ == "__main__":
    main()
