# Contributing

## Ground Rules

- Keep the skill narrow.
- Do not add extra documentation inside the skill package unless it directly supports runtime use.
- Prefer `references/` over bloating `SKILL.md`.
- Add scripts only when determinism or validation justifies them.
- Keep trigger and non-trigger language explicit.

## Validation

Run these before proposing changes:

```bash
python3 skills/openai-skill-architect/scripts/validate_skill_package.py skills/openai-skill-architect
python3 skills/openai-skill-architect/scripts/generate_skill_blueprint.py --input skills/openai-skill-architect/assets/sample-intake.json --output /tmp/openai-skill-architect-blueprint.md
```

## Review Focus

Reviewers should look for:

- scope creep
- trigger ambiguity
- unnecessary scripts
- weak validation
- duplicated material between `SKILL.md` and `references/`
