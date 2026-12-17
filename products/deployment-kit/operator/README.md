# Operator build runtime

The Operator runtime assesses skill packages and builds the catalog for the Skill Exchange site. Run the commands below from the root of an installed Operator kit. [Local setup](docs/README.md#run-locally)

## Assess the skills

`python -m skill_exchange.cli assess-catalog` reads each `skills/<skill>/SKILL.md` and runs the assessment kit on that skill’s folder. It writes the scanner report (`skillspector.json`), the adjudication report (`adjudication.json`), and a readable summary (`assessment.md`) to `evidence/<skill>/`.

By default, the command uses LLM-assisted assessment and reuses successful reports that match the skill’s current contents and scan mode. Use `--force` to reassess every skill. Use `--skills` to select a different skills directory and `--evidence` to set the report destination.

## Generate the catalog

`python -m skill_exchange.cli generate` reads the skill packages and their two JSON reports. It stops if any skill lacks a successful LLM-assisted assessment for its current contents. After editing a skill, run `assess-catalog` again before generating the catalog. The site displays the recommendation from adjudication, including an unfavorable recommendation. Upstream release requirements are documented in the [catalog safety gate](../../../CI.md#catalog-safety-gate).

For generation, `--skills` and `--evidence` select the input directories. `--generated` sets the output directory. The site expects `.exchange/generated/` beside `site/`, with the catalog in `index.json`, skill ZIPs in `zips/`, and copies of both reports in `assessments/<skill>/`.

From the SkLC repository root, run `just generate` to build the catalog from the bundled skills and assessments. To preview the result, follow the [Operator site guide](site/README.md#preview-the-site-locally).
