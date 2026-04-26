#!/usr/bin/env python3
"""Generate a skill blueprint from structured interview answers."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Iterable


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str):
        return [line.strip("- ").strip() for line in value.splitlines() if line.strip()]
    return [str(value).strip()]


def _workflow_steps(raw_steps: Any) -> list[dict[str, str]]:
    steps: list[dict[str, str]] = []
    if isinstance(raw_steps, list):
        for item in raw_steps:
            if isinstance(item, dict):
                steps.append(
                    {
                        "name": str(item.get("name", "")).strip(),
                        "inputs": str(item.get("inputs", "")).strip(),
                        "output": str(item.get("output", "")).strip(),
                        "judgment": str(item.get("judgment", "")).strip(),
                        "stability": str(item.get("stability", "")).strip(),
                    }
                )
            else:
                steps.append(
                    {
                        "name": str(item).strip(),
                        "inputs": "",
                        "output": "",
                        "judgment": "",
                        "stability": "",
                    }
                )
    elif isinstance(raw_steps, str):
        for line in raw_steps.splitlines():
            line = line.strip("- ").strip()
            if line:
                steps.append(
                    {
                        "name": line,
                        "inputs": "",
                        "output": "",
                        "judgment": "",
                        "stability": "",
                    }
                )
    return steps


def _score_recurrence(data: dict[str, Any]) -> tuple[int, str]:
    recurrence = str(data.get("workflow_frequency", "")).lower()
    per_week = data.get("runs_per_week")
    if isinstance(per_week, (int, float)):
        if per_week >= 5:
            return 5, "highly recurring"
        if per_week >= 2:
            return 4, "recurring"
        if per_week >= 1:
            return 3, "moderately recurring"
        return 1, "rare"
    if any(token in recurrence for token in ("daily", "every day", "multiple", "weekly")):
        return 4, recurrence or "recurring"
    if any(token in recurrence for token in ("monthly", "quarterly")):
        return 2, recurrence or "occasional"
    if recurrence:
        return 3, recurrence
    return 2, "unspecified"


def _score_scope(data: dict[str, Any], steps: list[dict[str, str]]) -> tuple[int, str]:
    non_goals = _as_list(data.get("non_goals"))
    if 3 <= len(steps) <= 8 and non_goals:
        return 5, "bounded workflow with explicit exclusions"
    if 2 <= len(steps) <= 10:
        return 4, "workflow appears bounded"
    if len(steps) > 10:
        return 2, "workflow may be too broad"
    return 2, "scope needs more definition"


def _score_reuse(data: dict[str, Any]) -> tuple[int, str]:
    refs = _as_list(data.get("reference_candidates")) + _as_list(data.get("tools"))
    if len(refs) >= 4:
        return 5, "strong reusable context surface"
    if len(refs) >= 2:
        return 4, "some reusable context"
    return 2, "limited reusable context identified"


def _score_determinism(data: dict[str, Any]) -> tuple[int, str]:
    script_candidates = _as_list(data.get("script_candidates"))
    deterministic_need = str(data.get("deterministic_need", "")).lower()
    if script_candidates or deterministic_need in {"high", "yes"}:
        return 4, "some deterministic helpers likely justified"
    if deterministic_need in {"low", "no"}:
        return 2, "instructions likely sufficient"
    return 3, "determinism needs clarification"


def _score_risk(data: dict[str, Any]) -> tuple[int, str]:
    risks = _as_list(data.get("risks"))
    if not risks:
        return 2, "risk surface not described"
    if any("sensitive" in risk.lower() or "delete" in risk.lower() for risk in risks):
        return 5, "risk surface needs explicit guardrails"
    return 3, "ordinary workflow risk"


def _recommendation(
    recurrence: int,
    scope: int,
    reuse: int,
    determinism: int,
    steps: list[dict[str, str]],
) -> str:
    if recurrence <= 2 and len(steps) <= 2:
        return "Prompt or checklist"
    if scope <= 2:
        return "Narrow the workflow before building a skill"
    if determinism >= 4:
        return "Skill plus scripts"
    if reuse >= 4 and len(steps) >= 3:
        return "Skill"
    return "Skill, pending tighter scoping"


def _format_bullets(items: Iterable[str], fallback: str = "_None provided_") -> str:
    cleaned = [item for item in items if item]
    if not cleaned:
        return fallback
    return "\n".join(f"- {item}" for item in cleaned)


def build_markdown(data: dict[str, Any]) -> str:
    steps = _workflow_steps(data.get("workflow_steps"))
    recurrence_score, recurrence_note = _score_recurrence(data)
    scope_score, scope_note = _score_scope(data, steps)
    reuse_score, reuse_note = _score_reuse(data)
    determinism_score, determinism_note = _score_determinism(data)
    risk_score, risk_note = _score_risk(data)
    recommendation = _recommendation(
        recurrence_score, scope_score, reuse_score, determinism_score, steps
    )

    skill_name = data.get("skill_name", "unnamed-skill")
    purpose = str(data.get("problem_statement", "")).strip() or "No problem statement provided."
    primary_user = str(data.get("primary_user", "")).strip() or "Unspecified"
    workflow_name = str(data.get("workflow_name", "")).strip() or "Unspecified workflow"
    trigger_examples = _as_list(data.get("trigger_examples"))
    non_goals = _as_list(data.get("non_goals"))
    references = _as_list(data.get("reference_candidates"))
    scripts = _as_list(data.get("script_candidates"))
    tools = _as_list(data.get("tools"))
    outputs = _as_list(data.get("outputs"))
    risks = _as_list(data.get("risks"))

    workflow_rows = []
    for index, step in enumerate(steps, start=1):
        workflow_rows.append(
            "| {idx} | {name} | {inputs} | {output} | {judgment} | {stability} |".format(
                idx=index,
                name=step["name"] or "_",
                inputs=step["inputs"] or "_",
                output=step["output"] or "_",
                judgment=step["judgment"] or "_",
                stability=step["stability"] or "_",
            )
        )

    return f"""# Skill Blueprint: {skill_name}

