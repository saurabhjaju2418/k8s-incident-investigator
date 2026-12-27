# Skill: ImagePullBackOff runbook

## When to use
Pod stuck in ImagePullBackOff or ErrImagePull, container never starts.

## Read-only checks (in order)
1. Read pod status and the exact image name and tag.
2. Read events for Failed to pull image messages.
3. Check whether the error is not found, unauthorized, or network.
4. Verify the tag exists in the registry and the pull secret is present.

## Root-cause rule
If events say the manifest/tag was not found, the image reference is wrong
or the image was never pushed. If events say unauthorized, the registry
credential (imagePullSecret) is missing or expired.

## Suggested fix pattern
Correct the image name/tag or refresh the pull secret, then let Kubernetes
retry. Do not change the deployment to a random other tag.

## Risk note
Using an untested tag to "make it start" can deploy the wrong version.
Confirm the intended release tag with the team first.
