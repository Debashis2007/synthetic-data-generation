# Copyright (c) 2026 Debashis Bhattacharjee. All Rights Reserved.
# Unauthorized copying, modification, or distribution is prohibited.
# https://github.com/Debashis2007

"""Synthetic Data Generation — thin self-contained FastAPI POC."""

from __future__ import annotations

from typing import Optional

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from poc_core import MockLLM, TokenBucket, health_payload
from poc_core.safety import SafetyPlane
from poc_core.stores import InMemoryStore, MockVectorIndex

USE_CASE = "Synthetic Data Generation"
app = FastAPI(title=USE_CASE)
llm = MockLLM()
store = InMemoryStore()
safety = SafetyPlane()

@app.get("/health")
def health():
    return health_payload(USE_CASE)


TEACHER = "teacher-r1"

class SynIn(BaseModel):
    seed: str
    synthetic_ratio: float = 0.3

@app.post("/synthesize")
async def synthesize(body: SynIn):
    if body.synthetic_ratio > 0.5:
        raise HTTPException(400, detail="mix policy: synthetic_ratio cap 0.5")
    text = await MockLLM(model=TEACHER).complete(body.seed, max_tokens=20)
    return {"record": text, "teacher": TEACHER, "manifest_pin": TEACHER, "synthetic_ratio": body.synthetic_ratio}
