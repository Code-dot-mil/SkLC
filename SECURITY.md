# SkLC security

## Reporting a security issue

Report a suspected vulnerability in SkLC through the repository's [private vulnerability reporting form](https://github.com/Code-dot-mil/SkLC/security/advisories/new).

Identify the affected component or skill and include the release version and commit SHA when available. Describe what you observed and the potential impact.

## Bundled skill review

[Skill governance](GOVERNANCE.md#to-add-or-update-skills) explains how SkLC reviews changes to bundled skills. The [assessment results](products/skill-bundle-assessments/README.md#read-the-included-summary) show what the review covered. See [how CI matches the evidence to each skill and which preview artifacts require a **Safe to use** recommendation](CI.md#what-runs-in-ci).

## Dependency vulnerability management

The maintainer responsible for dependency alerts reviews high and critical alerts in GitHub Security as they arrive, reviews the remaining alerts weekly, and escalates unresolved alerts to a repository administrator.

See the [Dependabot configuration](.github/dependabot.yml) for the package ecosystems, update schedule, and grouping rules.
