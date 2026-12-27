"""Diagnosis engine for the K8s Incident Investigator (A-lite MVP).

Original code. Read-only by design: it reads sample pod/event/log data,
matches a runbook skill file, and produces a root cause with quoted
evidence plus a suggested fix. It never executes anything on a cluster.
"""
from pathlib import Path

BASE = Path(__file__).resolve().parent

INCIDENTS = [
    {
        "id": "crashloopbackoff",
        "title": "CrashLoopBackOff — payments-api keeps restarting",
        "namespace": "payments",
        "pod": "payments-api-7d9f6c5b48-x2kqp",
        "status": "CrashLoopBackOff",
        "restarts": 14,
        "skill_file": "skills/crashloopbackoff.md",
        "events": [
            "Warning  BackOff  pod/payments-api-7d9f6c5b48-x2kqp  Back-off restarting failed container payments-api",
            "Warning  Unhealthy  pod/payments-api-7d9f6c5b48-x2kqp  Readiness probe failed: connection refused",
        ],
        "logs": [
            "2026-12-28T01:12:04Z INFO  Starting PaymentsApiApplication",
            "2026-12-28T01:12:05Z ERROR FATAL: required config PAYMENT_GATEWAY_URL is missing",
            "2026-12-28T01:12:05Z ERROR Application run failed, exiting with code 1",
        ],
        "signals": {"exit_code": 1, "reason": "Error"},
    },
    {
        "id": "oomkilled",
        "title": "OOMKilled — report-worker killed at memory limit",
        "namespace": "reports",
        "pod": "report-worker-5c8b7d9f6a-m7tzr",
        "status": "OOMKilled",
        "restarts": 6,
        "skill_file": "skills/oomkilled.md",
        "events": [
            "Warning  OOMKilling  node/worker-3  Memory cgroup out of memory: killed process report-worker",
            "Normal   Killing     pod/report-worker-5c8b7d9f6a-m7tzr  Container report-worker exceeded memory limit 512Mi",
        ],
        "logs": [
            "2026-12-28T00:41:10Z INFO  Heap usage 412Mi / 512Mi limit",
            "2026-12-28T00:47:33Z WARN  Heap usage 498Mi / 512Mi limit, GC overhead rising",
            "2026-12-28T00:48:01Z ERROR java.lang.OutOfMemoryError: Java heap space",
        ],
        "signals": {"exit_code": 137, "reason": "OOMKilled", "memory_limit": "512Mi"},
    },
    {
        "id": "imagepullbackoff",
        "title": "ImagePullBackOff — checkout-web image not found",
        "namespace": "checkout",
        "pod": "checkout-web-6f7d8c9b5a-p4wln",
        "status": "ImagePullBackOff",
        "restarts": 0,
        "skill_file": "skills/imagepullbackoff.md",
        "events": [
            "Warning  Failed   pod/checkout-web-6f7d8c9b5a-p4wln  Failed to pull image \"registry.example.com/checkout-web:v2.4.1\": manifest unknown",
            "Warning  BackOff  pod/checkout-web-6f7d8c9b5a-p4wln  Back-off pulling image \"registry.example.com/checkout-web:v2.4.1\"",
        ],
        "logs": [
            "(no container logs — the container never started)",
        ],
        "signals": {"exit_code": None, "reason": "ImagePullBackOff",
                    "image": "registry.example.com/checkout-web:v2.4.1"},
    },
]

