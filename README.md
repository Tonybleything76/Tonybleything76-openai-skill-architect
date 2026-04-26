# OpenAI Skill Architect

`openai-skill-architect-public` is a publishable repo scaffold for the `openai-skill-architect`
skill. The goal is to keep the skill package itself clean while giving you the minimum repo-level
files you would want before pushing to GitHub.

## Repo Shape

```text
openai-skill-architect-public/
├── .github/workflows/validate.yml
├── CONTRIBUTING.md
├── README.md
├── SECURITY.md
└── skills/
    └── openai-skill-architect/
```

## What This Skill Does

- interviews the workflow owner before drafting a skill
- decides whether the work should be a prompt, checklist, skill, or skill plus scripts
- produces a skill architecture plan with explicit boundaries
- validates the resulting package against lightweight rigor checks

## Local Validation

From this repo root:

```bash
python3 skills/openai-skill-architect/scripts/validate_skill_package.py skills/openai-skill-architect
python3 skills/openai-skill-architect/scripts/generate_skill_blueprint.py --input skills/openai-skill-architect/assets/sample-intake.json --output /tmp/openai-skill-architect-blueprint.md
```

## Install To Codex

This repo keeps the installable skill in `skills/openai-skill-architect/`.

To install locally for Codex:

```bash
mkdir -p ~/.codex/skills
cp -R skills/openai-skill-architect ~/.codex/skills/openai-skill-architect
```

## Before Publishing

- choose and add a real license
- review the trigger language in `skills/openai-skill-architect/SKILL.md`
- confirm the validation workflow still passes
- decide whether you want outside contributions
- update `SECURITY.md` with a real contact path

## Repo Hygiene Included

- `LICENSE` using MIT as the default starter license
- `CODEOWNERS`
- GitHub Actions validation workflow
- issue templates
- PR template

If you want a different license or maintainer handle, update those before pushing.
