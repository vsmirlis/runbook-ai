from datetime import UTC, datetime
from threading import RLock
from uuid import uuid4

from .data import RUNBOOKS
from .models import ApprovalRequest, AssistantAnswer, AuditEvent, ProposedAction
from .retrieval import search


class Store:
    def __init__(self) -> None:
        self._lock = RLock()
        self.actions: dict[str, ProposedAction] = {}
        self.audit: list[AuditEvent] = []

    def ask(self, question: str) -> AssistantAnswer:
        citations = search(RUNBOOKS, question)
        normalized = question.lower()
        action = None
        if any(word in normalized for word in ("disk", "space", "filesystem")):
            action = ProposedAction(
                id=f"act-{uuid4().hex[:8]}",
                tool="linux.disk_snapshot",
                label="Collect read-only disk snapshot",
                command_preview="df -hP && df -iP",
                target="app-prod-02",
                risk="read_only",
            )
        elif any(word in normalized for word in ("queue", "worker", "jobs")):
            action = ProposedAction(
                id=f"act-{uuid4().hex[:8]}",
                tool="queue.health_snapshot",
                label="Collect worker and queue health",
                command_preview="fleetctl inspect queue --read-only",
                target="job-workers",
                risk="read_only",
            )
        elif any(word in normalized for word in ("database", "postgres", "connection")):
            action = ProposedAction(
                id=f"act-{uuid4().hex[:8]}",
                tool="postgres.connection_snapshot",
                label="Collect connection statistics",
                command_preview="SELECT state, count(*) FROM pg_stat_activity GROUP BY state",
                target="postgres-primary",
                risk="read_only",
            )
        if action:
            self.actions[action.id] = action
        answer = (
            "Start with the cited runbook and collect evidence before changing system state. "
            "Confirm the affected scope, compare current signals with the normal baseline, and "
            "preserve an audit record."
        )
        if citations:
            answer += f" The strongest match is ‘{citations[0].title}’."
        event = AuditEvent(
            id=f"evt-{uuid4().hex[:8]}",
            event="assistant.response",
            actor="demo-user",
            detail=f"Question answered with {len(citations)} citation(s)",
            outcome="proposed_action" if action else "guidance_only",
            created_at=datetime.now(UTC),
        )
        self.audit.insert(0, event)
        return AssistantAnswer(
            id=f"msg-{uuid4().hex[:8]}",
            answer=answer,
            confidence=min(0.96, 0.68 + (citations[0].score if citations else 0)),
            citations=citations,
            action=action,
        )

    def approve(self, action_id: str, request: ApprovalRequest) -> ProposedAction | None:
        with self._lock:
            action = self.actions.get(action_id)
            if not action or action.status != "pending":
                return None
            action.status = "executed"
            self.audit.insert(
                0,
                AuditEvent(
                    id=f"evt-{uuid4().hex[:8]}",
                    event="tool.executed",
                    actor=request.actor,
                    detail=f"{action.tool} on {action.target}: {request.reason}",
                    outcome="simulated_success",
                    created_at=datetime.now(UTC),
                ),
            )
            return action.model_copy(deep=True)

    def deny(self, action_id: str, request: ApprovalRequest) -> ProposedAction | None:
        with self._lock:
            action = self.actions.get(action_id)
            if not action or action.status != "pending":
                return None
            action.status = "denied"
            self.audit.insert(
                0,
                AuditEvent(
                    id=f"evt-{uuid4().hex[:8]}",
                    event="tool.denied",
                    actor=request.actor,
                    detail=f"{action.tool}: {request.reason}",
                    outcome="denied",
                    created_at=datetime.now(UTC),
                ),
            )
            return action.model_copy(deep=True)

    def events(self) -> list[AuditEvent]:
        with self._lock:
            return [event.model_copy(deep=True) for event in self.audit]