## Executive Summary

- Recommended abstraction: **{recommendation}**
- Workflow: **{workflow_name}**
- Primary user: **{primary_user}**
- Problem statement: {purpose}

## Skill-Fit Scores

| Dimension | Score (1-5) | Note |
|---|---:|---|
| Recurrence | {recurrence_score} | {recurrence_note} |
| Scope clarity | {scope_score} | {scope_note} |
| Reusable context | {reuse_score} | {reuse_note} |
| Deterministic helper need | {determinism_score} | {determinism_note} |
| Risk / guardrail need | {risk_score} | {risk_note} |

## Workflow Decomposition

| Step | Action | Inputs | Output | Judgment | Stability |
|---|---|---|---|---|---|
{chr(10).join(workflow_rows) if workflow_rows else '| 1 | _Add steps_ | _ | _ | _ | _ |'}

## Trigger Surface

### Likely user intents

{_format_bullets(trigger_examples)}

### Explicit non-goals

{_format_bullets(non_goals)}

## Resource Plan

### Candidate references

{_format_bullets(references)}

### Candidate scripts

{_format_bullets(scripts)}

### External tools or systems

{_format_bullets(tools)}

### Expected outputs

{_format_bullets(outputs)}

## Risk Notes

{_format_bullets(risks)}

## Development Plan

1. **Discovery**
   - Confirm the workflow boundary.
   - Resolve missing inputs, outputs, and definition of done.
2. **Architecture**
   - Draft precise trigger and non-trigger language.
   - Decide what belongs in `SKILL.md` vs `references/` vs `scripts/`.
3. **Build**
   - Create `SKILL.md`, `agents/openai.yaml`, and only the needed support files.
4. **Validation**
   - Run positive and negative trigger tests.
   - Review script justification and risk handling.
5. **Hardening**
   - Trim context bloat.
   - Add maintenance and regression checks.

## Starter `SKILL.md` Stub

```md
---
name: {skill_name}
description: >
  Replace this with a precise activation description that names the workflow,
  user intents, and out-of-scope cases.
---

# {skill_name.replace('-', ' ').title()}

## First Moves

1. Read the most important reference file.
2. Choose the correct mode for the user's request.
3. Produce the requested artifact.

## Do Use For

{_format_bullets(trigger_examples, fallback='- Add concrete trigger phrases')}

## Do Not Use For

{_format_bullets(non_goals, fallback='- Add adjacent jobs to exclude')}
```
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a skill blueprint from intake JSON.")
    parser.add_argument("--input", required=True, help="Path to intake JSON")
    parser.add_argument("--output", help="Optional markdown output path")
    args = parser.parse_args()

    input_path = Path(args.input)
    data = json.loads(input_path.read_text())
    markdown = build_markdown(data)

    if args.output:
        Path(args.output).write_text(markdown)
    else:
        print(markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
