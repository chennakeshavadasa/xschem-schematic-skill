# xschem-schematic-skill

Schematics in [xschem](https://github.com/StefanSchippers/xschem) that are drawn, checked, simulated and documented by programs, with open process kits. The same tool in three forms: an [Agent Skill](https://agentskills.io) for AI
agents, an MCP server, and a plain command line for people.

![The first example: a differential amplifier with its recorded results on the sheet](examples/ota5t/pictures/ota5t.png)

*[`examples/ota5t`](examples/ota5t): the sheet as the window of xschem draws it. Every number on it comes from the recorded runs in [`results/ota5t.json`](examples/ota5t/results/ota5t.json).*

## What it does

- **Draws** real `.sch` and `.sym` files from a short program (Python) or a description (JSON), with the symbols of the process kit. The files open in the window of xschem, and its buttons Netlist and Simulate work.
- **Checks** a sheet against 61 rules, each with its repair: wires that end nowhere, open pins, texts over lines, missing symbols, single large devices, empty block symbols, numbers that nobody simulated, a circuit that is not its
  reference netlist, and more. `xsch.py rules` prints them all.
- **Simulates** the bench of a cell at every corner, temperature and supply, and with random mismatch, and writes the values into a table on the sheet, the worst one marked against its limit.
- **Keeps results honest**: every record carries a fingerprint of its circuit. Another drawing keeps the results; another size, connection, source or setting takes them off the sheet until the circuit has run again.
- **Documents**: what the cell does, its specification, review notes and layout notes stand on the sheet, in the same places every time; and so does its history: when it was changed, by whom, and what was done.
- **Shows values**: plots with a grid and with notes that are measured on the curves; and in the window of xschem a viewer with a cursor that opens a raw file of 1 GB in seconds, and a button "Check and save".

## Start in five minutes

You need Linux, Python 3.9 or later with `numpy` and `pillow`, xschem, ngspice, the font Liberation Sans, and one process kit. `Xvfb` draws the pictures on a machine without a screen, and `xterm` is what xschem opens ngspice in.
On Debian and Ubuntu:

```bash
apt-get install python3-numpy python3-pil fonts-liberation xvfb xterm
export PDK_ROOT=/path/to/kits                  # the folder that contains ihp-sg13g2
python3 skills/xschem-schematics/scripts/xsch.py doctor
```

`doctor` says what is there, what is missing, and how to get it. Then take one of three ways.

**As a skill.** Copy the folder [`skills/xschem-schematics`](skills/xschem-schematics) to where your agent looks for skills; for Claude Code that is `~/.claude/skills/` (or `.claude/skills/` in a project):

```bash
mkdir -p ~/.claude/skills && cp -r skills/xschem-schematics ~/.claude/skills/
```

Then ask for what you need: "Draw a two-stage amplifier in IHP SG13G2 for 5 pF, simulate it over all corners, and put the table on the sheet." An agent that knows no skills reads [`AGENTS.md`](AGENTS.md), which leads to the same page.

**As an MCP server.** [`mcp/README.md`](mcp/README.md) shows the settings for common clients. In short: the command is `python3`, its argument the full path of `mcp/server.py`.

**As a command line.** Try the example:

```bash
cd examples/ota5t
X="python3 ../../skills/xschem-schematics/scripts/xsch.py"
$X check                        # 2 sheets, 0 findings
$X simulate ota5t               # 146 runs, a few seconds
$X table ota5t                  # the values as markdown
$X window tb_ota5t              # opens the bench in the real window, presses Netlist and Simulate, takes a photograph
xschem tb/tb_ota5t.sch          # or press the buttons yourself
```

[`examples/dac3`](examples/dac3) is the second one: a current DAC of eight equal cells, with arrays, a bus, blocks inside a block, a reference netlist, and the spread of its hardest step over 100 random chips.

Then make a project of your own with `$X init ~/mychip --authors "Your Name"`; [`SKILL.md`](skills/xschem-schematics/SKILL.md) has the order of the work, [`references/kit.md`](skills/xschem-schematics/references/kit.md) every call
of a drawing program.

## Processes

| Process | What the adapter knows | Tested |
|---|---|---|
| IHP SG13G2 (`ihp-sg13g2`) | 1.2 V and 3.3 V transistors, three resistors, MIM and metal capacitor, library gates; 5 corners, mismatch | yes: drawn, turned into netlists, simulated, window test |
| SkyWater SKY130 (`sky130A`) | 1.8 V and 5 V transistors, library gates; 5 corners, mismatch | no: adapter written, never run with the kit |
| GlobalFoundries GF180MCU (`gf180mcuD`) | 3.3 V and 6 V transistors; 5 corners | no: adapter written, never run with the kit |

Tested on one machine: Ubuntu 24.04, xschem 3.4.7, ngspice 47, Python 3.9 and 3.13. Other devices of a kit can be placed by the name of their symbol file. Another process needs one file:
[`references/new-process.md`](skills/xschem-schematics/references/new-process.md).

## Limits

- It works at schematic level: no layout, no extraction. The results are those of the kit's models without the wires, and the sheets say so.
- The check sees geometry, sizes and numbers. Whether a circuit is a good one, and whether a sheet reads well, a person has to see; `SKILL.md` marks these points "by eye".
- The rules for the pictures inside block symbols (signs, leads, empty boxes) are measurements of strokes: an unusual but good picture can be reported. A rule can be broken with a listed reason.
- The width of texts is computed with the font Liberation Sans; `init` sets the same font for xschem.
- A drawing program is a program, and the code of a bench runs in ngspice, which has a command for the shell: run only those of people you trust.

## The repository

| Folder | What is in it |
|---|---|
| [`skills/xschem-schematics`](skills/xschem-schematics) | the skill: `SKILL.md`, its pages in `references/`, the tool in `scripts/` |
| [`mcp`](mcp) | the MCP server: the same commands as tools |
| [`examples`](examples) | complete projects with programs, sheets, netlists, results and pictures |
| [`tests`](tests) | `python3 -m unittest discover -s tests`: one planted fault for every rule, and the whole way with the real tools; about a minute |

## Licence

[Apache-2.0](LICENSE). The process kits, xschem and ngspice are not part of this repository and have their own licences.
