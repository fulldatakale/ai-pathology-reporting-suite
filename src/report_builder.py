from typing import List, Dict
from collections import defaultdict
from .summarizer import summarize_prediction

def build_reports(rows: List[Dict[str, str]]) -> Dict[str, Dict[str, str]]:
    reports = defaultdict(lambda: {"patient_id": None, "summaries": []})

    for row in rows:
        pid = row.get("patient_id")
        if not pid:
            continue

        text = summarize_prediction(row)
        reports[pid]["patient_id"] = pid
        reports[pid]["summaries"].append(text)

    return reports
