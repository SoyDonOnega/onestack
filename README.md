<h1><img src="docs/logo.png" alt="" width="40" height="40" align="top"> OneStack</h1>

The 28 skills I use with Claude Code: what each one does, when to use it and how they work together. This repo holds the guide and a copy of every skill, updated automatically. The skills by other people keep [their licenses](licenses).

## Basics

- **A skill is a folder of instructions** that Claude reads when it needs them. They are installed in `~/.claude/skills` and work in every project.
- **They also work as a plugin**, for Claude on the web, on the phone and in the cloud: see [Install as a plugin](#install-as-a-plugin).
- **26 run only when you type them.** Write `/` and the name. They add nothing to a conversation until then.
- **2 also start by themselves:** `babysit-pr` when you ask Claude to watch a PR and `leaving-pr-comments` when Claude comments on GitHub.
- **Most work needs very few.** For a small change, write the request and add `/full-send`: it also builds.

| Stage | Skills |
|---|---|
| [Clarify and decide](#clarify-and-decide) | `in-your-own-words` · `reframe` · `inspo` · `grill-me` · `mybad` · `toolkit` · `prototype` |
| [Build and debug](#build-and-debug) | `poteto-mode` · `diagnosing-bugs` · `create-verification-skill` · `wizard` · `deslop-ui` |
| [Review](#review) | `code-review` · `blast-radius` · `property-based-testing` · `break-ui` · `fresh-eyes` |
| [Ship](#ship) | `full-send` · `full-stop` · `babysit-pr` · `leaving-pr-comments` |
| [Resume, hand over and learn](#resume-hand-over-and-learn) | `catch-up` · `handoff` · `retro` |
| [Content](#content) | `motion` · `jaleo` |
| [Workspaces](#workspaces) | `kanvas` · `naveta` |

## Flows by situation

**Build** means asking Claude in a normal conversation. **Reviews only report:** say what to fix before going on to `/full-send`.

| Situation | Order |
|---|---|
| **Small change** | the request with `/full-send`, which also builds it |
| **Change to look at before merging** | the request with `/full-stop` → `/code-review` → merge it yourself |
| **New feature** | `/inspo` → `/grill-me` → `/prototype` → build → `/code-review` → `/full-send` |
| **Important bet** | `/grill-me` → `/mybad` → `/toolkit` → build |
| **Feature that saves data** | `/grill-me` → `/fresh-eyes plan` → build → `/fresh-eyes diff` → `/full-send` |
| **Hard bug** | `/diagnosing-bugs` → `/blast-radius` → `/full-send` → `/retro` |
| **New screen** | `/prototype` → build → `/deslop-ui` → `/break-ui` → "fix all" → `/full-send` |
| **Calculations, amounts or data imports** | build → `/property-based-testing` → `/blast-radius` → `/full-send` |
| **Large or hard work** | `/grill-me` → `/poteto-mode` |
| **New project** | `/wizard` if there are keys or dashboards → `/create-verification-skill` once the app starts |
| **Old thread** | `/catch-up` in that thread |
| **Move to another session** | `/handoff` → open a session with that document |
| **Video** | `/motion` → export the MP4 → `/jaleo` |

## Skill reference

Each name links to its files.

### Clarify and decide

Before any code. Pick one or two, not all of them.

| Skill | What it does | Use it when | Watch out | Source |
|---|---|---|---|---|
| [`/in-your-own-words`](skills/in-your-own-words) | Claude restates what it thinks you want and which problem you are solving | The request is short, vague or easy to misread | If there are real decisions, use `/grill-me` | [pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words) |
| [`/reframe`](skills/reframe) | Teaches the expert terms for what you are building, borrows terms from nearby fields and rewrites your description with them | You can describe the idea but do not know what it is called | It gives words, not a method: for that, `/toolkit` | [pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/reframe) |
| [`/inspo`](skills/inspo) | Finds similar GitHub repos, projects and X posts and explains how each one helps | You suspect somebody has already built it | It uses a paid API if there is an xAI key. `--x script` and `--x browser` are free | One |
| [`/grill-me`](skills/grill-me) | Interviews you in rounds, with a recommended answer for every question | A plan has open decisions | Too much for a small and obvious change | [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) |
| [`/mybad`](skills/mybad) | Tries to prove you wrong with data, using an isolated subagent that looks for contrary evidence | A decision is expensive to undo or rests on a claim nobody has checked | Not for questions of taste | One |
| [`/toolkit`](skills/toolkit) | Works out how a leading professional would do the task and compares it with what Claude would do by default | You are new to the field or want better than the default approach | It waits for your OK before any work | One |
| [`/prototype`](skills/prototype) | Builds one HTML file with five different versions of a feature inside a working replica of your app | You need to see or click the idea to decide | Screens only, not rules or states. It may capture your whole screen: close private windows. It changes the project only if you ask | One, based on [Matt Pocock's](https://github.com/mattpocock/skills/tree/main/skills/engineering/prototype) |

### Build and debug

Most work needs none of these: a normal conversation is enough.

| Skill | What it does | Use it when | Watch out | Source |
|---|---|---|---|---|
| [`/poteto-mode`](skills/poteto-mode) | Picks a playbook for the task, splits the work between subagents and verifies the result | The task is large or hard enough to pay for it | It uses the most quota, opens PRs, may write in chats and tickets and some of its playbooks merge. Limit it: "subagents with Sonnet", "publish and merge nothing without my OK". Not together with `/full-send` | [pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/poteto-mode) |
| [`/diagnosing-bugs`](skills/diagnosing-bugs) | Makes Claude build a reliable way to reproduce the bug before looking for its cause | A bug resists, comes and goes or is a slowdown | Not needed when the cause is clear | [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) |
| [`/create-verification-skill`](skills/create-verification-skill) | Creates a skill inside the project that drives the app the way a user does | A project has no scripted way to prove that it works | Once per project, when the app already starts | [pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/create-verification-skill) |
| [`/wizard`](skills/wizard) | Writes a script that walks you through steps only you can do: keys, dashboards, one-off migrations | A setup has manual steps in several websites | Not for steps that Claude can do itself | [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills/engineering/wizard) |
| [`/deslop-ui`](skills/deslop-ui) | Removes what makes a screen look AI-generated: extra text, borders, badges, decoration and inconsistent details | A screen works but feels busy or generic | It shows one canvas with the before and after of every screen and waits for your OK before it changes anything. It cleans up and does not look for a new visual style. To test it with difficult data, `/break-ui` | [Grant Evans](https://github.com/gwevans/skills/tree/main/skills/deslop-ui) |

### Review

`/code-review` is the default. Add the others according to what the change touches.

| Skill | What it does | Use it when | Watch out | Source |
|---|---|---|---|---|
| [`/code-review`](skills/code-review) | Runs two reviewers in parallel: one checks the repo standards, the other checks the change against what was asked | A change matters and you are about to ship it | Give it the starting point and the plan, for example `/code-review main plan.md`: without a written plan it checks only the standards. It reports and does not fix. It does not look for data failures: that is `/fresh-eyes` | [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review) |
| [`/fresh-eyes`](skills/fresh-eyes) | Gives a plan or a change to a reviewer that has not seen the conversation, to look for real failures | A feature saves data, converts data or has several states | About 100,000 Sonnet tokens per review in a real project. Not for small fixes | One, adapted from [Google's EGM](https://github.com/google/elephant-goldfish-model) |
| [`/blast-radius`](skills/blast-radius) | Looks for what the change breaks elsewhere and proves the key safety fact by running code | A small diff touches shared code, stored data or a public format | Not worth it for an isolated change | [pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/blast-radius) |
| [`/property-based-testing`](skills/property-based-testing) | Tests a rule against many generated inputs instead of a few examples | Calculations, amounts, parsers, imports, sorting or validation | Not for screens or code without a clear rule | [Trail of Bits](https://github.com/trailofbits/skills/tree/main/plugins/property-based-testing) |
| [`/break-ui`](skills/break-ui) | Fills a screen with the worst realistic data: long names, empty lists, missing fields, huge numbers | A screen looks right with demo data | It judges resistance, not design. It fixes only when you ask | [Emil Kowalski](https://github.com/emilkowalski/skills/tree/main/skills/break-ui) |

### Ship

`/full-send` is the standard way to deliver.

| Skill | What it does | Use it when | Watch out | Source |
|---|---|---|---|---|
| [`/full-send`](skills/full-send) | Builds or finishes the change, proves it, opens the PR, watches it and merges it without asking | You trust the change to merge without looking at it | It merges without asking and with no independent review. If the change matters, run `/code-review` before it | [tstack](https://github.com/t3dotgg/tstack/tree/main/skills/full-send) |
| [`/full-stop`](skills/full-stop) | Does the same as `/full-send` but stops with the PR ready. It never merges | You want the last look | Not in repos with a merge queue: it takes the PR out of the queue | [tstack](https://github.com/t3dotgg/tstack/tree/main/skills/full-stop) |
| [`babysit-pr`](skills/babysit-pr) | Watches checks and reviews on a PR and fixes the findings that are real | A PR is open and waiting | It pushes fixes, replies in your name and resolves threads. It merges only if you ask. If a bot other than Greptile or Macroscope must review, name it. A repo without checks does not count as green | [tstack](https://github.com/t3dotgg/tstack/tree/main/skills/babysit-pr) |
| [`leaving-pr-comments`](skills/leaving-pr-comments) | Adds a note to every GitHub comment saying that an AI wrote it on your behalf | Claude comments on GitHub | `babysit-pr` and `/catch-up` need it | [tstack](https://github.com/t3dotgg/tstack/tree/main/skills/leaving-pr-comments) |

### Resume, hand over and learn

For the time between sessions.

| Skill | What it does | Use it when | Watch out | Source |
|---|---|---|---|---|
| [`/catch-up`](skills/catch-up) | Checks an old thread against the current code and tells you where it stands or closes it if it is no longer needed | You return to a thread after days | It can close your own PRs, force-push the branch and comment on a teammate's PR | [tstack](https://github.com/t3dotgg/tstack/tree/main/skills/catch-up) |
| [`/handoff`](skills/handoff) | Condenses the conversation into a document for another agent | You want to continue in a clean session | It saves in the temporary folder, which is cleaned automatically: give it another path to keep the document | [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) |
| [`/retro`](skills/retro) | Reviews the session and proposes better checks, rules and instructions | Something cost more than it should | Run it in the same session, at the end | [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills/engineering/retro) |

### Content

Video first, sound after.

| Skill | What it does | Use it when | Watch out | Source |
|---|---|---|---|---|
| [`/motion`](skills/motion) | Turns a topic into an explainer video with sources and optional voice | A process, rule or idea is easier to watch than to read | With voice, it sends the script to Microsoft. For private topics ask for the Mac voice | One |
| [`/jaleo`](skills/jaleo) | Adds sound effects and music to a finished video, with one sound per meaning | The picture is final | The result is a new file, `<video>-jaleo`, without the audio the video already had. With narration, ask it to include the voice | One |

### Workspaces

They open something beside the conversation.

| Skill | What it does | Use it when | Watch out | Source |
|---|---|---|---|---|
| [`/kanvas`](skills/kanvas) | Opens the project board and turns on Kanvas mode in this thread | You want to work from the board | It stays on in the thread until you say otherwise | Comes with Kanvas |
| [`/naveta`](skills/naveta) | Opens your notes as editable pages next to the chat | You want to read or edit notes while you talk to Claude | It needs Naveta: run `/naveta setup` the first time | One, from [Naveta](https://github.com/SoyDonOnega/naveta) |

## Requirements

| Needs | Skills |
|---|---|
| `gh`, signed in | `/full-send`, `/full-stop`, `/catch-up`, `babysit-pr`, `leaving-pr-comments`, `/inspo`, `/code-review`, `/poteto-mode`, `/wizard` for GitHub secrets |
| Python 3 | `babysit-pr`, `/jaleo`, `/prototype` |
| Node 20 | `/motion`, `/naveta` |
| `ffmpeg` | `/jaleo`, `/motion` when exporting to MP4 |
| `uv` | `/motion` with voice, `/inspo --x script`, which also needs Chrome signed in to X |
| `bun` | The PR watcher of `/poteto-mode` |
| The `kanvas` command | `/kanvas` |

## Maintenance

### Add, change or remove a skill

1. Check that no other skill here already does the same.
2. Copy its folder to `~/.claude/skills/<name>`. To remove one, move it to `~/.claude/skills-archivo`.
3. Add `disable-model-invocation: true` to its `SKILL.md` if it must run only when typed.
4. Before removing one, check who needs it: `/full-send` and `/full-stop` use `babysit-pr`, which uses `leaving-pr-comments`, as `/catch-up` does. `/poteto-mode`, `/create-verification-skill` and `/blast-radius` use pstack, a set of skills stored in [`skill-data`](skill-data/pstack).
5. Update this README and commit it. A new skill is published only once it has a row here.

### Copy and restore

Edit skills in `~/.claude/skills`, never here. [`sync.sh`](sync.sh) copies them to this repo every hour and overwrites `skills/`. On a new Mac:

```bash
git clone https://github.com/SoyDonOnega/onestack ~/src/onestack && ~/src/onestack/restore.sh
```

It does not replace skills already on that Mac.

### Install as a plugin

This repo is also a plugin marketplace, so the skills reach a Claude account and not only a Mac. In [Customize > Plugins](https://claude.ai/customize/plugins) choose **Add > Add marketplace**, type `SoyDonOnega/onestack`, add the `onestack` plugin and turn on **Sync automatically**. As a plugin, each command carries its name: `/onestack:full-send`.

[`build_plugin.py`](build_plugin.py) generates [`plugin`](plugin) from `skills` and `skill-data`, and `sync.sh` runs it on every copy. Never edit `plugin`. Skills that need something on the Mac, such as `/kanvas` and `/naveta`, do not work in the cloud.

`disable-model-invocation: true` hides a skill from Claude, and in claude.ai projects Claude is the one that starts it, even when you type the command. The plugin replaces that line with a sentence in the description: only when you name the skill. So in the plugin all 28 appear in Claude's list, and the rule is an instruction rather than a lock. On the Mac nothing changes.

### New versions

Third-party skills do not update by themselves. [`sources.json`](sources.json) holds the version copied of each one. Once a week [`updates.py`](updates.py) compares it with the original, writes the result in [`UPDATES.md`](UPDATES.md) and shows a notification if there is something new. It installs nothing. After updating a skill, change its commit in `sources.json`.

## Local changes

Copying a skill again from its source loses these changes, so they must be repeated:

| Skill | Change |
|---|---|
| `/full-send`, `/full-stop`, `/catch-up`, `/wizard`, `/code-review`, `/diagnosing-bugs`, `/property-based-testing`, `/break-ui`, `/deslop-ui` | `disable-model-invocation: true`, so that they run only when typed |
| `babysit-pr` | `pr-wait` accepts `--reviewer`, `--grace` and `--timeout` and no longer waits forever |
| `/grill-me` | Includes `grilling`, the skill it depends on |
| `/retro` | Includes `writing-for-agents`, the skill it depends on |
| `/code-review` | Uses GitHub issues unless told otherwise, without Matt's setup |
| `/poteto-mode`, `/create-verification-skill` | Short files that read the pstack library |
| `/blast-radius` | Says where to find the four pstack skills it mentions |
| `/break-ui` | No longer recommends two skills that are not installed |
| `/deslop-ui` | Adds rules from [gokhan's "How to unslop your UI" videos](https://x.com/gkurttech/status/2137095387035128179) and their replies, an accessibility section and visible help in forms. It changes nothing on a screen that is already fine. Before touching an existing screen it shows a before and after canvas and waits for approval |
