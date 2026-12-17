# How SkLC validates changes

SkLC uses GitHub Actions to run continuous integration (CI) checks and build previews for reviewers.

## GitHub validation

The [CI workflow](.github/workflows/ci.yml) runs when a pull request (PR) is opened, reopened, or updated with new commits, and on pushes to `main`. PRs can target any branch. CI checks out the commit at the PR head for that run. Product builds are attempted regardless of which files changed. The website build uses matching assessment reports committed with the skills.

CI runs code and configuration checks alongside the job that prepares the catalog data. The site preview needs both to pass.

```mermaid
flowchart LR
    revision["Proposed or accepted revision"] --> checks["Code, site, Markdown, and workflow checks"]
    revision --> exchange["Static site exchange data"]
    revision --> bundle["Skill bundle"]
    checks -- pass --> site["Static site artifact"]
    exchange -- supplies data --> site
    exchange -- uploads --> previews["Operator kit, assessment reports, and wheel"]
```

### What runs in CI

| Job names in GitHub | What they do |
| --- | --- |
| **Python lint**, **Python test** | Run Ruff for code diagnostics and pytest for behavior tests. |
| **Site** checks | Run TypeScript and Astro checks, ESLint, and the site tests. |
| **Markdown** checks | Check Markdown structure and formatting. |
| **Workflow lint** | Checks GitHub workflow configuration and embedded shell scripts. |
| **GitLab scripts** | Checks shell scripts in the shipped GitLab templates. |
| **Static site exchange data** | Verifies skill assessments and safety recommendations, prepares catalog data, and uploads the Operator kit, assessment reports, and assessment wheel. |
| **Static site artifact** | Builds and uploads the Prebuilt site. |
| **Skill bundle** | Packages and uploads the standalone skill bundle ZIP. |

The GitLab scripts job checks the templates in the layout customers receive. Validating a full GitLab pipeline requires GitLab’s CI Lint API in a consuming project. See [local lint checks](docs/linting.md) for details and [Contributing](CONTRIBUTING.md#local-checks) for commands to run before submitting changes.

The **Static site exchange data** job generates the catalog from committed scanner and adjudication reports without rerunning assessments. It verifies that the model-assisted scan succeeded, the evidence matches the exact skill contents, and the adjudication covers the scan findings. Missing, invalid, or stale evidence blocks catalog generation. For what each report covers, see the [Assessment Kit’s review scope](products/assessment-kit/README.md#review-scope).

After validating those reports, the job checks whether each bundled skill received a **Safe to use** (`SAFE`) recommendation. CI requires that recommendation for every bundled skill before it produces the Prebuilt site (`static-site`), Operator kit ZIP, assessment reports ZIP, or assessment wheel. The standalone `skill-bundle.zip` preview builds in a separate job and can be available even when this check fails. Coverage warnings are advisory. The [release gate](docs/releasing.md#prepare-a-draft) requires a **Safe to use** recommendation for every bundled skill before packaging any release download, including the versioned skill bundle.

### Investigating a failed run

Open the PR's **Checks** tab or select the commit's run on the [CI Actions page](https://github.com/Code-dot-mil/SkLC/actions/workflows/ci.yml). For a test or lint failure, open the failed job and read the log for the failed step.

For an assessment failure, open **Static site exchange data** and inspect the failed step.

- **Generate preview exchange data** reports the affected skill when its assessment is missing, invalid, or outdated. Refresh its reports using the [skill assessment steps](GOVERNANCE.md#to-add-or-update-skills).
- **Require Safe to use determinations for every catalog skill** lists the skills that lack a **Safe to use** recommendation or reports that the catalog is empty. For a listed skill, read its committed adjudication report to see the findings and recommendation.

## Previewing artifacts from CI

The **Artifacts** section of a [CI run](https://github.com/Code-dot-mil/SkLC/actions/workflows/ci.yml) lists the preview downloads built for that commit. Published downloads come from the [release workflow](docs/releasing.md), which builds versioned files from a tagged commit. Before tagging, maintainers verify that the exact commit passed CI on a push to `main`, including the **Safe to use** check.
