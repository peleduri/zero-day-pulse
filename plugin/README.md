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

- Read the files first: three `SKILL.md` files and one Python script.
- To pin a branch or tag, add it after a `#`: `peleduri/zero-day-pulse#<tag>`.
- Claude Code keeps your copy until the version changes, and auto-update is off by default for a marketplace like this one. To update: `claude plugin marketplace update zero-day-pulse`, then `claude plugin update zero-day-pulse@zero-day-pulse`.
- To remove both: `claude plugin marketplace remove zero-day-pulse`.

`plugin.json` in this folder follows the cross-vendor [Agent Plugins](https://agent-plugins.org/specification) format, version 1.0.0, for clients that read it.

## What it reads and sends

- It reads `https://peleduri.github.io/zero-day-pulse/agent/v1/`: ids, dates, numbers and flags, without article titles or summaries. Names and versions there come from outside sources, so the skills treat them as data.
- `triage-repo` reads only `package-lock.json`, pip requirements files and what those include, in the current repo. The comparison runs on your machine, and nothing about the repo is sent by the script. What it prints goes to the model you use, like any command output.
- No hooks, no MCP server, nothing that runs at install, no API key.

## Limits

- The feed is a filtered view of recent reports. "Not listed" never means safe.
- A match in `triage-repo` means "check this", not "vulnerable". It supports npm and pip only and does not replace a dependency scanner.
- KEV due dates bind US federal agencies. For others they are a guide.
