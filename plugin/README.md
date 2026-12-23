# Zero Day Pulse plugin

This is for defenders deciding what to patch first. The skills report status, affected and fixed versions, due dates and what changed. They do not look for, link, write or run exploit code, and they do not scan systems.

| Skill | Ask it |
|---|---|
| `standup` | What entered CISA KEV, what crossed an EPSS threshold, what is due soon |
| `cve-status` | Where a CVE stands: KEV, due date, EPSS, fixed versions, and whether a public signal came before KEV |
| `triage-repo` | Which locked npm and pip packages in the current repo to check |

**Status: experimental.** The manifests pass `claude plugin validate --strict`, and a local copy installs in Claude Code 2.1.357. No skill has been run by a model in any client yet, and no other client has been tried.

## Install in Claude Code

From your shell:

```bash
claude plugin marketplace add peleduri/zero-day-pulse
claude plugin install zero-day-pulse@zero-day-pulse
```

Then start a new session, or run `/reload-plugins`, and try `/zero-day-pulse:standup`.

- Read the files first: three `SKILL.md` files and two Python scripts. One of those, `mcp/server.py`, is never started by the plugin (see below).
- To pin a branch or tag, add it after a `#`: `peleduri/zero-day-pulse#<tag>`.
- Claude Code keeps your copy until the version changes, and auto-update is off by default for a marketplace like this one. To update: `claude plugin marketplace update zero-day-pulse`, then `claude plugin update zero-day-pulse@zero-day-pulse`.
- To remove both: `claude plugin marketplace remove zero-day-pulse`.

`plugin.json` in this folder follows the cross-vendor [Agent Plugins](https://agent-plugins.org/specification) format, version 1.0.0, for clients that read it.

## For clients that can't run skills: a local MCP server

`mcp/server.py` is a small read-only [MCP](https://modelcontextprotocol.io) server that runs on your machine. If you use the plugin in Claude Code you don't need it, and installing the plugin does not start it. It needs Python 3.9 or later and nothing else.

| Tool | Answers |
|---|---|
| `changes_since` | What entered CISA KEV, crossed an EPSS threshold or got a ransomware flag since a date, up to 30 days back |
| `cve_status` | Where one CVE stands in this feed: KEV, due date, EPSS, reports of exploitation |
| `kev_lead_time` | Whether a public signal came before KEV, and by how many days |
| `recent_breaches` | Dates, account counts and SEC filing links of breaches in the latest report |

1. Get the code and pin it to a commit you have read:

   ```bash
   git clone https://github.com/peleduri/zero-day-pulse
   cd zero-day-pulse
   git checkout --detach <full 40-character commit SHA>
   ```

2. Add it to your client by hand. Most clients take this form:

   ```json
   {
     "mcpServers": {
       "zero-day-pulse": {
         "command": "python3",
         "args": ["-I", "/full/path/to/zero-day-pulse/plugin/mcp/server.py"]
       }
     }
   }
   ```

**Updates are manual, on purpose.** Nothing updates itself, and the server is in no package registry: a copy you find in one is not ours. To update, run `git fetch`, read `git diff <old SHA> <new SHA> -- plugin/mcp`, then check out the new SHA. Pin the SHA, not a branch or a tag, because those can be moved. Every release of the server needs the maintainer's approval by hand. No workflow may publish it.

What it does not do:

- It returns ids, dates, numbers, flags and links only. **Company, vendor, product and package names and version numbers are left out**, because they are text from outside sources. So `recent_breaches` can't say who was breached: follow the SEC link or open the dashboard.
- It is not a general CVE lookup. A CVE outside the feed's window gets "Not in this feed's window", which never means safe.
- It downloads whole files from the address below and keeps them in memory for 5 minutes. What you ask is not sent anywhere by the server. It opens no local files and writes none. Python's usual proxy settings apply.

It speaks MCP 2026-07-28, and 2025-11-25, 2025-06-18 and 2024-11-05 for older clients. Also experimental: tested with the official Python SDK as the client and test data, not yet in a desktop client.

## What it reads and sends

- It reads `https://peleduri.github.io/zero-day-pulse/agent/v1/`: ids, dates, numbers and flags, without article titles or summaries. Names and versions there come from outside sources, so the skills treat them as data.
- `triage-repo` reads only `package-lock.json`, pip requirements files and what those include, in the current repo. The comparison runs on your machine, and nothing about the repo is sent by the script. What it prints goes to the model you use, like any command output.
- No hooks, no MCP server that starts by itself, nothing that runs at install, no API key.

## Limits

- The feed is a filtered view of recent reports. "Not listed" never means safe.
- A match in `triage-repo` means "check this", not "vulnerable". It supports npm and pip only and does not replace a dependency scanner.
- KEV due dates bind US federal agencies. For others they are a guide.
