# SkLC

> **RC · Release candidate.** Available for sponsor evaluation and feedback. Wait for release approval before using SkLC or the bundled skills in production.

Skill Lifecycle (SkLC) repository and components provide guidance and tools to help teams use, assess, and share **agent skills**.

An **AI agent** is an AI application that can carry out tasks using instructions and tools. A **skill** gives an agent reusable instructions for a particular task. For example, a team could write a skill to help an agent check a document against a checklist, so people do not have to explain the same process each time.

## Why

Creating a skill is more than crafting useful instructions. Its authors need to understand who will use it, check that it behaves as intended, decide when it is ready to share, and revisit those decisions as the skill, model, or environment changes. Its users need to know what the skill does, when to use it, and what to check before relying on its output. The [five-stage skill lifecycle](#the-skill-lifecycle) below shows how that work fits together, from deciding what a skill should do to maintaining it in use.

## Status

We’re preparing v1.4.0 for teams to try SkLC and share feedback. The [product table below](#choose-a-starting-point) shows what each product does and links to its setup guide. Wait for v1.4.0 to be published before downloading packages to try.

- **Feedback on v1.4.0.** We’d like to hear what you think of [assessments from Operator merge requests](https://github.com/Code-dot-mil/SkLC/pull/114), the [version and build date in the exchange footer](https://github.com/Code-dot-mil/SkLC/pull/115), and the assessment kit’s ability to [review findings in batches with supporting files](https://github.com/Code-dot-mil/SkLC/pull/116).
- **Operator upgrades.** Upgrade testing is still underway. The proposed [ready-to-deploy kit](https://github.com/Code-dot-mil/SkLC/pull/143) includes procedures for future upgrades and rollback. [Direct installation of bundled skills through the Skills CLI](https://github.com/Code-dot-mil/SkLC/pull/129) is also proposed.
- **Exchange preview.** The upstream Skill Exchange is deployed from [Code-dot-mil/skills](https://github.com/Code-dot-mil/skills) using the SkLC Operator kit. [Open the preview](https://code-dot-mil.github.io/skills/) to browse the bundled skills and their assessment reports.
- **Skills under evaluation.** The bundled skills help us maintain this repository. We’re considering a few general-purpose maintainer skills for the bundle, including [scoping contributions](.agents/skills/scope-maintainable-contribution/SKILL.md), [writing tests that hold up through refactoring](.agents/skills/durable-behavior-tests/SKILL.md), and [pair programming with agents](.agents/skills/pair-programming/SKILL.md). The SkLC-specific skills in [.agents/skills/](.agents/skills/) help with tasks such as preparing and evaluating releases.

### Validation

We validate SkLC by using the products ourselves. The assessment kit has helped us assess the bundled skills and at least 50 other skills developed in-house. The [bundle’s assessment reports](products/skill-bundle-assessments/) include the scanner findings and the adjudications we reviewed and approved.

Following the guides shipped with the Prebuilt and Operator kits, we deployed both to internal GitLab preview repositories. We also used the Operator kit to publish the [public Skill Exchange preview](https://code-dot-mil.github.io/skills/).

## Scope

For teams getting started with skills, SkLC provides a bundle of four starter skills for software development and a Prebuilt Skill Exchange. The exchange is a working reference implementation you can deploy as supplied. It lets visitors browse the starter skills, read their instructions and assessment results, and download them for use with a compatible agent.

If your team already has skills and needs a way to review them, use the Assessment kit to assess individual skills or the Operator kit to assess your whole catalog and share the results on your own exchange.

Your team is responsible for testing skills in its own setup and deciding which ones to approve for use or sharing.

---

## Get started

You can install skills, assess skills, or host an exchange independently. The table below pairs each product with its download and setup guide. The sections that follow explain what to expect from each option.

If you’d like some background, AI4SDLC explains [what an AI agent does](https://code.mil/AI4SDLC/plays/ai-autonomy_continuum_play/#22-what-is-an-ai-agent). Keep an eye out for the upcoming _Using a skill_ play from AI4SDLC. For other guidance, browse the Plays section of the [AI4SDLC site](https://code.mil/AI4SDLC/).

### The skill lifecycle

The Skill Lifecycle organizes skill development and maintenance into five stages.

![Five stages: Define, Build, Validate, Release, and Operate. A revision loop connects the stages so feedback can lead to further definition, changes, and testing.](docs/assets/skill-lifecycle-overview_v2.png)

| Stage | What it accomplishes |
| --- | --- |
| **Define** | Establish the problem, intended users, expected behavior, and who is responsible for the skill. |
| **Build** | Write the instructions and add the examples, scripts, or other supporting material the task needs. |
| **Validate** | Check when the skill activates, the quality of its results, and potential safety or security problems. Gather evidence for the release decision. |
| **Release** | Decide whether a version is ready for its intended users and make it available with the relevant review evidence. |
| **Operate** | Collect feedback, investigate failures, and reassess the skill as its dependencies, models, or operating conditions change. Update or retire it when needed. |

These stages form a cycle. Feedback during use—or a problem found during validation—can send a skill back for further definition, changes, and testing.

The tools in this repository support parts of that lifecycle. The assessment kit helps gather validation evidence, while the skill bundle and deployment kits help distribute skills and assessment reports.

### Choose a starting point

| Your goal | What to use (starting point) | Guide | Download |
| --- | --- | --- | --- |
| Install the supplied skills | **Skill bundle** — four complete skill packages | [Install skills in your workspace](products/skill-bundle/README.md) | [`skill-bundle-#.#.#.zip`](https://github.com/Code-dot-mil/SkLC/releases) |
| Assess a skill you wrote or received | **Assessment kit** — a standalone Python command-line tool | [Install the kit and assess a local skill](products/assessment-kit/README.md) | [`skill_assessment-#.#.#-py3-none-any.whl`](https://github.com/Code-dot-mil/SkLC/releases) |
| Put the supplied example exchange online | **Prebuilt deployment kit** — a ready-to-host website | [Install the site](products/deployment-kit/prebuilt/docs/install.md), then deploy to [GitLab Pages](products/deployment-kit/prebuilt/docs/deploy-gitlab-pages.md) or [another static host](products/deployment-kit/prebuilt/docs/deploy-static-hosting.md) | [`deployment-kit-prebuilt-#.#.#.zip`](https://github.com/Code-dot-mil/SkLC/releases) |
| Publish an exchange containing your team's skills | **Operator deployment kit** — assessment tooling, website source, and a GitLab pipeline | [Set up and maintain your exchange](products/deployment-kit/operator/docs/README.md) | [`deployment-kit-operator-#.#.#.zip`](https://github.com/Code-dot-mil/SkLC/releases) |

Download the package for your chosen path from [GitHub Releases](https://github.com/Code-dot-mil/SkLC/releases). Follow its installation guide to compare the download's SHA-256 checksum with the value displayed on the release page; matching checksums verify download integrity. The guides also cover required tools, package contents, and how to verify a successful installation or deployment.

## Project documentation

- [Architecture](docs/architecture.md) explains how the products fit together and how skills and reports become a website.
- [CI and releases](CI.md) explains validation, development-preview downloads, and release preparation.
- [Product decisions](docs/decisions.md) records the decisions in effect and their rationale.
- [Contributing](CONTRIBUTING.md) covers source development, tool installation, local checks, and generated files. Start here to make or suggest changes to any portion of the SkLC.
- [Agent instructions](AGENTS.md) describe how agents should work in this repository.

## Security

Review the [assessment scope and limits](products/assessment-kit/README.md#review-scope) and the [governance process](GOVERNANCE.md) when evaluating SkLC. For reporting instructions, see the [security policy](SECURITY.md).

## License and governance

The repository has yet to publish a project-wide license. [Governance](GOVERNANCE.md) explains who reviews skill changes, how assessment evidence is used, and who approves publication.
