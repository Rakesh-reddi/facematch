# Observability

## Purpose

DevOps: Observability.

## Background

GPU and media systems need cost-aware ops and strong deploy discipline.

## Goals

- Repeatable envs
- Safe deploys
- Visible SLOs

## Scope

**In scope**
- AWS infra + CI

**Out of scope**
- Multi-cloud active-active

## Requirements

- IaC for all prod resources
- Secrets not in CI logs

## Functional Requirements

- OTel traces/metrics/logs
- Grafana/Datadog dashboards: job latency, GPU util, credit errors
- Sentry for exceptions
- Alert on job fail rate and cost spikes

## Non-functional Requirements

- Staging parity for AI path
- Deploy rollback < 15 min ASSUMPTION

## Architecture

Terraform + GHA + ECS/ASG + observability stack.

## Design Decisions

- Terraform over CDK
- GHA over Circle

## Trade-offs

- Managed k8s deferred

## Dependencies

- ../06_System_Architecture/04_Deployment_Architecture.md

## Flows

PR → CI → staging → approve → prod

## Examples

- Canary 5% traffic on new restyle model_key

## Edge Cases

- GPU AMI bake failure
- Terraform drift

## Acceptance Criteria

- Runbooks linked from alerts

## Future Improvements

- GitOps

## References

- Terraform AWS modules

## Related Documents

- ../18_SOP/02_Model_Rollback.md
- ../18_SOP/04_Release_SOP.md

## Open Questions

- Datadog vs Grafana Cloud final vendor
