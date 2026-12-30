# MCP server

`server.py` gives the commands of `xsch.py` as tools to any client that speaks the [Model Context Protocol](https://modelcontextprotocol.io). It is plain Python over standard input and output and needs nothing besides what the tool itself needs
(`xsch.py doctor` names it). It finds the skill beside its own folder, so keep the whole repository.

## Set it up

The command is `python3`, its argument the full path of `mcp/server.py`. `PDK_ROOT` is the folder that contains `ihp-sg13g2`. If xschem or ngspice are not on the PATH of your client, add `PATH`, or `XSCHEM` and `NGSPICE` with their program files.

**Claude Code**, in a terminal:

```bash
claude mcp add --env PDK_ROOT=/path/to/kits --transport stdio xschem -- python3 /path/to/xschem-schematic-skill/mcp/server.py
```

**Claude Desktop** (Settings, Developer, Edit Config: `claude_desktop_config.json`), **Cursor** (`~/.cursor/mcp.json`, or `.cursor/mcp.json` in a project), **Gemini CLI** (`~/.gemini/settings.json`), and `.mcp.json` in a project of Claude Code:

```json
{
  "mcpServers": {
    "xschem": {
      "command": "python3",
      "args": ["/path/to/xschem-schematic-skill/mcp/server.py"],
      "env": {"PDK_ROOT": "/path/to/kits"}
    }
  }
}
```

**VS Code** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "xschem": {
      "type": "stdio",
      "command": "python3",
      "args": ["/path/to/xschem-schematic-skill/mcp/server.py"],
      "env": {"PDK_ROOT": "/path/to/kits"}
    }
  }
}
```

**Codex CLI** (`~/.codex/config.toml`):

```toml
[mcp_servers.xschem]
command = "python3"
args = ["/path/to/xschem-schematic-skill/mcp/server.py"]
env = { PDK_ROOT = "/path/to/kits" }
tool_timeout_sec = 3600
```

Tried: the command for Claude Code (it reports the server as connected), the official Python package of the protocol (`mcp` 2.4.1), and the server's own tests (`tests/test_mcp.py`). The settings of the other clients above are written from memory and were not tried: compare them with the documentation of your client if it does not find the server.
and were not tried. The server speaks the versions 2024-11-05 to 2025-11-25 of the protocol; a client of the version 2026-07-28 falls back to them, as that package does.

Then ask: "Use the xschem tools: make a project in ~/chip and draw an inverter with its bench."

## The tools

| Tool | What it does |
|---|---|
| `xsch_guide` | the pages of the skill, `SKILL` first: rules, order of the work, every call |
| `xsch_doctor`, `xsch_init` | what is installed; a new project |
| `xsch_kinds`, `xsch_symbols`, `xsch_symbol` | devices, symbol files, pins and parameters |
| `xsch_draw`, `xsch_check`, `xsch_rules` | draw the sheets; look for faults; all rules |
| `xsch_picture` | the picture of a sheet, or with `part` a detail of it; it is sent as an image |
| `xsch_simulate`, `xsch_table` | every condition of a cell; the recorded values |
| `xsch_window` | the test with the two buttons of the real window; sends the photograph |
| `xsch_netlist`, `xsch_compare`, `xsch_fingerprint`, `xsch_current` | netlists, comparison, marks, is everything of today |
| `xsch_history`, `xsch_stamp`, `xsch_carry` | when a sheet was changed, by whom and why; a line for a sheet that was saved by hand; results that stay when only a pin is new |
| `xsch_curves` | the signals of a raw file of any size, or some of them made small |
| `xsch_read`, `xsch_save` | text files of a project, for clients without file tools of their own. `xsch_save` writes only `programs/<name>.json`, `sim/<cell>.json` and `reference/<name>.spice` |

Every tool gets `project`, the full path of the project's folder. Start the server with `--project DIR` (or set `XSCH_PROJECT`) and it may be left out.

Calls run one after another. A long one (`xsch_simulate`) reports every 5 seconds that it is alive, if the client asks for progress, and ends with everything it started when the client cancels it. One call may take an hour; `XSCH_TIMEOUT` sets
another limit in seconds. If your client gives up earlier, raise its own limit, or run `xsch.py simulate` in a terminal: the results are the same, and what has run is kept.

## Safety

A drawing program in Python is a program, and the code of a bench runs in ngspice, which has a command for the shell. **Whoever may call `xsch_draw` or `xsch_simulate` can run programs on this machine with your rights.** Leave the questions of your
client switched on for these tools, and open only projects of people you trust. The server opens no network port.
