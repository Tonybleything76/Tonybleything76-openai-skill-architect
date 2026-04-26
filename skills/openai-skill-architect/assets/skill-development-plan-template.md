# Skill Development Plan

## Phase 1: Discovery

Goal: prove the workflow is real and bounded.

Deliverables:

- Interview summary
- Workflow decomposition
- Skill-fit decision

Acceptance criteria:

- Recurring job is clearly named
- Inputs and outputs are explicit
- In-scope and out-of-scope are distinct

## Phase 2: Architecture

Goal: design the package structure and activation logic.

Deliverables:

- Draft `SKILL.md` outline
- Trigger language
- Resource map

Acceptance criteria:

- Single primary job
- Description has clear positive and negative triggers
- Script usage is justified

## Phase 3: Build

Goal: create the actual package.

Deliverables:

- `SKILL.md`
- `agents/openai.yaml`
- required `references/`, `scripts/`, and `assets/`

Acceptance criteria:

- Package structure is complete
- Instructions are concise
- References are discoverable but not bloating `SKILL.md`

## Phase 4: Validation

Goal: confirm the skill behaves as intended.

Deliverables:

- Validation report
- Smoke test set
- Revision list

Acceptance criteria:

- Positive test prompts succeed
- Negative test prompts do not mis-trigger
- Warnings and edge cases are documented

## Phase 5: Hardening

Goal: prepare the skill for reuse, maintenance, and review.

Deliverables:

- Refactor list
- Maintenance notes
- Publication/readiness checklist if needed

Acceptance criteria:

- No obvious scope creep
- Tool and script boundaries are clear
- Validation path can be repeated later
