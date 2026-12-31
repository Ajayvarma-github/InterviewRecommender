"""API routes."""
from typing import Dict

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from .algorithm import Recommender

router = APIRouter()
engine = Recommender()


class Attempts(BaseModel):
    scores: Dict[int, float]  # question id -> 0, 0.5 or 1


@router.get("/quiz")
def quiz():
    return engine.quiz()


@router.get("/topics")
def topics():
    return engine.df["category"].value_counts().to_dict()


@router.post("/recommend")
def recommend(attempts: Attempts):
    s = attempts.scores
    if not s or len(s) >= len(engine.df):
        raise HTTPException(422, "Send scores for some, but not all, questions.")
    if any(i not in engine.df.index for i in s):
        raise HTTPException(422, "Unknown question id.")
    if any(not 0 <= v <= 1 for v in s.values()):
        raise HTTPException(422, "Scores must be between 0 and 1.")
    return engine.recommend(s)
