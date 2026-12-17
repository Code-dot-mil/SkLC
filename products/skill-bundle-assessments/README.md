# Read the bundle's assessment results

This download contains assessment reports and ready-to-read summaries for the supplied skills. Use it to understand confirmed problems, findings that still need investigation, false positives, and review limitations before deciding how to use a skill.

It contains evidence, not the skill packages themselves. Obtain the matching `skill-bundle-<version>.zip` if you also want to install the skills. Choose both downloads from the same release.

## Download the assessment results

Download `skill-bundle-assessments-<version>.zip` from [SkLC releases](https://github.com/Code-dot-mil/SkLC/releases). If you also downloaded the skill bundle, verify each ZIP against its own digest.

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

### Extract the assessment results

After the checksum comparison succeeds, extract the archive, replacing `<version>`:

```sh
unzip 'skill-bundle-assessments-<version>.zip' -d bundle-assessments
```

## Find the report pair

Each skill has its own directory:

```text
<skill-name>/
  skillspector.json
  adjudication.json
  summary.md
```

`skillspector.json` contains the scanner's findings and execution/coverage information. `adjudication.json` reviews those findings in context and records the review's status, scope, judgments, limitations, and skill-content hash. Keep both JSON files together; they describe the exact skill contents assessed, rather than every later revision of that skill.

## Read the included summary

Open `<skill-name>/summary.md` in a text editor or Markdown viewer. For example, after extracting as above, open `bundle-assessments/python-secure-code-review/summary.md`. No Python installation, assessment kit, scanner, provider credentials, or new scan is needed to read this file.

CI generates each summary from its report pair when packaging this download. Summaries are derived explanations; the original JSON reports are retained unchanged. Read the scope, findings, and coverage limitations together.

### Regenerate a summary when needed

To produce a summary yourself from a report pair, install the assessment-kit wheel by following its [installation guide](https://github.com/Code-dot-mil/SkLC/blob/main/products/assessment-kit/README.md#installation). Regenerating a summary requires Python and the installed kit, but no SkillSpector installation, provider credentials, or new scan.

From the working directory containing the installation's `.venv`, point `--assessment-dir` at the selected skill's extracted directory. For example, if you extracted this download into `bundle-assessments/` there:

```sh
uv run --no-project skill-assessment summarize   --assessment-dir ./bundle-assessments/python-secure-code-review > assessment.md
```

Open `assessment.md`. The command reads the reports without changing them. See [summary interpretation](https://github.com/Code-dot-mil/SkLC/blob/main/products/assessment-kit/README.md#summarize) for detailed usage.

## Decide what needs attention

| Summary result | Next action |
| --- | --- |
| Confirmed finding / true positive | Inspect the reason and remediation guidance before using the affected behavior. |
| Unresolved finding | Investigate; uncertainty or incomplete adjudication remains. |
| False positive | Read the contextual reason why this finding requires no remediation. |
| Coverage limitation | Check what was missed and whether it affects your intended use. |

Read the summary's **Scope** and coverage rationale even when the confirmed-finding count is zero. Current adjudication starts with `SKILL.md`, scanner evidence, and a list of the skill's files. It can also review supporting files the model requests and the kit can supply as UTF-8 text. Files the model leaves unrequested fall outside independent adjudication review. A requested file the kit cannot supply results in insufficient adjudication coverage.

Older reports may cover only `SKILL.md` and scanner evidence. Use the scope recorded in each report to interpret it. When present, `metadata.supplied_files` in `adjudication.json` lists the files sent to the adjudicator, and `metadata.skipped_files` lists requested files the kit could not supply. Treat `safe_to_use: true` as a judgment about the evidence reviewed.

Summarizing checks that findings and determinations agree, but does not compare the reports with your local skill files. If you modify a skill, assess that version again using the [assessment guide](https://github.com/Code-dot-mil/SkLC/blob/main/products/assessment-kit/README.md#assess).

## How these reports are maintained

In the source repository, the main assessment workflow maintains current successful pairs under `products/skill-bundle-assessments/`, reusing matching results when eligible. Git retains earlier committed versions. Reports for removed or renamed skills are pruned after successful assessment.

`scanner.log` is troubleshooting output rather than part of this download. Failed runs retain diagnostics as job artifacts and do not commit failed results. The downloaded JSON pairs are retained unchanged. The `summary.md` files are generated during CI and release packaging and are not committed to the source repository.
