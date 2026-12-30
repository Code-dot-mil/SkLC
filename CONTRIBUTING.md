# Contributing to SkLC

- **Add or change a bundled skill.** If you’re working in `products/skill-bundle/`, follow the [skill review and approval process](GOVERNANCE.md#to-add-or-update-skills).
- **Change the SkLC platform.** For changes to the exchange, CI, deployment tools, or project documentation, see the [development scope](#development-scope) below and follow the [coding standards](CODING_STANDARDS.md).

For product ownership, source layout, composition, CI, and test boundaries, apply the normative [product-boundary contract](docs/product-boundaries.md) when planning, implementing, and reviewing contributions.

## Development Scope

Exchange-site developers maintain:

- Python runtime under `products/deployment-kit/operator/src/skill_exchange/` and maintainer tooling under `maintainer/`.
- The Astro site under `products/deployment-kit/operator/site/`.
- GitHub Actions workflows under `.github/workflows/`.
- Product-owned configuration and customer CI.
- Developer and operator documentation.
- Tests for validation, generated data, CI behavior, site behavior, and security-sensitive rendering.

## First-Time Setup

Install these development tools to run the full set of local checks. Make sure your shell can find them on `PATH`.

- [Python](https://www.python.org/downloads/), latest 3.12 patch.
- [Node.js](https://nodejs.org/en/download), latest 22.x patch (at least 22.23.4).
- npm, included with Node.js.
- [uv](https://docs.astral.sh/uv/getting-started/installation/).
- [just](https://just.systems/man/en/installation.html).

See the [setup appendix](#appendix) for runtime compatibility details.

From the repository root, install the project dependencies. The uv command also installs the GitHub and GitLab workflow lint tools.

```sh
uv sync --python 3.12 --extra test --group lint
npm ci
npm ci --prefix products/deployment-kit/operator/site
```

## Local Checks

Run these commands from the repository root.

| Command | What it runs |
| --- | --- |
| `just lint` | Checks Python, site code, Markdown, and workflow files. |
| `just test` | Runs the Python and site tests. |
| `just generate` | Creates the catalog data and download files for the site. |
| `just build` | Generates the catalog data and builds the static site. |
| `just ci-local` | Runs lint, tests, and the site build in one command. Use it before pushing changes that affect several parts of the project. |

## Prepare the site for local development

Run `just generate` from the repository root before starting the site’s development server or building with npm. `just build` already runs this step. You can run lint and tests without generating site data.

Generation uses the assessment evidence in `products/skill-bundle-assessments/`. For each skill, that means the scanner report (`skillspector.json`) and the review of its findings (`adjudication.json`). You can generate the site from current reports without installing the scanner or configuring credentials. If any reports are missing or no longer match the skills, refresh them using the [skill assessment steps](GOVERNANCE.md#to-add-or-update-skills).

For different input folders, see [Run locally in the Operator guide](products/deployment-kit/operator/docs/README.md#run-locally). For how the reports and skill files become a website, see [How skills become an exchange](docs/architecture.md#how-skills-become-an-exchange).

## Python checks

To check Python changes on their own:

```sh
uv run --extra test ruff check maintainer products
uv run --extra test pytest
```

## Site checks

To check site changes on their own:

```sh
npm --prefix products/deployment-kit/operator/site run lint
npm --prefix products/deployment-kit/operator/site run lint:code
npm --prefix products/deployment-kit/operator/site run typecheck:astro
npm --prefix products/deployment-kit/operator/site run test
```

To build the site directly with npm, generate the catalog data first:

```sh
just generate
npm --prefix products/deployment-kit/operator/site run build
```

You can reuse the generated data for later builds. Run `just generate` again when the skills, assessment reports, or generator change.

## Local packaging

After [development setup](#first-time-setup), run this command from the repository root to package the committed skills into `release/skill-bundle.zip`.

```sh
PYTHONPATH=maintainer/src python -m sklc_maintainer.packaging bundle --output release/skill-bundle.zip
```

The packaging tool also supports `assessments`, `wheel`, `operator`, and `prebuilt`. Use each subcommand's `--help` for its inputs. The [wheel command](products/assessment-kit/README.md#development) prepares the README for distribution before running `uv build`. See [product boundaries](docs/product-boundaries.md) for what belongs in each download.

## CI Changes

Maintainers use GitHub Actions to check SkLC changes and build releases. Keep those workflows self-contained under `.github/workflows/`.

Customers run deployment workflows in the GitLab or GitHub repositories that host their exchanges. The kits currently include GitLab templates under `products/deployment-kit/`. The [Code-dot-mil/skills preview](https://github.com/Code-dot-mil/skills/blob/main/.github/workflows/pages.yml) uses GitHub Actions, and [PR 143](https://github.com/Code-dot-mil/SkLC/pull/143) adds a GitHub Pages workflow to the Operator kit.

When changing CI:

- Use GitHub-hosted runners for SkLC maintainer workflows.
- Keep customer deployment image registry, repository, tag, and full-image override variables configurable.
- Use generic CI variable names for deployment settings. Keep organization-specific URLs in variable values.
- Keep Python and site checks on pull requests and pushes to `main`. Catalog and site builds must not run assessments.
- Follow the [dependency vulnerability management policy](SECURITY.md#dependency-vulnerability-management) for Dependabot alerts.
- Validate changed workflow YAML and run the relevant [local lint checks](docs/linting.md) before pushing.

## Generated Files

Do not hand-edit generated exchange data under `products/deployment-kit/operator/.exchange/generated/`. Current reports under `products/skill-bundle-assessments/` are durable generated evidence. Derived site data such as `index.json`, `assessments/`, and `zips/` should be regenerated locally or by CI and not committed.

Do not commit local caches or build output such as `products/deployment-kit/operator/site/dist/`, `products/deployment-kit/operator/site/.astro/`, `products/deployment-kit/operator/site/node_modules/`, `.pytest_cache/`, or `.venv/`.

## Documentation

Documentation should not expose local machine paths, local workspace state, secrets, or personal tokens.

Use generic environment variable names and describe environment-specific defaults as configurable. The repository is expected to move between networks.

## Merge Expectations

Keep changes focused and reviewable. A typical platform change should include:

- The implementation change.
- Tests or validation coverage for changed behavior.
- Documentation updates when operators or developers need to know about the change.
- A conventional commit message.

Before pushing, run the relevant local checks. For CI or release changes, run the [full local lint, test, and build checks](#local-checks).

## Appendix

### Runtime versions

Use the latest patch of Python 3.12 and Node.js 22 to match the versions used by maintainer CI.

- **Python.** The SkLC packages require Python 3.12 or later.
- **Node.js.** Astro requires Node.js 22.23.4 or later. If you already have Node.js 22, check that it’s at least 22.23.4.

These are minimum versions. SkLC CI currently checks Python 3.12 and Node.js 22, so compatibility with newer version lines is still unverified.

If you run assessments in the Operator kit’s assessment image, it comes with Python 3.12. The SkillSpector version in that image supports Python 3.12 through 3.14. [SkillSpector requirements](https://github.com/NVIDIA/SkillSpector/blob/69dcdfb74487d361ba4c811d088cfdea2ff3a9dc/pyproject.toml#L11)
