# Decision index

This index records accepted decisions and their rationale. See the [proposed documentation ADR](ADR_Project_Documentation.md#consequences) for the decision-record format.

## 1. Customer environment

The primary environment for our hostable products is GitLab, specified by our customer's requirements. Our products prioritize GitLab compatibility to keep the supported deployment path aligned with the customer’s hosting environment.

The secondary environment for our hostable products is GitHub. GitHub is a viable hosting environment for some DoW customers, but not an active customer's requirements.

## 2. Maintainer environment

Maintainers will use this GitHub repository as the source of truth and product releases. General skill usage, lifecycle, and exchange guidance will be published from the Code-dot-mil AI4SDLC GitHub repository. This allows our current and future customers clear and open access to our products and guidance.

## 3. Products

The team shall deliver 6 standalone products:

- Skill lifecycle (SkLC) guidance and documentation (via Code-dot-mil AI4SDLC)
- Initial skill bundle for a software developer persona with 4 skills
- Assessments for the initial skill bundle
- Assessment kit
- Deployment kit (prebuilt)
- Deployment kit (operator)

Standalone products let teams adopt one or more capabilities based on their use-case(s) without requiring adoption of the entire suite.

## 4. SkillSpector

NVIDIA SkillSpector will be the baseline skill assessor and run in `llm-assisted` scan mode by default. `static-only` has a high false positive rate, must be explicitly requested, and must not be used as a fallback when `llm-assisted` is configured but unavailable. This avoids silently substituting a mode with more false positives.

SkillSpector installation and dependency management are outside the assessment kit's scope. Upstream assessment CI installs its pinned scanner at runtime. Consumers provide their own installation. The assessment kit requires an external `skillspector` executable on `PATH` for assessment. The compatibility target is SkillSpector `>=2.11.2,<3` through its public CLI and JSON report format. Versions 2.11.2 and 2.12.0 have been exercised.

Using the public scanner interface keeps scanner installation independent, reduces the dependency management tree for the maintainers, and provides more freedom for the downstream consumer to manage and remediate dependencies based on their security needs independent of upstream maintainer cadence.

## 5. Assessment errors

Define all assessment-kit exception types in `skill_assessment/errors.py`. Commands and callers import these shared types. Command modules own parsing and execution, not exception definitions. Shared exception types give commands and callers a consistent way to handle and a central place to discover assessment failures.

## 6. Assessment distribution

Publish the assessment-kit wheel as a separate download alongside the ZIPs in each [authorized SkLC release](../CI.md#prepare-a-draft). This lets users install the assessment CLI independently of the skill bundle and deployment kits in a python native way.

Use one SkLC release version for all artifacts. A shared version lets users identify the downloads that were prepared together.

Use the Python-normalized form of the SkLC release version for the wheel’s package version. This keeps the wheel tied to the same release while using a version Python packaging tools recognize, such as `1.2.3rc1` for `v1.2.3-rc.1`.

Build the wheel with `uv build` and rely on Python packaging tools to validate the wheel format. This keeps packaging rules with the tools that implement them and avoids maintaining duplicate checks in SkLC.

Require a GitHub-provided SHA-256 digest for each release asset. Users can compare the digest of a downloaded file with the published value to verify that it matches the uploaded asset.

## 7. Coverage and assessment scope

Keep coverage diagnostics advisory by default and retain them in the assessment evidence. Scanner diagnostics can flag ordinary text as a missing file reference, so making them advisory prevents those false gaps from automatically blocking a safe verdict. Use `--enforce-coverage` to require sufficient adjudication coverage for a safe verdict, or `--no-enforce-coverage` to explicitly select the advisory policy. See [coverage enforcement](../products/assessment-kit/README.md#coverage-enforcement).

Adjudicate findings in batches and limit safety verdicts to the evidence reviewed. Start with `SKILL.md`, scanner evidence, and a file inventory, and allow one supporting-file request per batch. The model’s context window must accommodate the prompt and evidence, the model’s reasoning, any tool calls and results, and the final response. Batching findings and supplying supporting files on request helps keep each review within that budget. See the [assessment kit's review scope](../products/assessment-kit/README.md#review-scope) for how the kit handles those requests.

Record any requested supporting file that cannot be read and withhold a safe verdict even under the advisory policy. The adjudicator needs that evidence to complete its judgment.

## 8. Bundled skill release criteria

For SkLC maintainers, pull request, main branch, and release CI require a **Safe to use** adjudication matching the exact contents of every bundled skill before building exchange previews or preparing a release. We follow our own advise in publishing or distributing a skill only after it has received both a favorable adjudication and [human review](../GOVERNANCE.md#from-proposed-change-to-published-evidence).

Operators may decide whether to publish a skill whose current assessment recommends caution. If they publish it, the exchange displays the assessment. Operators can require human review after the site is built and before publication.

## 9. SkillSpector and its reports

Do not modify SkillSpector or change its reports. This keeps SkLC’s assessment logic independent of scanner internals, reducing maintenance when SkillSpector changes and making it easier to add or replace an assessor.

## 10. Skill bundle naming

`skill-catalog` was renamed to `skill-bundle`. “Bundle” describes skills distributed together and avoids confusion with the exchange catalog.

## 11. Self-contained product delivery instructions

Product READMEs may repeat a complete, verbatim procedure when including a shared document would complicate product delivery. This keeps each delivered product usable on its own without extra packaging or delivery steps.
