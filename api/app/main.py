from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .data import RUNBOOKS
from .models import ApprovalRequest, AskRequest
from .retrieval import search
from .store import Store

store = Store()


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield


app = FastAPI(
    title="Runbook AI",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4600"],
    allow_methods=["GET", "POST"],
    allow_headers=["content-type"],
)


class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=500)


@app.get("/api/health")
def health():
    return {"status": "ok", "mode": "safe-demo"}


@app.get("/api/runbooks")
def runbooks():
    return {"data": RUNBOOKS}


@app.post("/api/search")
def runbook_search(request: SearchRequest):
    return {"data": search(RUNBOOKS, request.query)}


@app.post("/api/ask")
def ask(request: AskRequest):
    return store.ask(request.question)


@app.get("/api/audit")
def audit():
    return {"data": store.events()}


@app.post("/api/actions/{action_id}/approve")
def approve(action_id: str, request: ApprovalRequest):
    action = store.approve(action_id, request)
    if not action:
        raise HTTPException(409, "Action is unavailable")
    return action


@app.post("/api/actions/{action_id}/deny")
def deny(action_id: str, request: ApprovalRequest):
    action = store.deny(action_id, request)
    if not action:
        raise HTTPException(409, "Action is unavailable")
    return action
