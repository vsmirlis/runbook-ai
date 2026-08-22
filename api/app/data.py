from datetime import UTC, datetime, timedelta

from .models import Runbook

NOW = datetime.now(UTC)
RUNBOOKS = [
    Runbook(
        id="rb-disk-01",
        title="High disk usage on application nodes",
        service="Application Platform",
        summary="Diagnose filesystem pressure safely before cleanup.",
        tags=["linux", "disk", "incident"],
        updated_at=NOW - timedelta(days=4),
        content=(
            "Confirm the alert and identify the affected filesystem. Run read-only disk and "
            "inode checks. Inspect the largest directories without crossing mount points. "
            "Check for deleted files held open by processes. Never remove logs directly; "
            "confirm retention policy and use the approved rotation procedure. If usage remains "
            "above 90%, escalate to the service owner before cleanup."
        ),
    ),
    Runbook(
        id="rb-queue-02",
        title="Background queue latency",
        service="Job Workers",
        summary="Triage delayed jobs and worker saturation.",
        tags=["queue", "workers", "latency"],
        updated_at=NOW - timedelta(days=11),
        content=(
            "Compare queue depth with the normal baseline. Verify worker heartbeat, CPU, memory, "
            "database latency, and recent deployments. Pause rollout activity when latency "
            "follows a release. Scaling workers requires approval. Do not purge queued jobs. "
            "Capture the oldest job age and failed-job sample before escalation."
        ),
    ),
    Runbook(
        id="rb-db-03",
        title="PostgreSQL connection saturation",
        service="PostgreSQL",
        summary="Investigate pool exhaustion and blocked sessions.",
        tags=["postgresql", "database", "connections"],
        updated_at=NOW - timedelta(days=7),
        content=(
            "Check active, idle, and waiting connections. Review pool limits and application "
            "error rates. Identify long-running transactions with read-only diagnostic queries. "
            "Do not terminate sessions without database-owner approval. If saturation follows a "
            "deployment, pause the rollout and compare pool configuration."
        ),
    ),
    Runbook(
        id="rb-http-04",
        title="Elevated API error rate",
        service="Payments API",
        summary="Correlate HTTP failures with dependencies and releases.",
        tags=["http", "api", "errors"],
        updated_at=NOW - timedelta(days=2),
        content=(
            "Confirm error-rate scope by endpoint and status code. Compare latency and dependency "
            "health. Review deployment events and configuration changes. Use read-only log "
            "queries with secret redaction. Rollback requires release-manager approval and a "
            "passing previous-version health check."
        ),
    ),
    Runbook(
        id="rb-cert-05",
        title="TLS certificate expiry",
        service="Edge Gateway",
        summary="Validate and renew certificates without exposing private material.",
        tags=["tls", "certificate", "security"],
        updated_at=NOW - timedelta(days=19),
        content=(
            "Verify certificate chain, names, issuer, and expiration using a read-only TLS probe. "
            "Confirm DNS ownership and renewal method. Never copy private keys into chat or logs. "
            "Renewal and gateway reload require approval and a staged validation request."
        ),
    ),
]
