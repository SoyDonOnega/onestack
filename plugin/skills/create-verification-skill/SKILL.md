---
name: create-verification-skill
description: "Only when the user types /create-verification-skill or asks for the create-verification-skill skill by name, never on your own initiative. Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. Use for /create-verification-skill, \"make a control skill for this repo\", or when a project has no scripted way to prove UI/CLI/service behavior."
---

The full skill is in the pstack library at `${CLAUDE_SKILL_DIR}/../../skill-data/pstack`, which is not installed as a plugin. First read the Claude Code adapter, `${CLAUDE_SKILL_DIR}/../../skill-data/pstack/docs/harness/claude-code.md`, once per session: it maps the Cursor names in pstack skills to Claude Code. Then read `${CLAUDE_SKILL_DIR}/../../skill-data/pstack/skills/create-verification-skill/SKILL.md` and follow it for the user's request. Resolve every relative path from that file's folder.

What changes because pstack is a library here:

- `<pstack>` in the Claude Code adapter means `${CLAUDE_SKILL_DIR}/../../skill-data/pstack`. Write it as an absolute path in every subagent brief.
- Run any other pstack skill by reading `${CLAUDE_SKILL_DIR}/../../skill-data/pstack/skills/<name>/SKILL.md`. Only `/poteto-mode`, `/create-verification-skill`, `/reframe` and `/in-your-own-words` exist as commands, so never tell the user to type another one or a `/pstack:` name.
- The agent types `pstack:poteto-agent` and `pstack:comment-sicko` do not exist. Spawn `general-purpose` and tell it to first read `${CLAUDE_SKILL_DIR}/../../skill-data/pstack/agents/poteto-agent.md` or `${CLAUDE_SKILL_DIR}/../../skill-data/pstack/agents/comment-sicko.md`.
- The `cursor-team-kit` plugin is not installed. Skip its steps with one line that says so.
