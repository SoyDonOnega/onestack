# toolkit

Agent skill `/toolkit`: before a task starts, work out how a field-leading professional would do it — the techniques and tools they use — and get a ranked toolkit for the task.

## What it does

- **Default approach** — how the agent would do the task without the skill and what the project already has in place, each point backed by evidence from the session or the files.
- **Top level** — 5–8 techniques taken from real exemplars (published methods, standards, official guidance, public repos) that were searched and read, each with its tool, outside judge, source and criteria for levels 0–3.
- **Gaps** — the default approach scored 0–3 against each technique.
- **Errors found** — defects spotted while reading the context, with `file:line`, reproduction and confidence.
- **Critic** — an isolated subagent checks sources, tools, scores, errors and toolkit before the report is shown.
- **Toolkit** — 3–5 techniques ranked by impact and effort, each with how to use it in this task, prerequisite, cost (free route first), what the default would do instead and outside judge; plus what not to copy at this scale.
- **`+range`** — optional: methods borrowed from other fields, including an adversarial one.

It shows the report and stops: you start the task with the toolkit, change it or drop it. Legal or tax work is judged against primary sources.

The outside-judge idea comes from Felix Rieseberg, [How to be more ambitious: A tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) (13 October 2026).

## Usage

```text
/toolkit                                  # the task asked for last in this session
/toolkit the quarterly VAT filing
/toolkit +range migrate the pipeline in src/pipeline/
```

Output (in the input's language): Reviewer note → Errors found → Toolkit → Top level → Gaps → Default approach → What not to copy → Sources → "Start with this toolkit? (yes / item N / change … / no)".

## Install

Copy this folder as `<skills dir>/toolkit/`.

## Requirements

Web search and isolated subagents in the harness.

## Layout

- `SKILL.md` — the skill.
- `agents/toolkit-critic.md` — contract for the isolated critic.

## License

MIT — see `LICENSE`.
