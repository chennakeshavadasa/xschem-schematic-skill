# AGENTS.md

This repository is an Agent Skill, a command line and an MCP server for schematics in xschem with open process kits.

## If you are an agent asked to draw, check, simulate or document a circuit in xschem

Read [`skills/xschem-schematics/SKILL.md`](skills/xschem-schematics/SKILL.md) and follow it. Run the tool with `python3 skills/xschem-schematics/scripts/xsch.py ...`; start with `doctor`. Load a page of `references/` only when
SKILL.md points you there. If your client speaks MCP, the same functions are tools of the server in [`mcp/`](mcp).

## If you are maintaining this repository

- `skills/xschem-schematics/` stays a skill that works on its own: the front matter of `SKILL.md` follows the [Agent Skills specification](https://agentskills.io/specification) (`name` is the folder's name, the description has at
  most 1024 characters), every path in it is relative to the skill's folder, nothing in it belongs to one agent, one machine or one project.
- Only `xsch/pdk/<process>.py` may know a process: names of models, sizes, corners, files. A process counts as tested only when its example was drawn, turned into a netlist and simulated; say so in the table of the README.
- Every rule of the check stands in `RULES` (`xsch/check.py`) with its repair, and `tests/` plants one fault for it. A rule without a planted fault fails the tests.
- Before a commit: `python3 -m unittest discover -s tests` (needs xschem, ngspice and the IHP kit; what is missing is skipped and said), and `xsch.py current` in every folder of `examples/`.
- Numbers in the examples and in the documents come from a run that is recorded in `results/`.
- Plain, short words; no long dashes; no names of people, no paths of one machine.
