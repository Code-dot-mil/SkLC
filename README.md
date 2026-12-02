# SkLC

> **RC · Release candidate.** Available for sponsor evaluation and feedback. Wait for release approval before using SkLC or the bundled skills in production.

The Skill Lifecycle (SkLC) project provides tools to assess **agent skills**, investigate potential problems, and share skills alongside their assessment evidence.

An **AI agent** is an AI application that can carry out tasks using instructions and tools. A **skill** gives an agent reusable instructions for a particular task. For example, a team could write a skill to help an agent check a document against a checklist, so people do not have to explain the same process each time.

The **Skill Exchange** is a website where people can browse skills, read their instructions and assessment results, and download them for use with a compatible agent.

Start with [Choose and download a SkLC skill](docs/using-skills.md) to browse an exchange, read a skill’s assessment, or install its package.

## The skill lifecycle

During validation, the assessment kit produces evidence for reviewers. At release, teams can share skills and that evidence through the exchange. For guidance on how teams use agents and review their work, see the [AI4SDLC playbook](https://code-dot-mil.github.io/AI4SDLC/).

## Choose a starting point

You can install skills, run assessments, or host an exchange independently. Start with the task you want to accomplish.

| Your goal | What to use | Guide |
| --- | --- | --- |
| Install the supplied skills | **Skill bundle** — complete skill packages | [Install skills for your agent](products/skill-bundle/README.md) |
| Assess a skill you wrote or received | **Assessment kit** — a standalone Python command-line tool | [Install the kit and assess a local skill](products/assessment-kit/README.md) |
| Put the supplied example exchange online | **Prebuilt deployment kit** — a ready-to-host website | [Install the site](products/deployment-kit/prebuilt/docs/install.md), then deploy to [GitLab Pages](products/deployment-kit/prebuilt/docs/deploy-gitlab-pages.md) or [another static host](products/deployment-kit/prebuilt/docs/deploy-static-hosting.md) |
| Publish an exchange containing your team's skills | **Operator deployment kit** — assessment tooling, website source, and a GitLab pipeline | [Set up and maintain your exchange](products/deployment-kit/operator/docs/README.md) |

Download the package for your chosen path from [GitHub Releases](https://github.com/Code-dot-mil/SkLC/releases). Follow its installation guide to compare the download's SHA-256 checksum with the value displayed on the release page; matching checksums verify download integrity. The guides also cover required tools, package contents, and how to verify a successful installation or deployment.

See [Architecture](docs/architecture.md) for how the downloads fit together.

## Using the skill bundle

The [bundle installation guide](products/skill-bundle/README.md) lists the supplied skills and explains how to install them in a compatible agent. For a quick start with Node.js 22.20.0 or newer, npm, and Git, run this from the workspace where you want to use the skill:

```sh
npx skills@1.9.0 add Code-dot-mil/SkLC --skill python-secure-code-review
```

This command installs from the default branch. The guide covers [choosing a release or installing from ZIP](products/skill-bundle/README.md#released-product). You can use the installed skill without setting up an exchange or assessment tools.

## Using the assessment kit

The assessment kit helps an author investigate potential problems before using or sharing a skill. It runs the external **SkillSpector** scanner and, by default, asks a configured model to review the findings in context. SkillSpector produces its findings first. The kit then asks the model to review each finding and explain whether it looks like a real issue, a false positive, or something that still needs investigation. This step is called **adjudication**. Skill contents are sent to the configured model provider.

The kit produces a scanner report and an adjudication report. Its `summarize` command turns that pair into a readable account of confirmed problems to address, findings that still need investigation, alerts dismissed after contextual review (judged to be false positives), and review limitations. After revising a skill, assess it again to check the new content. See the [assessment guide](products/assessment-kit/README.md) for prerequisites, commands, and result interpretation.

An assessment is evidence for a human decision, not a safety certificate. The kit passes the whole skill folder to SkillSpector. The scanner report shows what it covered. Adjudication starts with `SKILL.md`, scanner evidence, and a list of skill files. The model can request supporting files relevant to the findings. Direct review of supporting files is limited to those it requests. A successful command can still report problems or incomplete coverage. Read the [review scope](products/assessment-kit/README.md#review-scope) before relying on a judgment.

## Share skills through an exchange

An exchange lets visitors browse skill descriptions, read instructions and assessment results, and download skill packages and reports.

Choose **Prebuilt** to host the supplied example exchange without building the site. Choose **Operator** to maintain your own catalog, select any supplied skills you want to include, and run the assessment, build, and publication pipeline. Operator setup requires GitLab runners, an assessment container image, and access to a configured model provider. The [Operator guide](products/deployment-kit/operator/docs/README.md) walks through those requirements and ongoing updates.

```mermaid
flowchart LR
  add["Add existing skill packages"] --> assess["Run assessments"]
  assess --> review["Review results"]
  review --> publish["Share skills and evidence on the Skill Exchange"]
```

[Governance](GOVERNANCE.md) describes human review and approval responsibilities.

## Explore the project or contribute

- [Contributing](CONTRIBUTING.md) covers source development, tool installation, local checks, and generated files.
- [CI and releases](CI.md) explains validation, development-preview downloads, and release preparation.
- [Product decisions](docs/decisions.md) records accepted requirements and the parallel lifecycle-guidance direction.
