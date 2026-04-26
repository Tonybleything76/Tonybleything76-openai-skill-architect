# Skill Discovery Interview

Use this guide before drafting `SKILL.md`. The goal is to understand the human workflow well
enough to decide whether a skill is appropriate and, if so, how narrow it should be.

## Interview Sequence

### 1. Job Definition

- What recurring job are you trying to make easier?
- Who performs this job today?
- How often does it happen?
- What outcome counts as success?
- What is expensive or frustrating about the current way?

### 2. Workflow Walkthrough

- Walk me through the workflow step-by-step.
- Where does the job begin?
- What inputs are required?
- What tools or systems are touched?
- What is the final output?
- Where do people get stuck, rework, or make mistakes?

### 3. Judgment vs. Mechanics

For each step, ask:

- Is this mostly mechanical or mostly judgment-heavy?
- Is there a stable rule or does it change every time?
- Can the step fail safely, or is it high-risk?
- What evidence tells you the step is "done right"?

### 4. Boundaries

- What requests should this future skill refuse or redirect?
- What adjacent jobs are tempting but should stay out of scope?
- What special cases happen often enough to support in v1?
- What edge cases should only be documented, not automated?

### 5. Resources

- Does the workflow rely on reusable reference material?
- Does it need templates, assets, schemas, or examples?
- Are there deterministic transforms better handled by a script?
- Are external APIs or sensitive systems involved?

## Decision Heuristics

Use a skill when most of these are true:

- The workflow is recurring.
- The same context has to be restated repeatedly.
- The job benefits from stored references or templates.
- There is a bounded success definition.
- The skill can stay narrow enough to explain when not to use it.

Prefer a prompt or checklist when most of these are true:

- The job is one-off.
- The workflow changes radically each time.
- The task is mostly raw ideation.
- Reusable files or scripts are unnecessary.

## Output Artifact

At the end of the interview, produce:

- one-sentence job statement
- primary user
- workflow steps
- pain points
- inputs and outputs
- candidate scope boundary
- recommendation: prompt, checklist, skill, skill plus scripts, or skill plus tooling
