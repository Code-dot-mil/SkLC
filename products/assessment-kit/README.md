# Assess a skill and understand the results

The assessment kit helps you find potential problems in an agent skill, decide which findings need attention, and check your revisions. It is distributed as a **Python wheel**: an installable package file ending in `.whl`. Installing the wheel with a Python package tool such as uv makes the `skill-assessment` command-line tool available. The wheel contains the assessment tool, rather than the skills you want to review.

A skill is a directory containing `SKILL.md` and any supporting files. You can assess one local skill without installing the SkLC skill bundle or hosting a website.

The kit runs the external SkillSpector scanner and asks a configured model to review its findings in context. That second review is called **adjudication**. Together, the scanner report (`skillspector.json`) and contextual review (`adjudication.json`) form a **report pair** for the assessed skill contents. Keep these two files together; the `summarize` command reads the pair and produces a Markdown explanation of what needs action.

If you want to understand or try a skill before setting up assessment tools, start with [Using a skill](../../docs/using-skills.md). The commands below are for readers comfortable installing Python tools and running commands.

Choose a starting point.

- **Assess your own skill:** read the scope below, install the kit, configure the scanner and provider, then [run an assessment](#assess).
- **Read existing reports:** [install the kit](#installation), then [summarize the pair](#summarize). You need no scanner or provider configuration for this path.
- **Check package structure or identify its contents:** use [Validate](#validate) or [Hash](#hash), without a scanner or provider.

For command options and exit codes, see the [CLI reference](#options-and-failure-reference). To call the kit from Python, see the [Python API](#python-api). To build the wheel or run tests from a repository checkout, see [Development](#development).

## Review scope

Before running the default assessment, review the skill for material you cannot share with your configured model provider. SkillSpector can send skill content to its provider during scanning. The kit reads every package file as bytes to compute the package hash before scanning. A file read error at that stage stops the assessment before scanning begins.

Adjudication starts with `SKILL.md`, scanner evidence, and a list of files in the skill. For each batch of up to 20 findings, the model can make one request for supporting files from that list. The kit sends the requested files it can read as UTF-8 text and keeps them available for later batches. Unrequested supporting files receive no independent adjudication review. If a requested file cannot be supplied as UTF-8 text, the kit names it in the follow-up, records insufficient coverage, and prevents a safe verdict.

The kit does not execute the skill, follow its links, redact secrets, or truncate the instructions to fit. A request that exceeds the gateway's context limit fails adjudication. A successful command can still report confirmed problems, unresolved findings, or incomplete coverage. Treat `safe_to_use: true` as a judgment about the evidence reviewed.

## Prerequisites

This assessment kit requires access to an approved large language model. Before continuing, make sure you have the API key for your model.

Install [Python 3.12 or later](https://www.python.org/downloads/) and [uv](https://docs.astral.sh/uv/getting-started/installation/), which the commands below use to manage the environment.

[SkillSpector](https://github.com/NVIDIA/SkillSpector#installation) should be installed separately. The wheel does not install it. The compatibility target is `>=2.11.2,<3` through its public CLI and JSON format; 2.11.2 provides the configurable workflow deadline required by the kit.

The scanner must be available as `skillspector` on `PATH` in the shell that runs assessment:

```sh
skillspector --version
```

If installed with `uv tool install`, ensure uv's tool executable directory is on `PATH`. If uv reports it missing, use `uv tool update-shell` and restart the shell. Other installation methods require their environment's executable directory on `PATH`; see [uv tool executables](https://docs.astral.sh/uv/concepts/tools/#tool-executables).

Default scanning uses a model. Configure SkillSpector's [provider environment](https://github.com/NVIDIA/SkillSpector/tree/v2.11.2#configuration) and the kit's [adjudication gateway settings](#adjudication-gateways) before running `assess`.

## Installation

Download `skill_assessment-<version>-py3-none-any.whl` from [SkLC releases](https://github.com/Code-dot-mil/SkLC/releases).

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

### Install the wheel

Put the downloaded wheel in a separate working directory. From that directory, replace `<version>` with its filename's version, including Python's normalized prerelease spelling where applicable, and run:

```sh
uv venv --python 3.12
uv pip install 'skill_assessment-<version>-py3-none-any.whl'
```

The wheel installs the assessment CLI and PyYAML. Run the following examples from this working directory so `uv run --no-project` uses its `.venv`; activation is unnecessary. A bare `skill-assessment` command instead requires that environment to be active.

## Assess

Place your skill at `./my-skill`, or substitute its actual path. It needs a readable UTF-8 `SKILL.md` with YAML frontmatter containing nonempty string fields `name` and `description`; `name` must match the directory name. Additional metadata is allowed.

Keep the report directory outside the skill, then run:

```sh
uv run --no-project skill-assessment validate --skill ./my-skill
uv run --no-project skill-assessment assess --skill ./my-skill --output-dir ./reports
uv run --no-project skill-assessment summarize --assessment-dir ./reports > assessment.md
```

Fix validation errors before assessing. A successful assessment writes three files and displays the JSON report paths:

| File | Why keep it? |
| --- | --- |
| `skillspector.json` | Original scanner findings and execution/coverage information. |
| `adjudication.json` | Contextual review of each finding, safety and coverage judgments, scope, and review status. |
| `scanner.log` | Diagnostics for troubleshooting the scanner. |

Keep the two JSON reports together. The log is diagnostic output.

The default `--timeout 600` allows ten minutes for the scanner and for each adjudication request. The scanner's internal workflow deadline defaults to 90% of this timeout (540 seconds). An explicit `SKILLSPECTOR_MAX_WORKFLOW_SECONDS` is preserved; keep it below the process timeout.

Adjudication allows 32,768 completion tokens, including reasoning. Use `--max-completion-tokens` to select another allowance supported by your provider. `SKILLSPECTOR_REASONING_EFFORT`, when set, applies to both scanner and adjudicator. These settings do not change the model's advertised limits. On a timeout, dropped connection, or temporary gateway error, the kit retries the same request once unless the gateway asks it to wait longer than `--timeout`. If the request still fails, the report keeps completed batches and leaves safety unknown. Output exhaustion and invalid requests fail immediately.

## Summarize

To read an existing pair, put both JSON files in one directory and run this from the working directory containing the installed kit's `.venv`:

```sh
uv run --no-project skill-assessment summarize --assessment-dir ./reports > assessment.md
```

Replace `./reports` with that directory. Summarizing does not scan, contact a provider, or change the reports. It checks the relationship between findings and determinations; it does not compare the reports with a local skill's current contents.

A shortened, illustrative summary might contain:

```text
**1 confirmed finding requires remediation.**

| Assessment | Result |
| --- | --- |
| Unresolved findings | 1 |
| False positives | 2 |
| Adjudication | completed |
| Coverage judgment | sufficient |
| Scanner-reported coverage | partial |
```

Read the reasons and scope alongside the counts:

| Result | What to do next |
| --- | --- |
| Confirmed finding / true positive | Inspect the finding and remediation guidance, revise the skill, and reassess. |
| Unresolved finding | Investigate the affected behavior and evidence. The finding may be uncertain or not yet adjudicated. |
| False positive | Read why the finding does not require remediation in this context. |
| Partial coverage or insufficient coverage judgment | Examine what was missed before relying on the assessment. |
| Unavailable or failed adjudication | Resolve configuration or request failures and assess again; the safety judgment remains unknown. |

A zero remediation count does not establish safety. Look for unresolved findings, execution warnings, scope limitations, and the coverage rationale. The scanner's coverage and the adjudicator's coverage judgment are separate signals and can differ.

## Revise and reassess

After changing a skill, repeat `assess` and `summarize`. By default, every invocation rescans. To reuse successful reports for unchanged package contents and the same scan mode:

```sh
uv run --no-project skill-assessment assess --skill ./my-skill --output-dir ./reports --if-changed
```

`--if-changed` reuses a successful assessment when the skill content, scan mode, and coverage-enforcement setting are unchanged. Otherwise, it runs a new assessment.

Successful runs replace the three output files and keep no history. Copy earlier pairs elsewhere if needed. Assessment is prepared in a separate sibling directory; a scanning or adjudication failure preserves current reports and identifies the directory with retained diagnostics and available outputs. Current reports may therefore describe an earlier successful run. Successful replacement happens one file at a time rather than as a transaction; other output-directory files and skill inputs remain unchanged.

## Options and failure reference

### Scan mode and timeouts

`--scan-mode llm-assisted` is the default. `--scan-mode static-only` runs the scanner without model analysis or adjudication; findings remain unresolved and the adjudication report has `status: not_performed` with unknown safety and coverage judgments.

Static-only results are useful for diagnostics when running the assessment kit independent of a full operator SkLC installation.

Set `--timeout SECONDS` to change the ten-minute limit for each scanner or adjudication request. The scanner workflow deadline remains shorter unless explicitly overridden.

### Coverage enforcement

Coverage is informational by default. `--enforce-coverage` requires sufficient adjudication coverage for a safe verdict; `--no-enforce-coverage` disables it.

> **Warning:** Coverage enforcement can turn false coverage gaps into unsafe verdicts: SkillSpector treats slash-separated text such as `N/A`, `README/API`, and `authn/authz` as missing paths (`reference_resolution` / `reference_unresolved`: “A local path-like reference could not be resolved unambiguously.”).

### Shorten the source path

`--base-dir` removes a matching directory prefix from `skill.source` in the scanner report. This makes a report less dependent on where the checkout lives:

```sh
uv run --no-project skill-assessment assess --skill ./my-skill --output-dir ./reports --base-dir ./
```

An explicit option overrides `SKILL_ASSESSMENT_BASE_DIR`. The base resolves relative to the working directory. Matching absolute paths become relative at directory boundaries; already-relative, unmatched, missing, or non-string source values remain unchanged. Other paths, finding text, and logs are not redacted. Without either setting, native report bytes remain unchanged.

Rewriting happens after scanning and before adjudication, including usable retained failure reports. With `--if-changed`, a qualifying pair can have its matching absolute source rewritten without another scan or provider call. An already-relative source stays unchanged if the base changes; rescan without `--if-changed` for a fresh source path.

### How findings are reviewed

The packaged [system prompt](src/skill_assessment/prompts/adjudicate.md) instructs the model to treat skill text and scanner output as evidence. Each finding receives a true-positive, false-positive, or uncertain determination with a reason. Confidence scores, scanner tags, and coverage diagnostics inform the review without establishing safety by themselves.

The kit validates finding order and identity and checks that the safety judgment agrees with the findings. Each request contains only its batch of findings, with original finding indices and shared scanner coverage facts. The kit assembles one adjudication in original order and combines safety and coverage judgments conservatively, without another model call. A failed batch preserves earlier validated determinations in the artifact but leaves the overall adjudication incomplete. Reports include scope, status, supplied file paths, provider/model, creation time, duration, call counts, and combined token usage when available. Unknown token usage is null; credentials and endpoint URLs are excluded.

Partial scanner coverage can still produce current reports when execution succeeds in the requested mode and adjudication completes. Missing configuration yields `status: unavailable`; a failed request or invalid response yields `status: failed`. Both leave safety and coverage unknown and findings `not_adjudicated`. Readable scanner failure reports are retained when available. Static-only failures retain `status: not_performed`; readable findings are kept, otherwise the list is empty. Static-only provider/model/usage fields are null, and call counts and duration are zero.

### Exit status

| Command | `0` | `1` | `2` | `3` |
| --- | --- | --- | --- | --- |
| `assess` | Assessment completed, including negative judgments or severe findings | Invalid input or output setup | Incorrect usage | Missing scanner, scan/timeout/output failure, degraded requested analysis, or unavailable/failed adjudication |
| `validate` | Package structure valid | Invalid or unreadable input | Incorrect usage | — |
| `hash` | Package hash printed | Invalid directory or unreadable files | Incorrect usage | — |
| `summarize` | Summary rendered | Unreadable or mismatched reports | Incorrect usage | — |

Diagnostics go to stderr. `hash` writes only a SHA-256 and newline to stdout; `summarize` writes Markdown. Expected static-only `not_performed` status alone is not an assessment failure.

## Validate

Check one package's frontmatter without executing its contents or assessing safety:

```sh
uv run --no-project skill-assessment validate --skill ./my-skill
```

No namespace or fixed repository layout is required. Validation reads no exchange policy and contacts no scanner or provider.

## Hash

Identify exact package bytes without validating frontmatter or running assessment:

```sh
uv run --no-project skill-assessment hash --skill ./my-skill
```

Paths and file contents both contribute. The public format starts with `skill-assessment-package-v1` and a NUL byte, followed by files in sorted relative POSIX path order. Each path and file content is prefixed by its unsigned eight-byte big-endian byte length. Empty directories are omitted.

## Adjudication gateways

Set `SKILLSPECTOR_MODEL` explicitly and use a provider configuration supported by both the scanner and adjudication:

| `SKILLSPECTOR_PROVIDER` | Settings |
| --- | --- |
| `openai` | `OPENAI_API_KEY`; optional `OPENAI_BASE_URL` and `OPENAI_PROJECT_ID` |
| `openai_compatible` | `SKILLSPECTOR_COMPAT_API_KEY` and `SKILLSPECTOR_COMPAT_BASE_URL` |
| `azure_openai` | `AZURE_OPENAI_API_KEY` and `AZURE_OPENAI_ENDPOINT`; optional `AZURE_OPENAI_DEPLOYMENT` (defaults to the model) and `AZURE_OPENAI_API_VERSION` (defaults to `2024-06-01`, matching SkillSpector 2.10.0) |

The OpenAI base URL defaults to its API. An OpenAI-compatible base URL includes the API prefix, such as `https://gateway.example/v1`. For Azure deployment routing, use the resource/gateway prefix before `/openai/deployments/...`; authentication uses the `api-key` header. An Azure gateway exposing the OpenAI-compatible v1 protocol instead uses the `openai` configuration.

Gateways must use HTTPS and accept chat completions with JSON-object output and `max_completion_tokens`. Unsupported providers or missing settings produce unavailable adjudication; the kit does not substitute another provider or model.

## Python API

Installed consumers can use the same assessment workflow as the CLI:

```python
from pathlib import Path
from skill_assessment import assess

reports = assess(
    Path("my-skill"), Path("reports"),
    timeout=600, max_completion_tokens=32768, if_changed=True,
)
```

The result is the report directory. `ScanError` from `skill_assessment.errors` identifies failed scans or adjudication and carries the retained `report_dir`. `assess` also accepts `static_only` and `base_dir`, matching the CLI behavior. It does not modify skill files. File requests are limited to the selected skill; plugin discovery and report reuse across installations belong to the caller. Existing SKILL.md-only reports retain their scope and remain readable. An `assess(..., if_changed=True)` call refreshes them once for the expanded review. Identical skill copies can use the same report pair without rewriting provenance.

For a new adjudication of an existing scanner report, without rescanning:

```python
import json
from skill_assessment import adjudicate

adjudicate(
    json.loads(Path("reports/skillspector.json").read_text()),
    Path("my-skill/SKILL.md"), Path("reports/new-adjudication.json"),
)
```

This leaves the scanner report unchanged, including any native failures. It does not establish that an older scan matches current skill bytes. Keep source identity and the original report when interpreting a new adjudication. Batch counts, supplied files and combined usage are recorded in metadata. Model validation failures retain a concise cause such as a finding identity mismatch.

## Development

From the repository root, run this command to build the wheel from the current Git commit. It uses `uv build` and writes the wheel to `release/assessment-kit/`.

```sh
PYTHONPATH=maintainer/src python -m sklc_maintainer.packaging wheel --output-dir release/assessment-kit
```

From this product directory, `uv run --extra test pytest` tests the kit without requiring SkillSpector or provider credentials. The real static integration test runs only when the scanner is on `PATH`.

Installed Python consumers can use `skill_assessment.hashing.skill_digest` for hashing, `skill_assessment.reports.is_current_assessment` for current-pair eligibility, and `skill_assessment.commands.summarize.summarize` for the action summary. Retain original JSON reports when integrating the kit; the deployment site presents native scanner evidence alongside guidance from completed adjudication.
