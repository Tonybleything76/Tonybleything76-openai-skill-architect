# OpenAI Skill Rigor Rubric

Use this rubric to design or review a skill against a high-quality Codex/OpenAI-style bar.

## 1. Scope Discipline

Strong:

- One primary job
- Narrow enough to explain quickly
- Adjacent jobs explicitly excluded

Weak:

- "Do everything for this domain"
- Multiple unrelated outcomes hidden in one skill
- No refusal boundary

## 2. Trigger Precision

Strong:

- Description names concrete user intents
- Includes synonyms and common request forms
- Includes explicit "do not use for" language

Weak:

- Vague marketing language
- Trigger relies on one exact phrase
- No negative triggers

## 3. Progressive Disclosure

Strong:

- `SKILL.md` contains only essential workflow guidance
- Deep detail moved to `references/`
- Deterministic work moved to `scripts/`

Weak:

- Giant monolithic `SKILL.md`
- Redundant detail copied into multiple files
- No load strategy for large references

## 4. Workflow Grounding

Strong:

- Built from a real workflow
- Inputs, outputs, and handoffs are explicit
- Judgment-heavy and mechanical steps are distinguished

Weak:

- Abstract guidance disconnected from actual work
- No definition of done
- No sequence or decision logic

## 5. Script Discipline

Strong:

- Scripts exist only when determinism, safety, or repetition justify them
- Script side effects are understandable
- Validation scripts exist where useful

Weak:

- Scripts used because they "feel powerful"
- Hidden network calls or file writes
- Business logic duplicated across script and prose

## 6. Safety and Failure Handling

Strong:

- Risky actions are surfaced
- Failure modes are named
- Sensitive data or destructive actions are considered

Weak:

- Happy-path only
- No mention of unsafe or low-confidence cases
- Encourages tool use with no guardrails

## 7. Validation

Strong:

- Positive tests
- Negative tests
- Review checklist
- Regression or maintenance path

Weak:

- No way to tell if the skill still works
- Only subjective "looks good"

## High-Bar Review Questions

- Is this really one skill, or three skills glued together?
- Could the activation description misfire on unrelated work?
- Does the workflow reflect how users actually do the job?
- Is anything in `SKILL.md` better placed in `references/` or `scripts/`?
- If a new maintainer inherited this skill, would the structure make sense?