RULES = {
    "crashloopbackoff": {
        "match": lambda inc: inc["status"] == "CrashLoopBackOff"
        and any("FATAL" in line for line in inc["logs"]),
        "root_cause": "The application crashes during startup because required "
                      "config PAYMENT_GATEWAY_URL is missing. Kubernetes keeps "
                      "restarting it with backoff, which is the CrashLoopBackOff.",
        "evidence_keywords": ["FATAL", "Back-off restarting"],
        "suggested_fix": "Add PAYMENT_GATEWAY_URL to the payments-api ConfigMap/Secret "
                         "in namespace payments, then roll out the deployment and watch "
                         "one pod become Ready before scaling.",
        "risk": "Deleting the pod will not help; it will crash again. Config change "
                "needs human approval and the correct gateway URL for this environment.",
        "confidence": "high",
    },
    "oomkilled": {
        "match": lambda inc: inc["signals"].get("reason") == "OOMKilled"
        and inc["signals"].get("exit_code") == 137,
        "root_cause": "The container exceeded its 512Mi memory limit. Heap usage "
                      "climbed steadily to the limit and the kernel OOM-killed the "
                      "process (exit code 137).",
        "evidence_keywords": ["OOMKilling", "OutOfMemoryError", "498Mi"],
        "suggested_fix": "Check memory usage trend first. If the workload is legitimate, "
                         "raise the limit in a small step (512Mi to 768Mi) and set a "
                         "matching request. If usage keeps growing without bound, fix "
                         "the leak in report generation instead.",
        "risk": "Raising the limit without checking node capacity can starve other pods. "
                "If it is a leak, it will OOM again at any limit, only later.",
        "confidence": "high",
    },
    "imagepullbackoff": {
        "match": lambda inc: inc["status"] == "ImagePullBackOff"
        and any("manifest unknown" in e for e in inc["events"]),
        "root_cause": "Kubernetes cannot pull registry.example.com/checkout-web:v2.4.1 "
                      "because that tag does not exist in the registry (manifest unknown). "
                      "The container never started, so there are no logs.",
        "evidence_keywords": ["manifest unknown", "Back-off pulling"],
        "suggested_fix": "Confirm the intended release tag with the team, push that image "
                         "or correct the deployment image reference, then let Kubernetes "
                         "retry the pull.",
        "risk": "Pointing the deployment at a random existing tag can deploy the wrong "
                "version. Confirm the release tag first.",
        "confidence": "high",
    },
}


def get_incident(incident_id):
    for inc in INCIDENTS:
        if inc["id"] == incident_id:
            return inc
    return None


def load_skill(incident):
    path = BASE / incident["skill_file"]
    return path.read_text(encoding="utf-8") if path.exists() else ""


def investigate(incident_id):
    """Run the read-only investigation steps and return the verdict."""
    inc = get_incident(incident_id)
    if inc is None:
        raise KeyError(f"unknown incident: {incident_id}")
    skill_text = load_skill(inc)
    steps = [
        {"step": "read_pods",
         "detail": f"Pod {inc['pod']} in namespace {inc['namespace']}: "
                   f"status {inc['status']}, restarts {inc['restarts']} (read-only)"},
        {"step": "read_events",
         "detail": f"Read {len(inc['events'])} events (read-only)"},
        {"step": "read_logs",
         "detail": f"Read {len(inc['logs'])} log lines (read-only)"},
        {"step": "match_runbook_skill",
         "detail": f"Matched runbook skill {inc['skill_file']}"
                   + (" (loaded)" if skill_text else " (MISSING)")},
    ]
    rule = RULES[inc["id"]]
    if not rule["match"](inc):
        steps.append({"step": "conclude",
                      "detail": "No runbook rule matched the signals; escalate to a human."})
        return {"incident_id": inc["id"], "steps": steps, "matched": False,
                "root_cause": "No confident diagnosis from the available signals.",
                "evidence": [], "suggested_fix": "Escalate to the on-call engineer.",
                "risk": "Acting without a diagnosis can make the incident worse.",
                "confidence": "low", "skill_file": inc["skill_file"]}
    evidence = [line for line in inc["events"] + inc["logs"]
                if any(k in line for k in rule["evidence_keywords"])]
    steps.append({"step": "conclude",
                  "detail": "Root cause identified with quoted evidence; "
                            "fix suggested, waiting for human approval."})
    return {"incident_id": inc["id"], "steps": steps, "matched": True,
            "root_cause": rule["root_cause"], "evidence": evidence,
            "suggested_fix": rule["suggested_fix"], "risk": rule["risk"],
            "confidence": rule["confidence"], "skill_file": inc["skill_file"]}
