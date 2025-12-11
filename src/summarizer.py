from typing import Dict

def summarize_prediction(row: Dict[str, str]) -> str:
    patient_id = row.get("patient_id", "N/A")
    phenotype = row.get("predicted_phenotype", "Unknown phenotype")
    risk = row.get("risk_score", "N/A")
    tme = row.get("tme_pattern", "No description")

    return (
        f"Patient {patient_id}: predicted phenotype = {phenotype}, "
        f"risk score = {risk}. TME pattern: {tme}."
    )
