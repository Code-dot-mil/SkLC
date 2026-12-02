# Skill Bundle

The bundle contains these complete skill folders and their supporting files:

- `python-secure-code-review`: secure Python code review.
- `unit-test-generation`: unit test generation.
- `inline-documentation`: inline documentation.
- `code-change-description`: commit messages and pull request descriptions.

To choose a skill and read its assessment, see [Choose and download a SkLC skill](https://github.com/Code-dot-mil/SkLC/blob/main/docs/using-skills.md). These steps require an agent that supports skills and familiarity with running commands. Check the agent's documentation for the installation location.

## Install with the Skills CLI

Install Node.js 22.20.0 or newer with npm, and Git. The commands below use Skills CLI 1.9.0. You also need network access to npm and the GitHub repository. From the workspace where you want to use the skill, list the available skills:

```sh
npx skills@1.9.0 add Code-dot-mil/SkLC --list
```

The list should contain the four bundle skills named above. Install one by its name:

```sh
npx skills@1.9.0 add Code-dot-mil/SkLC --skill python-secure-code-review
```

Replace `python-secure-code-review` with another name from the list to choose a different skill. If npm asks to download the Skills CLI, confirm to continue. Follow the CLI prompts to select your agent and project installation. To select Codex explicitly, append `--agent codex`. Review any existing same-named skill before replacing it. The [Skills CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) describes other agents and installation options.

Start a fresh agent session in that workspace and confirm the installed skill appears in its available-skills list. Try a small task, for example: “Use python-secure-code-review to review the Python changes in this branch.” Review the result before relying on it.

These commands install from the repository's default branch, which can differ from a published release and its assessment evidence. To install from v1.2.0 or a later release with the same bundle directory, replace `Code-dot-mil/SkLC` with `https://github.com/Code-dot-mil/SkLC/tree/<release-tag>/products/skill-bundle` and substitute the exact release tag. For v1.0.0 and v1.1.0, use the [release ZIP](#released-product).

Installation does not download assessment reports or run an assessment. For released contents, read the assessment from the matching release. Assessment evidence applies to the exact contents that were reviewed.

## Released product

Download `skill-bundle-<version>.zip` from [SkLC Releases](https://github.com/Code-dot-mil/SkLC/releases). For v1.0.0 and v1.1.0, download `skill-catalog-1.0.0.zip` or `skill-catalog-1.1.0.zip` and substitute that filename in the commands below. Expand the asset details to see its `sha256:` digest. Run the command for your operating system in the download folder, replacing `<version>` with the downloaded version.

On Linux, use:

```sh
sha256sum "skill-bundle-<version>.zip"
```

On macOS, use:

```sh
shasum -a 256 "skill-bundle-<version>.zip"
```

On Windows (PowerShell), use:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath "skill-bundle-<version>.zip"
```

Compare the 64-character result with GitHub's digest for that asset, ignoring letter case and the `sha256:` prefix. If they differ, download the file again. Once they match, extract the archive into a new folder.

On Linux or macOS, use:

```sh
unzip "skill-bundle-<version>.zip" -d skill-bundle
```

On Windows (PowerShell), use:

```powershell
Expand-Archive -LiteralPath "skill-bundle-<version>.zip" -DestinationPath "skill-bundle"
```

Copy the complete skill folders from `skill-bundle/skills/` to the location your agent uses. For example, some agents load skills from `.agents/skills/` at the top level of the project repository. If you use a project-level location, your team can review and version the installed skills with the project. Keep supporting files with each skill and compare any existing same-named folders before replacing them. Start a fresh agent session and confirm the skills appear in its available-skills list.

To read assessment results, follow the [assessment results guide](https://github.com/Code-dot-mil/SkLC/blob/main/products/skill-bundle-assessments/README.md) and use reports from the same release. The v1.1.0 assessment ZIP is named `skill-catalog-assessments-1.1.0.zip`. The v1.0.0 release has no separate assessment ZIP.

## CI artifact

For a development preview, use the [CI preview guide](https://github.com/Code-dot-mil/SkLC/blob/main/CI.md#preview-downloads) to find `skill-bundle.zip` from the selected run. Extract it into a new folder, then follow the folder-copy and discovery steps under [Released product](#released-product). Use the matching `skill-bundle-assessments.zip` from the same run to read the preview's assessment summaries.
