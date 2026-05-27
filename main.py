from datetime import datetime
from random import randint
from urllib import request
from fastapi import FastAPI, HTTPException, Request
from typing import Any

app = FastAPI(root_path="/api/v1")

@app.get("/")
async def root():
    return {"message": "Hello World"}

data = [
    {
        "campaign_id": 1,
        "name": "Summmer Launch",
        "due_date": datetime.now(),
        "created_at": datetime.now()
    },
    {
        "campaign_id": 2,
        "name": "Black Friday",
        "due_date": datetime.now(),
        "created_at": datetime.now()
    }
]

"""
Campaings
-campiagn_id
-name
-due_date
-created_at

pieces
-piece_id
-campaign_id
-name
-content
-content_type
-created_at
"""

@app.get("/campaings")
async def read_campaings():
    return {"campaings": "data"}

@app.get("/campaings/{id}")
async def read_campaing(id: int):
    for campaign in data:
        if campaign.get("campaign_id") == id:
            return {"campaing": campaign}
    raise HTTPException(status_code = 404, detail="Campaing not found")

@app.post("/campaings")
async def create_campaing(body: dict[str, Any]):

    new : Any = {
        "campaign_id": randint(100,1000),
        "name": body.get("name"),
        "due_date": body.get("due_date"),
        "created_at": datetime.now()
    }

    data.append(new)
    return {"campaing": new}