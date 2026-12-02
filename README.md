# Performance Marketing Manager Agent

A template for a performance marketing manager agent. It checks your paid channels every
morning, says "Nothing unusual." on a normal day, and proposes up to 5 fixes when
something is off. It changes nothing until you approve a fix.

It runs on the [Redavio](https://www.redavio.com) tools through MCP, so it reads Google and
Microsoft search, display and video, LinkedIn, and ChatGPT ads with the same tools as the
Redavio Library. This repo has no data and no accounts: it's the agent's instructions, the
tool connections, and a morning script. Fill it in and make it yours.

## Use it

1. Clone it: `git clone https://github.com/redavio/performance-marketing-manager`
2. Open the folder in Claude Code (or any AI app that reads `AGENTS.md` and `.mcp.json`).
   The first tool call asks you to sign in to Redavio and connect your ad accounts.
3. Ask: "Run your morning check." Approve a fix by its number: "I approve fix 2."

## Run it every morning

`run_daily.sh` runs the check headless with Claude Code. Schedule it at 6am:

```
0 6 * * * cd /path/to/performance-marketing-manager && ./run_daily.sh
```

Each run is saved to `runs/<date>.md`, which the next morning reads first.

## What's in it

| File | What it does |
|---|---|
| `AGENTS.md` | The agent's job and rules (Claude Code reads it through `CLAUDE.md`) |
| `.mcp.json` | The two Redavio connectors: the Library tools and the ads tools |
| `prompts/daily.md` | The morning check |
| `prompts/approve.md` | Approving one fix |
| `run_daily.sh` | The headless morning run |

## Make it yours

- Change what counts as a problem, or how many fixes it lists, in `AGENTS.md`.
- Add your own MCP servers to `.mcp.json` (your CRM, your warehouse) and say in
  `AGENTS.md` when to use them.
- Change the time in your scheduler.

## Rules it keeps

- It never changes an account without your approval.
- Every number comes from a tool, never a guess.
- A big jump on a handful of events is noise, so it says nothing about it.

MIT license.
