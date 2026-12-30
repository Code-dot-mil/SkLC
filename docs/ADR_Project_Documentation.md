# ADR: Documentation Types, Audiences, and the README Seam

Dec 7, 2026

We will organize project documentation into three audience-based types (product, engineering, end user), use the README as the seam between product and engineering, publish practice guidance on the AI4SDLC plays site, and keep release-bound end-user docs with each product.

| Field | Value |
| --- | --- |
| Status | Proposed |
| Deciders | Project team (names TBD) |
| Scope | All repositories in the AI4SDLC open-source-like project |
| Related issues | Relates to #TBD (README restructure), #TBD (plays site publishing) |
| Supersedes | None |

## Context

The repositories our team maintains (AI4SDLC, skills, SkLC, and others) are run like open-source efforts to serve adopters across the DoW through the AI4SDLC plays site. Each repository and product directory/package needs a common README.md entry point for its readers. Other Code-dot-mil teams may adopt this guidance; it is a recommendation for them, not a requirement.

The team already thinks in three kinds of documentation: product, engineering, and end user. What we have not written down is where each kind lives, who it serves, and how the README fits.

Agents read our repositories alongside people. They need explicit and current guidance.

## Motivation

Without a shared model, docs drift, duplicate, and land in the wrong place. Three problems recur in documentation; two are visible in SkLC today:

