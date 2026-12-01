# Agent Skill: hplc-troubleshooting

`hplc-troubleshooting/SKILL.md` is generated from the knowledge base by
`hplc-ts build` (do not edit it by hand). It gives Claude and other AI agents
that support Agent Skills a troubleshooting workflow, the GMP ground rules,
the system-suitability equations and an index of every symptom with its causes
ranked by likelihood.

## Install

- **Claude Code:** copy the `hplc-troubleshooting` folder to `~/.claude/skills/`
  (personal) or `.claude/skills/` in a project.
- **Other agents:** add the folder wherever the agent loads skills from.

For full entries (all checks, fixes and procedures), install the CLI next to
the skill: `pip install git+https://github.com/mahmoudalimohamed98-cell/hplc-troubleshooter`.
The skill tells the agent to use `hplc-ts search` and `hplc-ts show` when the
command is available.
