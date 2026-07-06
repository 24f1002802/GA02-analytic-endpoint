from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from collections import defaultdict

app = FastAPI()

API_KEY = "ak_a38m1wizb04kankbai3upl5c"
EMAIL = "24f1002802@ds.study.iitm.ac.in"

# CORS for grader
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Event(BaseModel):
    user: str
    amount: float
    ts: int


class AnalyticsRequest(BaseModel):
    events: List[Event]


@app.post("/analytics")
def analytics(
    data: AnalyticsRequest,
    x_api_key: str = Header(None)
):

    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )

    events = data.events

    total_events = len(events)

    unique_users = len(
        set(e.user for e in events)
    )

    revenue = sum(
        e.amount for e in events
        if e.amount > 0
    )

    user_totals = defaultdict(float)

    for e in events:
        if e.amount > 0:
            user_totals[e.user] += e.amount

    top_user = max(
        user_totals,
        key=user_totals.get
    ) if user_totals else None


    return {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": revenue,
        "top_user": top_user
    }