---
name: sklc-release-process
description: Use when asked whether SkLC is ready for a release, to prepare a release, create a draft, or publish. Read before release checks or a general project review. Implementing or reviewing release tooling alone does not authorize a release.
---

# SkLC release process

Read [Releasing SkLC](../../../docs/releasing.md) and the [release workflow](../../../.github/workflows/release.yml) for the commands and checks. Confirm the remote is `Code-dot-mil/SkLC` and preserve unrelated work.

## Check readiness

Compare the candidate with the previous release and recommend a SemVer version based on consumer impact. Agree on the version and notes with the maintainer. Run the runbook's readiness gate with the SHA selected from GitHub. Rely on the gate's result. If it fails, report the blocker and resolve it before tagging. Do not run assessments or alter tracked assessment evidence to make a release pass.

Review relevant Dependabot alerts and discuss their release impact with the maintainer. If alerts cannot be read, report that limitation. Use the relevant product previews from the verified CI run and follow their shipped guides. Keep checks proportional to the request.

Report the readiness result, candidate SHA, and CI run URL. A readiness-only request ends here.

## Prepare the draft

Explain that draft preparation pushes a public version tag and starts the release workflow. Obtain authorization for the tag push unless the request already covers it. Follow the repository's PR and branch protection rules. Use only the tag workflow to create the draft and upload assets.

If a tag or draft exists, inspect it and continue at the appropriate stage. Do not move a tag or replace assets to bypass a failure. For a draft-only request, report the draft URL and stop.

## Publish the existing draft

Verify the draft using the runbook's draft gate. Report and resolve any failure before publishing. Get publication authorization unless the request already covers it. A request to publish a new release can authorize both the tag push and publication. Complete the draft gate before publishing the existing draft.

Report publication and any deployment results. On failure, describe the blocker and agree on recovery before moving tags or replacing a published release.

Validate changes to the release script through actual release use. Do not add automated tests for it or create throwaway releases as tests.
