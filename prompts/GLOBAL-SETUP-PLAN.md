# Global Setup Plan

## Relevance decision
Yes, this structure is relevant to all projects as a baseline operating model.

Use full mode for medium/large changes, use light mode for tiny fixes.

## Setup strategy
1. Create a shared template repo containing this `prompts/` structure.
2. Add bootstrap automation to copy/update this structure into active repos.
3. Standardize a spec-first rule: no implementation for non-trivial work before spec.
4. Require output-format compliance for architecture, planning, breakdown, and validation.
5. Require workflow compliance for cleanup and commit.

## Governance model
- Owner: platform/dev productivity team.
- Change control: PRs with versioned changelog.
- Release cadence: weekly or sprint-based.
- Backward compatibility: keep file names stable; version instruction sections.

## Rollout phases
1. Pilot (2-3 repositories, 1 sprint).
2. Measure defects/rework/cycle-time deltas.
3. Tune instructions and fallback triggers.
4. Expand to all active services.
5. Enforce via PR template checklist.

## Metrics to track
- Planning quality: % tasks with explicit done criteria.
- Execution reliability: % tasks passing validation first run.
- Review friction: review cycles per PR.
- Escapes: defects found after merge/release.
- Throughput: lead time from spec approved to merged.

## Risks and mitigations
- Risk: process overhead on tiny tasks.
  Mitigation: use `light` mode with reduced artifact requirements.
- Risk: stale prompts diverging from real architecture.
  Mitigation: quarterly prompt audit and update owners.
- Risk: blind trust in generated outputs.
  Mitigation: mandatory validation evidence and human review gates.
