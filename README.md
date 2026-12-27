# K8s Incident Investigator

**Status: MVP (A-lite) · sample data · read-only · not connected to a real cluster · zero spend**

A read-only AI-style agent that investigates Kubernetes failures, explains the
root cause with quoted evidence, suggests a fix, and waits for a human to
approve or reject. Approving only records the decision in an audit log — the
agent never executes anything on a cluster.

## Plain-English flow

**Why:** When a pod breaks at 2am, the on-call engineer reads pods, events and
logs, matches them against a runbook, and decides a fix. That first
investigation is slow and repetitive. This agent does the reading and the
matching, shows its evidence, and leaves the decision to the human.

**Who:** DevOps / platform engineers and on-call teams. Also a learning
project for agentic AI patterns: harness, skills, memory, tools, approval gate.

**Step by step:**
1. Pick one of 3 sample incidents: CrashLoopBackOff, OOMKilled, ImagePullBackOff.
2. Click **Investigate (read-only)**. The agent shows each step: read pods,
   read events, read logs, match the runbook skill, conclude.
3. Read the root cause, the evidence lines quoted from the sample events/logs,
   the suggested fix, and the risk note.
4. Approve or reject the fix, with your name and an optional note. The decision
   is stored in the audit log. Nothing is executed.
5. Past investigations and decisions stay in **Memory and audit log** (local
   SQLite, survives restart).

**Example:** `payments-api` is in CrashLoopBackOff with 14 restarts. The agent
reads the logs, finds `FATAL: required config PAYMENT_GATEWAY_URL is missing`,
matches `skills/crashloopbackoff.md`, and suggests adding the missing config
then rolling out — with the risk note that deleting the pod will not help.

## Architecture

```
Browser UI (glass, themes, i18n)
        |
        v
Python stdlib HTTP API  /api/v1  (+ legacy /api alias)
        |
        +-- engine.py        diagnosis rules, evidence extraction
        +-- skills/*.md      runbook skills the engine loads and references
        +-- data/memory.db   SQLite memory + audit log
        |
   sample incident data (pods / events / logs) — no real cluster
```

- **Harness:** the investigation loop in `engine.py` with fixed read-only steps.
- **Skills:** `skills/crashloopbackoff.md`, `skills/oomkilled.md`,
  `skills/imagepullbackoff.md` — readable runbooks the engine loads per incident.
- **Memory:** SQLite tables `investigations` and `decisions`.
- **Tools:** read-only sample pod/event/log readers (MCP-style tool boundary;
  a real read-only Kubernetes MCP server is the next phase).
- **Safety:** no secrets access, no delete/exec, every suggestion carries
  quoted evidence and a risk note, human approval gate before any action.

Stack note: this MVP runs on dependency-free Python 3 (standard library only)
so it runs anywhere with zero spend and no install step. The design maps
directly to a Java 21 + Spring Boot service for the production phase.

## How to run

```bash
cd k8s-incident-investigator
python3 app.py
# open http://127.0.0.1:8091
```

Tests:

```bash
python3 -m unittest discover -s tests -v
```

## API (versioned)

Base: `/api/v1` · legacy alias: `/api` (same handlers)

| Method | Path | What it does |
|---|---|---|
| GET | `/api/v1/health` | Health + mode (`sample-data`, read-only) |
| GET | `/api/v1/incidents` | List the 3 sample incidents |
| GET | `/api/v1/incidents/{id}` | One incident with events/logs |
| POST | `/api/v1/incidents/{id}/investigate` | Run investigation, store it, return steps/cause/evidence/fix/risk |
| POST | `/api/v1/investigations/{id}/decision` | Body `{"decision":"approve"\|"reject","note":"...","decided_by":"..."}` — records audit only, `executed:false` |
| GET | `/api/v1/memory` | Past investigations + decisions |

## CI/CD + Docker / Kubernetes deploy guide

**CI:** `.github/workflows/ci.yml` runs unit tests and builds the Docker image
on every push/PR.

**Docker:**
```bash
docker build -t k8s-incident-investigator .
docker run -p 8091:8091 -v investigator-data:/app/data k8s-incident-investigator
# or: docker compose up --build
```

**Kubernetes (when ready, read-only):** deploy the image with a ServiceAccount
that has only `get/list/watch` on pods, `pods/log`, events, deployments and
replicasets — never secrets, never exec, never mutating verbs. Keep the
approval gate in front of any future write action, and put the UI behind your
normal ingress/auth. Sample data must be replaced by the read-only cluster
reader before any real use.

**CD:** build image in CI, push to your registry, update the Deployment image
tag, verify `/api/v1/health`, keep the previous tag for rollback.

## Honest status

- MVP with **sample data only**; not connected to a real cluster.
- Diagnosis is rule-based over the 3 runbook skills; no LLM call in this phase.
- Memory/audit are local SQLite; single-user, no auth yet.
- Next phases: local kind/minikube read-only reader, more runbook skills,
  memory that learns from rejected suggestions, Spring Boot service.

## Contributors

- **Saurabh Jaju** — agent engine, MCP-style read-only tool boundary, architecture
- **Arati Rathi** — runbook skills review, dashboard UX, investigation flow
