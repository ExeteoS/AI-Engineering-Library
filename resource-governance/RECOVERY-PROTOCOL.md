# RECOVERY-PROTOCOL · v0.2
Decision: Proposal | Evidence: Hypothesis | Implementation: Implemented (pilot; not validated)

After an atomic stage and before expensive work with a low remainder, provide a checkpoint: ID, goal, status, environment, branch/HEAD or not applicable, changed paths, checks, incomplete operations, restrictions, permissions, next step and rollback conditions. If writing is prohibited, report to owner as NOT_PERSISTED. Separate approval is required for commit and push.

On resumption, check actual state and budget availability. When a write outcome is unknown, read the target first. Do not retry blindly. On conflict, stop, preserve evidence and ask for a decision. A handoff does not expand permissions.
