# Resource Governance 0.2 | Experimental
A shared reading budget guides three clients. Instructions do not enforce permissions. The Russian policy is canonical; this English adaptation has not undergone a separate live-agent trial. [Pilot evidence](CASE.md).

## Install
Use Linux, Python 3.9+, a regular account and a filesystem supporting hard links. Keep the repository at a stable path. Confirm the client uses the existing directory below. Close rule editors and back up existing rules outside auto-loaded directories. For a fresh clone (not over an existing installation), substitute the desired agent ID.

```bash
git clone --branch en --single-branch https://github.com/ExeteoS/AI-Engineering-Library.git
cd AI-Engineering-Library/resource-governance
python3 governance.py inspect --agent cline
python3 governance.py install --agent cline --dry-run
python3 governance.py install --agent cline
python3 governance.py verify --agent cline
```

| Agent | Linux |
|---|---|
| codex | `~/.codex/AGENTS.md` |
| kilo | `~/.config/kilo/AGENTS.md` |
| cline | `~/Documents/Cline/Rules/exeteos-governance.md` |

`absent` is available, `match` is identical, `different` blocks installation even for empty files. For manual integration compare `adapters/<agent>/rules.md` with your rules, replace `{{ENTRY}}` with the absolute path to `resource-governance/AGENTS.md` and merge only compatible clauses. Update that path after moving the library. Do not grant broad home access.

## Use
Enable the rule and start a fresh task. Ask for the adapter version and delegation restrictions without tools. Then request a read-only estimate for a form change without inspecting source code. Compare reported reads against tool history. `verify` checks bytes, not activation. In `profile.toml` both limits apply per task: two extra documents and 4096 bytes beyond entry and profile. Review routes before editing. Adjust pilot-specific Codex budget windows to your plan. Keep automatic approvals off.

## Rollback
Run `python3 governance.py uninstall --agent cline --dry-run`, then omit `--dry-run` only for your own pilot install. Any identical file can be removed; ownership is not tracked. For manual merges review subsequent edits before restoring your backup. No automatic merge or restore.

## Compatibility and references
Pilot observations: Linux Mint 22.3, Kilo 7.10.0, Cline 4.1.30, local Codex (client version not recorded). Paths above describe the pilot, not guaranteed discovery on all versions. For Codex check CODEX_HOME and AGENTS.override.md; for Kilo check global instructions (if needed add the rule path to instructions without overwriting existing configuration); for Cline check the actual Global Rules directory and enabled state. Test in a fresh task. Do not blindly switch an existing modified clone: preserve local files and plan migration or use a separate directory. Moving the library requires updating the absolute adapter path.

- [Codex: AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Kilo: AGENTS.md](https://kilo.ai/docs/customize/agents-md) and [custom instructions](https://kilo.ai/docs/customize/custom-instructions)
- [Cline: rules](https://github.com/cline/cline/blob/main/docs/customization/cline-rules.mdx)

Rules do not enforce terminal or quota limits; Cline deviated after reload and Kilo exceeded the reading budget in a broad diagnostic. The strengthened public Kilo rule needs a repeat trial. Use client permissions for actual enforcement. Do not combine independent provider budgets. English adapters are translated and harmonized adaptations, not byte-identical pilot files.

## Installer verification
From resource-governance run `python3 test_governance.py -v`. Four tests use a temporary HOME and all three adapters; they cover installation, repetition, rollback, preservation of existing content, missing directories and symlink refusal. Do not run as root: tests will be skipped. This verifies file operations, not client rule activation.

## Policy documents

[AGENTS](AGENTS.md) · [TASK-PREFLIGHT](TASK-PREFLIGHT.md) · [RESOURCE-POLICY](RESOURCE-POLICY.md) · [EXECUTION-MATRIX](EXECUTION-MATRIX.md) · [EXECUTION-TRACE](EXECUTION-TRACE.md) · [RECOVERY-PROTOCOL](RECOVERY-PROTOCOL.md) · [RESOURCE-EVALUATION](RESOURCE-EVALUATION.md) · [profile.toml](profile.toml)
