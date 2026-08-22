from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

Risk = Literal["read_only", "controlled", "privileged"]


class Runbook(BaseModel):
    id: str
    title: str
    service: str
    summary: str
    content: str
    tags: list[str]
    updated_at: datetime


class Citation(BaseModel):
    runbook_id: str
    title: str
    excerpt: str
    score: float


class ProposedAction(BaseModel):
    id: str
    tool: str
    label: str
    command_preview: str
    target: str
    risk: Risk
    status: Literal["pending", "approved", "denied", "executed"] = "pending"
    requires_approval: bool = True


class AskRequest(BaseModel):
    question: str = Field(min_length=5, max_length=1000)


class AssistantAnswer(BaseModel):
    id: str
    answer: str
    confidence: float
    citations: list[Citation]
    action: ProposedAction | None = None
    provider: str = "deterministic-demo"


class ApprovalRequest(BaseModel):
    actor: str = Field(min_length=2, max_length=80)
    reason: str = Field(min_length=5, max_length=300)


class AuditEvent(BaseModel):
    id: str
    event: str
    actor: str
    detail: str
    outcome: str
    created_at: datetime
