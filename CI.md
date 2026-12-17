# How SkLC validates changes and prepares releases

SkLC uses GitHub Actions to run continuous integration (CI) checks, build previews for reviewers, and prepare draft releases for maintainers.

## When CI and Release run

| Workflow | When it starts | What it produces |
| --- | --- | --- |
| **CI** | A pull request (PR) is opened, reopened, or updated with new commits, or commits are pushed to `main`. | Check results and preview downloads. |
| **Release** | A maintainer pushes a version tag such as `v1.2.3`. | A draft release with versioned downloads. A maintainer verifies and publishes it. |

To install a released product, start with the [product guides](README.md#choose-a-starting-point). To host an exchange, follow the [Prebuilt deployment guide](products/deployment-kit/prebuilt/docs/deploy-gitlab-pages.md) or the [Operator guide](products/deployment-kit/operator/docs/README.md).

## GitHub validation

The [CI workflow](.github/workflows/ci.yml) runs for every PR, including one targeting another development branch, and for pushes to `main`. For a PR, it uses the latest commit on the proposing branch, also called the **PR head**. Product builds are attempted regardless of which files changed. The website build uses matching assessment reports committed with the skills.

The work has three parts: evaluate the code and configuration, verify assessment reports matching the selected skills, and build downloadable products. Some parts run in parallel:

```mermaid
flowchart LR
    revision["Proposed or accepted revision"] --> checks["Evaluate code, tests, docs, and configuration"]
    revision --> evidence["Verify committed skill assessment reports"]
    evidence --> generate["Prepare website data and skill downloads"]
    checks --> build["Build and package the website"]
    generate --> build
    revision --> bundle["Package the skill bundle separately"]
```

### What the checks evaluate

Tests exercise program behavior and compare the results with expectations. **Linting** inspects files for programming mistakes or violations of documented rules without running the application through a user task. Formatting checks look for inconsistent file layout. These activities complement human review.

| Area | What is evaluated | Tool names shown in jobs and logs |
| --- | --- | --- |
| Python programs | Code rules and automated behavior tests. | Ruff inspects code; pytest runs tests. |
| Website | Code rules, consistency between declared data types and their use, page diagnostics, and behavior tests. | TypeScript, ESLint, Astro, and the site test commands. Astro is the framework used to build the website. |
| Documentation | Markdown structure and formatting. | Markdownlint checks bundled `SKILL.md` files. Prettier skips those files to preserve their assessed contents. |
| Automation configuration | GitHub workflow rules and shell commands; scripts in the supplied GitLab deployment templates. | actionlint, ShellCheck, and GitLab script checks. Shell commands are instructions executed by the job's command interpreter. |

The GitLab script checks inspect the templates in the arrangement customers receive. They do not submit them to GitLab's validation service or prove that a customer's project can start a pipeline. A **pipeline** is GitLab's term for an automated run of jobs. See [local lint checks](docs/linting.md) for exact commands and limitations, and [Contributing](CONTRIBUTING.md#local-checks) to run checks before submitting changes.

### Why the website needs assessment reports

When adding or changing a bundled skill, the contributor runs the assessment kit and commits both reports with the skill. The kit produces a SkillSpector scan report and a second report called **adjudication**, which records the model's review of the scanner findings. When CI generates the catalog, it reads the committed reports without rerunning the assessment. It verifies that the assessment matches the exact contents of the skill folder, the model-assisted scan succeeded, and the adjudication covers the findings in that scan. Missing, invalid, or outdated reports stop catalog generation. See the [assessment guide](products/assessment-kit/README.md#review-scope) for the scope of the review.

Python writes the catalog data and downloads to `products/deployment-kit/operator/.exchange/generated/`, where the Node.js site build reads them. The site preview also requires all code and configuration checks to pass.

### Catalog safety gate

On pull requests and pushes to `main`, CI requires a **Safe to use** (`SAFE`) recommendation for every bundled skill before it produces the Prebuilt site (`static-site`), Operator kit ZIP, assessment reports ZIP, or assessment wheel. The standalone `skill-bundle.zip` preview builds in a separate job and can be available even when this check fails.

For a release, every bundled skill must have a **Safe to use** recommendation before the workflow packages any downloads, including the versioned skill bundle. Coverage warnings are advisory. Teams hosting their own Operator exchange can display skills with an unfavorable recommendation.

### Find a result and decide what to do

Open the PR's **Checks** tab or select the commit's run on the [CI Actions page](https://github.com/Code-dot-mil/SkLC/actions/workflows/ci.yml). For a test or lint failure, open the failed job and read the log for the failed step.

For an assessment failure, open **Static site exchange data** and inspect the failed step.

- **Generate preview exchange data** reports the affected skill when its assessment is missing, invalid, or outdated. Run the assessment kit on the current skill folder and commit the resulting reports.
- **Require Safe to use determinations for every catalog skill** lists the skills that lack a **Safe to use** recommendation or reports that the catalog is empty. For a listed skill, read its committed adjudication report to see the findings and recommendation.

A successful run means the configured work succeeded for that revision. Reviewers still need to judge whether the change meets its purpose, interpret skill findings, and inspect relevant preview downloads.

## Preview downloads

Open the [CI run](https://github.com/Code-dot-mil/SkLC/actions/workflows/ci.yml) for the commit you want to review. Under **Artifacts**, choose a preview from the table. For a published version, download the corresponding file from [SkLC releases](https://github.com/Code-dot-mil/SkLC/releases).

| CI preview | Release filename | What to do with it |
| --- | --- | --- |
| `static-site` | `deployment-kit-prebuilt-<version>.zip` | Extract the ZIP and follow the included deployment guide to host `public/`. Keep the hidden `.gitlab-ci.yml` when deploying to GitLab Pages. |
| `skill-bundle.zip` | `skill-bundle-<version>.zip` | Follow the included README to install a skill from `skills/`. |
| `skill-bundle-assessments.zip` | `skill-bundle-assessments-<version>.zip` | Open `<skill-name>/summary.md` to read the findings. The two JSON reports are in the same folder. |
| `skill_assessment-*.whl` | `skill_assessment-<version>-py3-none-any.whl` | Follow the [assessment kit installation guide](products/assessment-kit/README.md#installation) to install the CLI. Install SkillSpector separately to run scans. |
| `deployment-kit-operator-*.zip` | `deployment-kit-operator-<version>.zip` | Extract the kit and follow its README to build and maintain your own exchange. |

Each preview uses files from the selected commit. Which downloads are available depends on which jobs succeeded. See the [catalog safety gate](#catalog-safety-gate) for the assessment requirements.

## Pull request assessment review

When you add or change a bundled skill, include its assessment reports in the same pull request.

1. Run the [assessment kit](products/assessment-kit/README.md#assess) on the complete skill folder using an approved model provider.
2. Read the [assessment summary](products/assessment-kit/README.md#summarize) for confirmed problems, unresolved findings, and limits on what the assessment covered.
3. Commit `skillspector.json` and `adjudication.json` under `products/skill-bundle-assessments/<skill-name>/` with the skill files.

When you remove a skill, remove its report pair in the same pull request.

## Releases

The release maintainer agrees on the version and notes and authorizes the tag push and publication. One approval can cover both. Run the commands below from the repository root using Git, Python 3.12, uv, and the GitHub CLI (`gh`). See [development setup](CONTRIBUTING.md#first-time-setup).

### Choose the candidate and version

1. Choose a plain `X.Y.Z` version, such as `1.2.3`. Set that version in `products/assessment-kit/pyproject.toml` and commit one nonempty `## <version>` section in `RELEASE_NOTES.md`. That section becomes the release description.
2. On GitHub, select the commit to release from `main` history and copy its full 40-character SHA. Start from a clean checkout of that commit.
3. For verification, set `GH_TOKEN` or `GITHUB_TOKEN` to a credential that can read repository contents, draft releases, and Actions runs. The checks use `GH_TOKEN` first.

Use the version without `v` for `<version>` and the SHA copied from GitHub for `<expected-commit-sha>`.

### Check readiness

```sh
uv run --group release python -m sklc_maintainer.release check-ready --version <version> --expected-commit <expected-commit-sha>
```

The check verifies the checkout and notes, confirms the version is unused, and requires a successful CI run triggered by a push to `main` for that exact commit. On success, open the returned `ci_url` to inspect the [preview downloads](#preview-downloads). Use the returned `candidate_sha` for the tag. If the candidate changes, repeat the check with its new SHA.

### Prepare a draft

After readiness passes and the maintainer authorizes the tag push, tag the verified commit and push that tag.

```sh
git tag v<version> <candidate-sha>
git push origin refs/tags/v<version>
```

Open the [Release workflow](https://github.com/Code-dot-mil/SkLC/actions/workflows/release.yml) for the tag and wait for **Build draft release** to succeed. The job checks the tagged revision, verifies the site version and [catalog safety gate](#catalog-safety-gate), then creates the draft and uploads the release files. If the tag already exists or preparation fails, inspect that run and any existing draft before deciding how to recover.

### Check and publish the draft

From the same clean checkout, verify the draft using the original version and commit SHA.

```sh
uv run --group release python -m sklc_maintainer.release check-draft --version <version> --expected-commit <expected-commit-sha>
```

The check verifies the tag, committed notes, draft status, and successful release run. It also verifies that every expected release file was uploaded and has a GitHub SHA-256 digest. Open the returned `release_url` to review the draft. The result also includes the workflow URL and the digest for each file.

Once the check passes and the maintainer authorizes publication, publish the verified draft with a credential that has repository write access. If you set a read-only token for verification, replace it or unset the token variables to use your write-enabled GitHub CLI login.

```sh
gh release edit v<version> --repo Code-dot-mil/SkLC --draft=false
```

The published release uses the same tag and files. When downloading a product, compare its SHA-256 digest with the one on the release page before extracting or installing it. For agent-assisted releases, use the [release-process skill](.agents/skills/sklc-release-process/SKILL.md).

## Administrator and maintainer reference

### Runners and runtime versions

CI and Release use GitHub-hosted Ubuntu runners and Node.js `>=22.23.4 <23` for site jobs. Operator builds default to `node:22.23.4`. A custom `NODE_IMAGE` must provide Node.js 22.23.4 or later and npm.

The [release job](.github/workflows/release.yml) has a 30-minute timeout and processes one run per tag at a time. It stages files under `RUNNER_TEMP` and supplies the release credential when it creates the draft and uploads the assets.

### Local packaging

After [development setup](CONTRIBUTING.md#first-time-setup), run this command from the repository root to package the committed skills into `release/skill-bundle.zip`.

```sh
PYTHONPATH=maintainer/src python -m sklc_maintainer.packaging bundle --output release/skill-bundle.zip
```

The packaging tool also supports `assessments`, `operator`, and `prebuilt`. Use each subcommand's `--help` for its inputs. See [product boundaries](docs/product-boundaries.md) for what belongs in each download.

### Dependency vulnerability management

Keep Dependabot alerts and security updates enabled. The maintainer responsible for dependency alerts reviews high and critical alerts in GitHub Security as they arrive, reviews the remaining alerts weekly, and escalates unresolved alerts to a repository administrator.

Dependabot checks the root Python project and the Operator site's npm dependencies every Monday. It groups minor and patch version updates by ecosystem and opens separate PRs for major updates. See the [Dependabot configuration](.github/dependabot.yml).
