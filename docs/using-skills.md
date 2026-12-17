# Using Skills

## Find the right Skill

Open the [SkLC Skill Exchange](https://code-dot-mil.github.io/skills/). Choose a skill and read its description to see whether it fits your task.

Each skill page shows its security assessment under **Assessment Evidence**, and the [bundle assessment guide](https://github.com/Code-dot-mil/SkLC/blob/main/products/skill-bundle-assessments/README.md#read-the-included-summary) explains how to read the results.

## Download and install

On the skill's page, select **Download skill package** to save its ZIP file. For the full bundle, download `skill-bundle-<version>.zip` from [SkLC Releases](https://github.com/Code-dot-mil/SkLC/releases) and follow the installation instructions in the `README.md` inside the ZIP.

Extract the ZIP and copy the entire folder containing `SKILL.md` into your coding agent's skills directory. The list below shows the skills directories for common coding agents. Each path is relative to the root of your project.

- **OpenAI Codex:** `.agents/skills/` — [Codex project skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
- **Claude Code:** `.claude/skills/` — [Claude Code skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load)
- **GitHub Copilot:** `.github/skills/` — [Add an existing skill to Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills#adding-a-skill-that-someone-else-has-created)
- **Gemini CLI:** `.gemini/skills/` — [Gemini CLI skill locations](https://geminicli.com/docs/cli/skills/#discovery-tiers)

Once you add the skill to your project, name the skill in your prompt and describe the task you want your coding agent to perform.
