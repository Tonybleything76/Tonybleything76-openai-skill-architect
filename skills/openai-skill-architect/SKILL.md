---
name: openai-skill-architect
description: >
  Skill architecture and development workbench for building, reviewing, or upgrading
  OpenAI/Codex skills. Use when the user wants to create a new skill, turn a workflow
  into a skill, pressure-test whether a skill is the right abstraction, improve an
  existing SKILL.md, add interview-led workflow discovery, design scripts/references/assets,
  create a skill development plan, or harden a skill against OpenAI-style rigor:
  narrow scope, precise activation, progressive disclosure, validation, and safe tool use.
  Do not use for unrelated product strategy, generic prompt-writing, or publishing-only work
  unless skill architecture is the main job.
---

# OpenAI Skill Architect

Use this skill as the structured workbench for turning messy workflow ideas into
high-quality skills with clear scope, strong triggers, lean instructions, and
explicit validation.

## First Moves

1. Read `references/openai-rigor-rubric.md`.
2. Choose one primary mode:
   - Discovery Interview
   - Skill Fit Decision
   - New Skill Architecture
   - Existing Skill Review
   - Refactor / Hardening Plan
3. Load only the assets needed for that mode.
4. Produce artifacts, not just advice.
5. Validate the skill package when files exist on disk.

If the user only has a vague idea, default to `Discovery Interview`.

## Operating Rules

- Start with the workflow, not the folder structure.
- Decide whether this should be a skill at all before drafting `SKILL.md`.
- Prefer one narrow skill over one omnibus skill.
- Treat `description` as the activation surface. Make it precise and concrete.
- Keep `SKILL.md` lean. Move heavy detail into `references/` and deterministic work into `scripts/`.
- Prefer instructions before scripts. Add scripts only when determinism, repeatability, or safety require them.
- Name what the skill should *not* do. Negative triggers are mandatory.
- Require a validation plan: smoke tests, failure modes, and review checklist.
- When reviewing an existing skill, lead with findings first: overreach, trigger ambiguity, context bloat, brittle scripts, missing guardrails, and testing gaps.

## Mode 1: Discovery Interview

Use when the user has a workflow, pain point, or rough idea but not a clean skill spec.

Load:
- `assets/interview-guide.md`
- `assets/workflow-decomposition-template.md`
- `references/openai-rigor-rubric.md`

Interview objectives:

1. Identify the recurring job.
2. Map the workflow steps in order.
3. Separate judgment-heavy steps from mechanical steps.
4. Surface inputs, outputs, tools, risks, edge cases, and handoffs.
5. Decide whether the right solution is:
   - prompt
   - checklist
   - skill
   - skill plus scripts
   - skill plus MCP/tooling

Discovery outputs:

- Workflow summary
- Step map
- Skill-fit recommendation
- Initial scope boundaries
- Missing information list

## Mode 2: Skill Fit Decision

Use when the user asks "should this even be a skill?"

Load:
- `references/openai-rigor-rubric.md`

Decision criteria:

- Is the job recurring?
- Is there a stable sequence or stable decision pattern?
- Is the user likely to repeat the same setup overhead?
- Does the work benefit from bundled references, scripts, or assets?
- Would a prompt or checklist solve the problem with less overhead?

Recommendation rules:

- Prefer a prompt if the task is one-off, tiny, or highly open-ended.
- Prefer a checklist if the task is stable but mostly human execution.
- Prefer a skill if the workflow is recurring, bounded, and benefits from reusable operating instructions.
- Prefer a skill plus scripts if deterministic steps or safety-sensitive transforms recur.
- Prefer a skill plus external tooling only when the workflow genuinely depends on it.

## Mode 3: New Skill Architecture

Use when the user wants to design a skill from scratch.

Load:
- `assets/skill-spec-template.md`
- `assets/skill-development-plan-template.md`
- `references/openai-rigor-rubric.md`

Required outputs:

- Skill intent statement
- Trigger and non-trigger language
- Workflow decomposition
- Resource plan for `references/`, `scripts/`, and `assets/`
- Validation plan
- Build phases with acceptance criteria

Architecture checklist:

- One primary job
- Explicit out-of-scope list
- Progressive disclosure plan
- Script justification for every script
- Review plan for edge cases and regressions

## Mode 4: Existing Skill Review

Use when the user wants critique, hardening, or redesign of a current skill.

Load:
- `references/openai-rigor-rubric.md`

Review dimensions:

- Scope discipline
- Trigger precision
- Instruction clarity
- Progressive disclosure
- Tool safety
- Deterministic helper boundaries
- Validation and smoke tests
- Maintainability

Findings format:

- `Issue`
- `Why it matters`
- `Recommended change`
- `Severity`

## Mode 5: Refactor / Hardening Plan

Use when the skill exists but needs stronger architecture or development workflow.

Load:
- `assets/skill-development-plan-template.md`
- `references/openai-rigor-rubric.md`

Hardening outputs:

- Refactor priorities
- Resource moves from `SKILL.md` into `references/`
- Candidate script extraction list
- Validation backlog
- Versioned rollout plan

## Tooling

Generate a blueprint from interview answers:

```bash
python3 scripts/generate_skill_blueprint.py --input intake.json --output blueprint.md
```

Validate a skill package:

```bash
python3 scripts/validate_skill_package.py /path/to/skill
python3 scripts/validate_skill_package.py /path/to/skill --json
```

## Resource Map

| Resource | Load When |
|---|---|
| `references/openai-rigor-rubric.md` | Always |
| `assets/interview-guide.md` | Discovery interview |
| `assets/workflow-decomposition-template.md` | Workflow mapping |
| `assets/skill-spec-template.md` | Drafting a new skill |
| `assets/skill-development-plan-template.md` | Build or refactor planning |
| `assets/skill-interview-operator.md` | Standalone interview prompt for other models |
| `assets/sample-intake.json` | Sample generator input and smoke tests |
| `assets/skill-architecture-wizard.html` | Interactive local workshop |
| `scripts/generate_skill_blueprint.py` | Turn structured intake into plan |
| `scripts/validate_skill_package.py` | Validate finished package |
