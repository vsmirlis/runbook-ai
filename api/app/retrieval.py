import math
import re
from collections import Counter

from .models import Citation, Runbook

TOKEN = re.compile(r"[a-zA-Z0-9_-]{2,}")


def tokens(text: str) -> list[str]:
    return [value.lower() for value in TOKEN.findall(text)]


def search(runbooks: list[Runbook], query: str, limit: int = 3) -> list[Citation]:
    query_counts = Counter(tokens(query))
    scored: list[tuple[float, Runbook]] = []
    for runbook in runbooks:
        document = f"{runbook.title} {runbook.service} {' '.join(runbook.tags)} {runbook.content}"
        doc_counts = Counter(tokens(document))
        overlap = sum(min(count, doc_counts[token]) for token, count in query_counts.items())
        tag_bonus = sum(2 for token in query_counts if token in runbook.tags)
        normalization = math.sqrt(max(1, sum(doc_counts.values())))
        score = (overlap + tag_bonus) / normalization
        if score > 0:
            scored.append((score, runbook))
    scored.sort(key=lambda item: item[0], reverse=True)
    if not scored:
        scored = [(0.05, runbooks[0])]
    return [
        Citation(
            runbook_id=rb.id,
            title=rb.title,
            excerpt=rb.content[:210] + ("…" if len(rb.content) > 210 else ""),
            score=round(score, 3),
        )
        for score, rb in scored[:limit]
    ]
