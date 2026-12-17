# SkLC governance

To propose a change to SkLC you must open a pull request. SkLC maintainers decide which changes to accept.

## To Add or Update Skills

When you add or change a bundled skill, include its assessment reports in the same pull request.

1. Run the [assessment kit](products/assessment-kit/README.md#assess) on the complete skill folder using an approved model provider.
2. Read the [assessment summary](products/assessment-kit/README.md#summarize) for confirmed problems, unresolved findings, and limits on what the assessment covered.
3. Commit `skillspector.json` and `adjudication.json` under `products/skill-bundle-assessments/<skill-name>/` with the skill files.

The model reviews `SKILL.md` and the scanner findings. Its report lists any supporting files from the submitted skill package that the assessment kit provided for review. See the [assessment kit’s review scope](products/assessment-kit/README.md#review-scope).

A human reviewer reads the skill instructions in `SKILL.md`, inspects the supporting files and scripts, and considers both reports before approving the change.

## Removing skills

When you remove a skill, remove its report pair in the same pull request.
