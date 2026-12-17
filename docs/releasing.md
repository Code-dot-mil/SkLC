# Releasing SkLC

The release maintainer agrees on the version and notes and authorizes the tag push and publication. One approval can cover both. Run the commands below from the repository root using Git, Python 3.12, uv, and the GitHub CLI (`gh`). See [development setup](../CONTRIBUTING.md#first-time-setup).

## Choose the candidate and version

1. Choose a plain `X.Y.Z` version, such as `1.2.3`. Set that version in `products/assessment-kit/pyproject.toml` and commit one nonempty `## <version>` section in `RELEASE_NOTES.md`. That section becomes the release description.
2. On GitHub, select the commit to release from `main` history and copy its full 40-character SHA. Start from a clean checkout of that commit.
3. For verification, set `GH_TOKEN` or `GITHUB_TOKEN` to a credential that can read repository contents, draft releases, and Actions runs. The checks use `GH_TOKEN` first.

Use the version without `v` for `<version>` and the SHA copied from GitHub for `<expected-commit-sha>`.

## Check readiness

```sh
uv run --group release python -m sklc_maintainer.release check-ready --version <version> --expected-commit <expected-commit-sha>
```

The check verifies the checkout and notes, confirms the version is unused, and requires a successful CI run triggered by a push to `main` for that exact commit. On success, open the returned `ci_url` to inspect the [CI previews](../CI.md#previewing-artifacts-from-ci). Use the returned `candidate_sha` for the tag. If the candidate changes, repeat the check with its new SHA.

## Prepare a draft

After readiness passes and the maintainer authorizes the tag push, tag the verified commit and push that tag.

```sh
git tag v<version> <candidate-sha>
git push origin refs/tags/v<version>
```

Open the [Release workflow](https://github.com/Code-dot-mil/SkLC/actions/workflows/release.yml) for the tag and wait for **Build draft release** to succeed. The job checks the tagged revision and site version, then applies the catalog safety gate before packaging any release downloads. Every bundled skill must have a **Safe to use** (`SAFE`) recommendation backed by current evidence, including for the versioned skill bundle. Coverage warnings are advisory. After the gate passes and packaging succeeds, the job creates the draft and uploads the release files. The tag workflow owns draft creation and asset uploads. If the tag already exists or preparation fails, inspect the workflow run and any existing draft before continuing from the appropriate stage.

## Check and publish the draft

From the same clean checkout, verify the draft using the original version and commit SHA.

```sh
uv run --group release python -m sklc_maintainer.release check-draft --version <version> --expected-commit <expected-commit-sha>
```

The check verifies the tag, committed notes, draft status, and successful release run. It also verifies that every expected release file was uploaded and has a GitHub SHA-256 digest. Open the returned `release_url` to review the draft. The result also includes the workflow URL and the digest for each file.

Once the check passes and the maintainer authorizes publication, publish the verified draft with a credential that has repository write access. If you set a read-only token for verification, replace it or unset the token variables to use your write-enabled GitHub CLI login.

```sh
gh release edit v<version> --repo Code-dot-mil/SkLC --draft=false
```

After publication, confirm the commit, version, notes, prerelease status, and five assets. The published release uses the same tag and files. When downloading a product, compare its SHA-256 digest with the one on the release page before extracting or installing it. For agent-assisted releases, use the [release-process skill](../.agents/skills/sklc-release-process/SKILL.md).

## Release assets

Each release contains five downloads for the same version.

- `deployment-kit-prebuilt-<version>.zip`
- `deployment-kit-operator-<version>.zip`
- `skill-bundle-<version>.zip`
- `skill-bundle-assessments-<version>.zip`
- `skill_assessment-<version>-py3-none-any.whl`

## Release workflow runtime

The [release job](../.github/workflows/release.yml) has a 30-minute timeout and processes one run per tag at a time. It stages files under `RUNNER_TEMP` and supplies the release credential when it creates the draft and uploads the assets.
