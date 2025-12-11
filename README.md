# Biomy AI Pathology Reporting Suite

## English

This repository is a **prototype reporting toolkit** that demonstrates how H&E / TME AI outputs could be transformed into **clinician-facing decision-support reports** for oncology teams and trial sponsors.

### Goals

- Turn model output tables into **readable pathology summaries**
- Provide a simple **Python pipeline** for loading predictions and generating reports
- Offer a minimal **Streamlit UI** for interactive review

### Main Components

- `data/sample_predictions.csv`  
  Sample table of AI outputs for a small cohort (patient ID, slide ID, predicted phenotype, risk score).

- `src/summarizer.py`  
  Contains helper functions that convert a single prediction row into a **human-readable sentence**.

- `src/report_builder.py`  
  Assembles per-patient text blocks into a **simple report dictionary** (could later be exported as PDF/HTML).

- `app/streamlit_app.py`  
  Lightweight web interface for loading the sample dataset and viewing reports.

### How to Run (Local)

```bash
pip install streamlit pandas
streamlit run app/streamlit_app.py
```

---

## 日本語

このリポジトリは、H&E／腫瘍微小環境（TME）AI の出力を、**腫瘍ボードや治験スポンサー向けのレポート形式**に変換するための、シンプルなプロトタイプツールキットです。

### 目的

- モデル出力テーブルを、**人間が読める病理サマリー**に変換する流れを示す  
- 予測結果を読み込み、レポートを組み立てるための **Python パイプライン**を用意する  
- 簡易な **Streamlit UI** を通じて、対話的にレポートを確認できる環境を示す

### 実行方法（ローカル）

```bash
pip install streamlit pandas
streamlit run app/streamlit_app.py
```
