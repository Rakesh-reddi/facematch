# Git Review CI

## Purpose

Branching, commits, reviews, CI gates.

## Background

AI-assisted commits need strong review on billing, authz, and model changes.

## Goals

- Safe mainline
- Traceable history

## Scope

**In scope**
- GitHub flow

**Out of scope**
- GitLab

## Requirements

- Branch: main, develop optional, feature/* fix/*
- Conventional commits: feat/fix/docs/chore/refactor/test
- PR required; 1 reviewer minimum; 2 for billing/security/AI model
- CI must pass
- No --no-verify unless emergency + documented

## Functional Requirements

- CODEOWNERS for /apps/api/src/billing and /apps/worker-gpu

## Non-functional Requirements

- PR descriptions link ProjectDocs section

## Architecture

GitHub Actions as CI system of record.

## Design Decisions

- Squash merge preferred

## Trade-offs

- Speed vs review depth on AI changes — require eval note

## Dependencies

- ../13_DevOps/02_CICD.md
- ../16_Cursor/

## Flows

branch → PR → CI → review → merge → deploy staging

## Examples

- feat(jobs): reserve credits before enqueue

## Edge Cases

- Revert plan for model flag

## Acceptance Criteria

- Branch protection enabled before launch

## Future Improvements

- Required CODEOWNERS for privacy

## References

- Conventional Commits

## Related Documents

- ../18_SOP/04_Release_SOP.md

## Open Questions

- Whether develop branch is used