- **Blurry lines.** This is a common industry pattern rather than one we have observed in SkLC. When documentation types are not kept distinct, "the different kinds of documentation bleed into each other" ([Diátaxis: the map](https://diataxis.fr/map/)). Explanation in particular "tends to be scattered in small parcels in other sections" ([Diátaxis: explanation](https://diataxis.fr/explanation/)), so rationale and background end up inside setup and task guides. Established guidance says those guides should not have to explain concepts and should link to them instead ([Diátaxis: how-to guides](https://diataxis.fr/how-to-guides/); [Fuchsia: documentation types](https://fuchsia.googlesource.com/fuchsia/+/refs/heads/main/docs/contribute/docs/documentation-types.md)).
- **Drift.** Summaries and copies drift from their source, even inside the same repository. After [#116](https://github.com/Code-dot-mil/SkLC/pull/116), two SkLC docs kept describing the old adjudication scope; checksum instructions copied across three product docs had diverged. Agent instruction files face the same risk and tend to grow until they contradict themselves ([Thoughtworks](https://www.thoughtworks.com/en-sg/radar/techniques/agent-instruction-bloat)).
- **Forgotten audiences.** SkLC's [PERSONAS.md](PERSONAS.md) describes five readers; none is a security or compliance reviewer or an agent, and the repository has no SECURITY.md.

Rationale is the easiest part of a decision to lose. SkLC's [decisions.md](decisions.md) records ten accepted decisions but not the reasoning behind them. Whatever home we choose for decisions should capture the why.

## Decision

We split documentation by audience and the main question each one brings.

1. **Product docs answer "what is this and should we use it?"** The product docs cover the problem, scope and non-goals, capabilities, maturity, roadmap, governance, and licensing. The product docs live in the repo and are linked or summarized in the top half of the README.
2. **Engineering docs answer "how is this built, why was it built this way, and how do I change it safely?"** The engineering docs cover architecture, dev setup, build and test commands, conventions, decision records, and the contribution and release processes. The engineering docs live in the same repo as the code they describe.
3. **End-user docs answer "how do I get value from it?"** They cover tutorials, how-to guides, reference, and explanation, and they split by how closely they track a release. Practice guidance, such as how to choose, assess, and govern skills, is published on the AI4SDLC plays site, where adopters already work. Install guides, reference, and other product instructions tied to a release stay in the product repo and ship with it.

Three rules hold it together:

- **The README is the seam.** The top half is product (what, why, who it's for, status). The bottom half points into engineering and out to the plays site. The README is not the default home for content; it summarizes and routes. It can hold unique, concise statements when those statements are not extensive enough to warrant a separate document.
- **Agents are a reader, not a fourth doc type.** AGENTS.md is their entry point. It holds agent-specific instructions that have no better home elsewhere, such as commands, boundaries, and definitions of done. Whenever possible, it links to the same canonical files people use.
- **One source of truth.** Where feasible and practical we should not maintain parallel versions of human and agent instructions. Essential instructions may be directly stated in AGENTS.md when that is determined necessary for correct agent behavior, because agents often do not read linked documents even when told to ([SWE-CC, §4.2](https://arxiv.org/html/2610.06193v1#S4.SS2); an arXiv preprint, not yet peer reviewed). For task-specific detail, say when to read the linked guide and what to apply from it. Keep the full procedure in one maintained source.

Use relative links between files in the same repository so readers stay on the branch they are reviewing. In SkLC downloads, the packager adjusts links to the local paths of included documents. For documents outside the download, it links to the exact Git commit used for the build.

A quick test for placement: if a doc changes when strategy or scope changes, it is product. If it changes when code or process changes, it is engineering.

## Audiences

Each audience has a clear entry point, so nobody has to hunt. The README states these entry points, so every reader starts there and is routed to the right place.

| Audience | Their question | Doc type | Entry point |
| --- | --- | --- | --- |
| Sponsors and leadership | Should we fund or endorse this? | Product | README: Why, Status |
| Evaluators and program offices | Can we adopt this? | Product | README: Scope, Status, License and governance |
| Prospective adopters | Does this fit my team? | Product | README: one-liner, Why, Scope |
| New users | How do I try it fast? | End user | README: Get started |
| Practitioners | How do I use it day to day? | End user | AI4SDLC plays site |
| Contributors | How do I change it safely? | Engineering | CONTRIBUTING.md, ARCHITECTURE.md |
| Maintainers | Why is it built this way? | Engineering | decisions.md and linked ADRs, plus keeping Status honest |
| Security and compliance reviewers | Is it safe and properly governed? | Product and engineering | SECURITY.md, License and governance |
| Agents | How should I carry out a task in this repository, and how do I verify that it's done? | All, mostly engineering | AGENTS.md, linking to canonical files |

Each row shows a representative question, not a complete list. A repository's personas document holds the fuller set; for SkLC, see [PERSONAS.md](PERSONAS.md).

Entry points route each reader to the evidence; they don't answer the question in full. For security and compliance, that means a SECURITY.md covering how to report issues, plus links to governance and validation evidence. Formal security review stays with each organization's own process.

## README structure

Every repository's README follows this skeleton. The `---` line marks the seam: product above, pointers below.

```markdown
# Project Name
One-line what and who it's for.

## Why
The problem, in 2-3 sentences.

## Status
Maturity, current release, and a sentence or two on what's validated, with links to the evidence. Note anything not yet validated.

## Scope
What it does. What it deliberately doesn't.

---

## Get started
Minimal path to running it. Link to full setup.

## Use it
-> Install and reference docs in this repo; practice guidance on the AI4SDLC plays site

## Contribute
-> CONTRIBUTING.md, ARCHITECTURE.md, decisions.md

## Security
-> SECURITY.md

## License and governance
```

What counts as validation depends on the repository: CI tests and skill assessment reports for SkLC, expert or peer review for AI4SDLC plays, and assessment results and pilot use for skill repositories.

## Alternatives considered

We chose audience-based types because each type gets a clear owner and a clear reader. The alternatives below each fail on placement, drift, or ownership.

| Option | What it offers | Why we didn't choose it |
| --- | --- | --- |
| Split by format (Diátaxis only: tutorial, how-to, reference, explanation) | Strong structure for user-facing guides | Doesn't say who owns a doc or where it lives. We use it inside the end-user type instead. |
| Separate human and agent doc sets | Each set tuned to its reader | Two sources of truth drift apart, and agents act on the stale one. |
| Everything in the repo, including end-user guides | Docs-as-code, versioned with releases | Adopters don't live in the repo, and guides read as a feature manual, not part of a practice. |
| Everything on the plays site | One place for all readers | Engineering docs fall out of step with the code they describe. |
| Status quo (no explicit model) | No up-front effort | Blurry lines, duplication, and missed audiences continue. |

## Consequences

### What gets better

- Every reader, human or agent, has one clear entry point.
- Following the DoW CIO's AI4SDLC guidance ([documentation play](https://code.mil/AI4SDLC/plays/documentation-play/), [ADR template](https://code.mil/AI4SDLC/resources/ArchitecturalDecisionRecord/)), decisions have a current index in decisions.md: what was decided, a one-line why, its status, and a link. Significant decisions, especially cross-repository ones, get their own short ADR behind that entry. When a decision changes, a new ADR supersedes the old one rather than editing it, so each decision can be revisited individually with its history intact ([Fowler](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html); [Microsoft](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record)). The index answers which decisions still apply. The play names ADRs as a core Develop-phase artifact. This also follows the established practice of recording decisions with their rationale in [ISO/IEC/IEEE 42010](https://www.iso.org/standard/74393.html) (§6.10), [Tyree and Akerman (IEEE Software, 2005)](https://ieeexplore.ieee.org/document/1407822), and Jansen and Bosch (WICSA 2005).
- Writing things down for agents also helps people. Documentation problems are a recognized barrier for newcomers ([Steinmacher et al., Information and Software Technology, 2015](https://doi.org/10.1016/j.infsof.2014.11.001)), and DORA links documentation quality to team performance ([DORA](https://dora.dev/capabilities/documentation-quality/)). We expect, though we have not measured it, that this reduces reliance on hallway knowledge.

### What gets harder, and how we handle it

- **Practice guidance and product docs can fall out of step.** Plays hold general practice guidance, so they don't gate product releases and their review timelines don't affect them. Release-bound docs stay in each product repo. Plays link to product docs rather than repeating their steps, so a product change rarely requires a play change.
- **The README needs discipline.** Content creeping into the README gets moved to its proper home during review.
- **AGENTS.md can grow into a second doc set.** It holds what agents need for correct behavior, including essential instructions stated directly, so it is pruned and reviewed regularly to keep it lean and consistent with the canonical files it links to.

## Follow-up actions

- [ ] Restructure each repository README to the skeleton above (#TBD)
- [ ] Add/validate CONTRIBUTING.md, ARCHITECTURE.md, and SECURITY.md where missing (#TBD)
- [ ] Draft one-page ADR guidance and template (context, decision, consequences, status), and add a one-line why to each decisions.md entry (#TBD)
- [ ] Review AGENTS.md regularly: prune stale or redundant instructions and keep it consistent with the canonical files it links to (#TBD)
- [ ] Name the deciders and move this ADR to Accepted
