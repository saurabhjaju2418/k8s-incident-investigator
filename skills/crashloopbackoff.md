# Skill: CrashLoopBackOff runbook

## When to use
Pod restarts again and again, status shows CrashLoopBackOff, exit code is non-zero.

## Read-only checks (in order)
1. Read pod status and restart count.
2. Read events for BackOff and failed probe messages.
3. Read previous container logs for the first fatal error line.
4. Check whether the error is config, dependency, or code.

## Root-cause rule
If logs contain a fatal startup error (missing config, connection refused,
exception on boot), the cause is the application failing during startup,
not Kubernetes itself. Kubernetes is only restarting it with backoff.

## Suggested fix pattern
Fix the startup error first (add the missing config / make the dependency
reachable), then roll out. Do not just delete the pod; it will crash again.

## Risk note
Deleting the pod or raising restart limits hides the real error.
Any config change needs human approval before it is applied.
