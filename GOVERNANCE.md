# SkLC governance

To propose a change to SkLC you must open a pull request. SkLC maintainers decide which changes to accept.

## To Add or Update Skills

For every new or updated bundled skill, the contributor runs the SkLC assessment kit on the complete skill package. The kit runs the SkillSpector scanner, then asks the model to review its findings. The contributor commits both reports with the skill files in the pull request. See the [pull request assessment guide](CI.md#pull-request-assessment-review).

The model reviews `SKILL.md` and the scanner findings. Its report lists any supporting files from the submitted skill package that the assessment kit provided for review. See the [assessment kit’s review scope](products/assessment-kit/README.md#review-scope).

A human reviewer reads the skill instructions in `SKILL.md`, inspects the supporting files and scripts, and considers both reports before approving the change.
