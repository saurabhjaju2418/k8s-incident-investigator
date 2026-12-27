# Skill: OOMKilled runbook

## When to use
Container terminated with reason OOMKilled, exit code 137, restarts after
memory usage climbs.

## Read-only checks (in order)
1. Read pod status and last termination reason.
2. Read events for OOMKilling messages.
3. Read logs for heap / memory growth lines before the kill.
4. Compare the memory limit with actual usage pattern.

## Root-cause rule
If the termination reason is OOMKilled and logs show steady memory growth,
the container exceeded its memory limit. Either the limit is too low for
the workload or the application leaks memory.

## Suggested fix pattern
First confirm with usage data, then either raise the memory limit in small
steps or fix the leak. Never remove the limit completely.

## Risk note
Raising limits without checking node capacity can starve other pods.
A leak will OOM again at any limit, only later.
