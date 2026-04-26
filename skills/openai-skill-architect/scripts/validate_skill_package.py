#!/usr/bin/env python3
"""Validate a skill package against a lightweight rigor checklist."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def parse_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"')
    return fields


def validate(skill_dir: Path) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    checks: list[str] = []

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        errors.append("Missing SKILL.md")
        return {"errors": errors, "warnings": warnings, "checks": checks}

    text = skill_md.read_text()
    fields = parse_frontmatter(text)
    checks.append("Found SKILL.md")

    if "name" not in fields:
        errors.append("Frontmatter is missing `name`")
    else:
        checks.append("Frontmatter includes `name`")

    if "description" not in fields:
        errors.append("Frontmatter is missing `description`")
    else:
        checks.append("Frontmatter includes `description`")

    line_count = len(text.splitlines())
    if line_count > 500:
        warnings.append(f"SKILL.md is {line_count} lines; consider moving detail into references/")
    else:
        checks.append("SKILL.md length is within the recommended range")

    lower = text.lower()
    if "do not use" not in lower and "do not use for" not in lower:
        warnings.append("Missing explicit negative trigger language (`Do not use for`)")
    else:
        checks.append("Negative trigger language is present")

    if "references/" not in text:
        warnings.append("SKILL.md does not reference `references/`; progressive disclosure may be weak")
    else:
        checks.append("SKILL.md references `references/`")

    if "scripts/" not in text:
        warnings.append("SKILL.md does not mention `scripts/`; ensure deterministic helpers are handled intentionally")
    else:
        checks.append("SKILL.md references `scripts/`")

    openai_yaml = skill_dir / "agents" / "openai.yaml"
    if not openai_yaml.exists():
        warnings.append("Missing agents/openai.yaml")
    else:
        yaml_text = openai_yaml.read_text()
        for required in ("display_name", "short_description", "default_prompt"):
            if required not in yaml_text:
                warnings.append(f"agents/openai.yaml is missing `{required}`")
            else:
                checks.append(f"agents/openai.yaml includes `{required}`")

    references_dir = skill_dir / "references"
    if not references_dir.exists():
        warnings.append("Missing references/ directory")
    else:
        checks.append("references/ directory exists")

    return {"errors": errors, "warnings": warnings, "checks": checks}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a skill package.")
    parser.add_argument("skill_dir", help="Path to the skill directory")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    result = validate(Path(args.skill_dir))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for error in result["errors"]:
            print(f"ERROR: {error}")
        for warning in result["warnings"]:
            print(f"WARN: {warning}")
        for check in result["checks"]:
            print(f"OK: {check}")
        if not result["errors"] and not result["warnings"]:
            print("PASS: skill package meets the current lightweight checklist")
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
