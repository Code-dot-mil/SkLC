# Skill Bundle

This download contains four complete skill folders.

- `python-secure-code-review`: secure Python code review.
- `unit-test-generation`: unit test generation.
- `inline-documentation`: inline documentation.
- `code-change-description`: commit messages and pull request descriptions.

New to skills? Read [Using a skill](https://github.com/Code-dot-mil/SkLC/blob/main/docs/using-skills.md) and [What is an AI Agent](https://code.mil/AI4SDLC/plays/ai-autonomy_continuum_play/#22-what-is-an-ai-agent) before following the installation steps below.

## Released product

Download `skill-bundle-<version>.zip` from [SkLC Releases](https://github.com/Code-dot-mil/SkLC/releases).

### Verify the download

Before opening or installing the file, compare its SHA-256 checksum with the digest GitHub shows next to that exact filename under **Assets** on the release page.

Open a terminal in the folder containing the download. Replace `<filename>` with the full name of the downloaded file, including its extension, and run the command for your system.

On Linux, run this command.

```sh
sha256sum -- "<filename>"
```

On macOS, run this command.

```sh
shasum -a 256 -- "<filename>"
```

In Windows PowerShell, run this command.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath "<filename>"
```

Compare the 64 hexadecimal characters in the output (the **Hash** column in PowerShell) with GitHub's digest. Ignore letter case and the `sha256:` prefix on GitHub. If the values match, continue. If they differ, download the same asset again and repeat the check. If they still differ, stop and report the mismatch to the project maintainers.

### Install the skills

Use an agent application that supports skills. Check its installation instructions for the workspace skill directory. For example, an application that discovers workspace skills in `.agents/skills/` expects that directory at the root of your workspace.

After verifying the download, extract it into a new folder. Run the following command from the download directory and replace `<version>` with the version in the ZIP filename.

```sh
unzip "skill-bundle-<version>.zip" -d skill-bundle
```

Copy each skill folder you want from `skill-bundle/skills/` into your application's workspace skill directory. Keep `SKILL.md` and all supporting files together. For example, an application that uses `.agents/skills/` should find the code change description instructions at `.agents/skills/code-change-description/SKILL.md`. Compare any existing folder with the same name before replacing it.

Start a new agent session in the workspace and confirm the copied skills appear in the application's available-skills list.

### Read each skill's assessment

Download `skill-bundle-assessments-<version>.zip` from the same SkLC release as your skill bundle. [Verify the assessments ZIP](#verify-the-download) against its own release digest, then extract it into a separate folder. Open `<skill-name>/summary.md` in the extracted folder to read the findings and review limitations for that skill. The assessments archive's `README.md` explains how to interpret the summary and its accompanying reports. You can read them without installing the assessment kit.
