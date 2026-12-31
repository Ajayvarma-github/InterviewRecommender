"""Cleans dataset/Software_Questions.csv and writes dataset/questions_clean.csv.
Run: python backend/preprocessing.py
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "dataset"
RAW = DATA / "Software_Questions.csv"
CLEAN = DATA / "questions_clean.csv"
LEVEL = {"Easy": 1, "Medium": 2, "Hard": 3}


def preprocess():
    df = pd.read_csv(RAW, encoding="cp1252")
    total = len(df)
    print(f"1. Loaded {total} rows")
    df.columns = ["id", "question", "answer", "category", "difficulty"]
    for col in ["question", "answer", "category", "difficulty"]:
        df[col] = df[col].str.strip()
    print("2. Renamed columns and trimmed spaces")
    fixed = df["category"].isin(["General Program", "Database Systems"]).sum()
    df["category"] = df["category"].replace(
        {"General Program": "General Programming", "Database Systems": "Database and SQL"})
    print(f"3. Fixed {fixed} category labels")
    key = df["question"].str.lower().str.replace(r"[^a-z0-9 ]", "", regex=True)
    df = df[~key.duplicated()].copy()
    print(f"4. Removed {total - len(df)} repeated questions")
    df["level"] = df["difficulty"].map(LEVEL)
    print("5. Added numeric difficulty level")
    df.to_csv(CLEAN, index=False, encoding="utf-8")
    print(f"Saved {CLEAN.name} | Rows: {total} -> {len(df)} | Topics: {df['category'].nunique()}")
    return df


if __name__ == "__main__":
    preprocess()
