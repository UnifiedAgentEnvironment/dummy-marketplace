# Unified Agent Environment demo Marketplace

This local Marketplace uses `uae@v2` catalogs and profiles. It demonstrates profiles, native plugins, skills, agent defaults, and hook visibility for the Lane Five Bowling Scorecard.

The catalog is stored in `.agentenv/marketplace.yaml`.

## AgentEnv profiles

| Profile | Scope | Purpose |
| --- | --- | --- |
| `base` | Forced at repository root | Prints each of the 12 AI and 8 Git hook events with `BOWLING_PROFILE`, allows `git add`, and denies `git push`. |
| `react` | Optional, selected for `frontend/` | Frontend instructions and visible session start/stop hooks. |
| `playwright` | Optional, selected for `playwright/` | Browser-test instructions and visible session/post-tool hooks. Its path-only command rules are skipped. |
| `contributor` | Optional, selected at the repository root | Requests approval for the Claude Code `git commit` rule and asks before `git merge`. |

Command rules follow the framework's [command rules contract](https://github.com/UnifiedAgentEnvironment/framework/blob/main/docs/PROJECT-CONFIGURATION.md#command-rules).

The `java` example was removed. All hook messages are intentionally harmless and only print the event and environment value. Commands have Windows variants.

## Native plugin

`verbose-hooks` is available through both `.agents/plugins/marketplace.json` (Codex) and `.claude-plugin/marketplace.json` (Claude Code). It prints its lifecycle event and `BOWLING_PROFILE`; its commands make no changes and call no services. Native plugin hooks may require an explicit trust/review step in the agent host before they run.

## Skill

`skills/hello-world/SKILL.md` is a small example greeting skill. The project config selects it from this Marketplace as a standalone skill.

The forced `base` profile provides native Codex and Claude Code settings under `.agentenv/profiles/base/agents/`. Optional profiles keep their agent-specific instructions in their own `agents/` directories.
