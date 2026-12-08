# Using a skill.  
*(add link to new play)*

describe agent then describe skill

An [AI agent](https://code.mil/AI4SDLC/plays/ai-autonomy_continuum_play/#22-what-is-an-ai-agent) is an application that can follow instructions and use tools to carry out work. A skill gives an AI agent reusable instructions for a task.  You supply your goal and the information it needs; the skill describes a process for the agent to follow. You still need to review the result.

For example, a team could leverage a skill to provide descriptions of code changes. Instead of the developer authoring change note by hand, a skill can help. SkLC's supplied bundle contains skills for software tasks.

## Where to find skills

To learn about what a skill can do, you do not need to install anything or run specialized commands. If your organization has a **Skill Exchange**, open that website to browse descriptions, read instructions and assessment results, and download skills. 

The skills involved in the OOTB skills exchange cover Python code review, unit tests, inline documentation, and change descriptions. Choose based on the task you need help with; these packages may not fit your work.  [Four skill descriptions](../products/skill-bundle/README.md)

## Prerequisites for using a skill

A skill is a package of instructions, sometimes with scripts, examples, or other supporting files. Its main instruction file is named `SKILL.md`; it is a text document you can read. The package is used by an agent application, rather than an application you can run by itself.

If you do not already have an agent harness, ask your organization which one is appropriate for your work. You do not need to set up a website or assessment tools just to use a skill.

Before downloading or installing a skill, answer these questions:

- **What else does the skill need?** Check for required applications, accounts, files, and permissions. 
- **Can you use it with your information?** Follow your organization's rules for the AI harness and the information you provide. Check what the skill asks the agent to access or do.
- **Can your harness use it?** Check whether your agent harness supports this skill format and where it expects skill packages. Support and installation steps vary between applications; a chat application's ability to accept text does not establish skill support.
- **Read the body of evidence (BOE) assessment for that skill** The body of evidence gives you details on the origin of the skill and possible risks. It includes details of potential problems in the skill. 
- **Does it fit your task?** Read its purpose, expected inputs, and the result it is meant to produce.

## Install and try a skill

Once you have chosen a suitable skill and have an approved agent harness, follow the agent harness installation instruction for installing skills. Keep the complete skill folder together, including supporting files.

There are multiple approaches for downloading skills including one at a time from a skill exchange or via the SkLC prepackaged bundle of skills [bundle installation guide](../products/skill-bundle/README.md).

Confirm that the agent recognizes the installed skill. Then try a small task whose result you can check. Name the skill in your request and explain the outcome you want. For the code change description example, that might be: “Create a description for this pull request for this feature branch.”

Review the result against the original information and your goal before relying on it. Check any proposed action before allowing the agent to carry it out. If the skill misses something or produces an incorrect result, record what you asked, what happened, and what you expected, and share that feedback with its author. Changes to a skill or the agent can change its behavior, so check again when either is updated.

Organizations and teams should make intentional decisions on the use of skills for any shared repositories.  If skills usage is agreed to, org/team skills should be added to the repository and subjected to normal version control. To understand how organization create, check, share, and maintain skills, return to the [skill lifecycle](../README.md#the-skill-lifecycle). 
