---
name: toolkit
description: >-
  Only when the user types /toolkit or asks for the toolkit skill by name, never on your own initiative. Before work starts on a task, works out how a field-leading professional would do it:
  extracts the techniques and tools they use from real exemplars, compares them with the
  approach the agent would take by default, has an isolated critic check the result, and
  returns a ranked toolkit for this task, then waits for the user before any work starts.
  Use when the user runs /toolkit, optionally with the task about to start.
license: MIT
compatibility: Needs web search and the ability to spawn an isolated subagent.
argument-hint: "[+range] [task about to start]"
---

# Toolkit

Runs before a task starts. It shows how a field-leading professional would do this task: which techniques and tools they would use, and how far the agent's default approach is from them. It returns a ranked toolkit for the task. It does not start the work: it shows the report and waits for the user to start, change the toolkit or drop it.

Paths in this file are relative to the skill root (the folder that contains this SKILL.md).

## When invoked

1. **Fix the task.** No argument → the task the user asked for last in this session that has not started. Argument → that task. State what the task is, what the result is for and who uses it. Read only the context needed (session, files, repo). If the task is still unclear, ask once.
2. **Default approach.** List how the agent would do the task without this skill: steps, starting material, tools, checks. List what the project already has in place (tools, scripts, tests, data). Each item cites its evidence (file, line or session moment). What cannot be seen is marked unknown, never guessed. Defects found while reading (wrong output, crash, broken case) go to "Errors found" with `file:line`, how to reproduce and confidence; they are not techniques.
3. **Field and exemplars.** Name one or two fields (no more) whose professionals do this task. Search the web for 2–4 exemplars of top-level practice in each: published methodologies, standards, official guidance, public repos, books or talks by recognized teams. Read them. An exemplar that cannot be found and read does not count.
4. **Techniques and tools.** From the exemplars, extract 5–8 techniques that separate top-level work on this task from correct work. For each: the technique, the concrete tool or instrument (not vocabulary), the raw material it starts from, how it checks the result (the outside judge), its source, and criteria for levels 0–3 (0 not used · 1 partial · 2 solid · 3 as the exemplars). Score the default approach on each, citing the evidence from step 2.
5. **Critic.** Spawn an isolated subagent with only `agents/toolkit-critic.md`, the draft report, the exemplar links and the files cited in "Errors found". Apply its verdicts: drop or mark what it rejects, fix the scores it disputes with evidence, add its items to "What not to copy". One pass; do not argue with it in the thread.
6. **Toolkit.** Rank 3–5 techniques to use in this task by impact on the result from step 1 against effort. Each item: how to use it in this task (first concrete step), the prerequisite, the cost (free route first; paid marked), what the default approach would do instead (level and the concrete fact) and the outside judge that shows it worked.
7. **What not to copy.** Techniques that only pay off at another scale, budget or team size, with the reason.
8. **`+range`** (only if given). Restate the task as verbs; name the fields best at those verbs, including one adversarial field; bring in their methods or checks, never their voices. Add what enters the toolkit.
9. Produce the output and stop. Next turn:
   - **Yes / item N** → start the task with the whole toolkit or from item N, as normal work; for builds, show the proposal before building.
   - **Changes** → revise the report, show it again and ask again.
   - **No** → stop.

## Rules

- Techniques come from exemplars that were read, not from model memory. Every row in "Top level" links its source.
- Name people, firms or tools only when verified; otherwise describe the technique without a name. Never invent tools, versions, cases or citations. Keep verified fact apart from inference.
- No role-play: exemplars contribute methods and checks, never a voice or persona.
- Fit the toolkit to the user's scale; do not copy blindly.
- Free route first; mark what is paid.
- Every toolkit item has an outside judge. If none exists, say so and state the confidence of the item.
- Legal, tax or regulatory work: the outside judge is primary sources (legislation, case law, administrative rulings, official guidance), cited at claim level; aggressive positions are flagged, not hidden.
- Never start the task before the user confirms.
- Answer in the user's language.

## Output

```markdown
> Reviewer note — sources read · coverage (what of the task context was read) · web check (date, number of searches) · critic verdict · open flags

## Errors found     (omit if none)
- <defect> — file:line · how to reproduce · confidence

## Toolkit
1. <technique> — how to use it here · prerequisite · cost · default instead (level, fact) · judge
2. …

## Top level
| Technique | Source | How | Tool | Judge | Criteria 0–3 |

## Gaps
| Technique | Default approach (0–3, evidence) | Top level | Impact | Effort |

## Default approach
- …

## What not to copy
- …

## Range            (only with +range)
- …

## Sources
- …

---
Start with this toolkit? (yes / item N / change … / no)
```

Translate headings and the closing question into the user's language. In Spanish: Nota de revisión · Errores encontrados · Herramientas · Primer nivel · Diferencias · Enfoque por defecto · Qué no copiar · Alcance · Fuentes · "¿Empiezo con estas herramientas? (sí / el N / cambia … / no)".

## Resources

- `agents/toolkit-critic.md` — contract for the isolated critic of step 5.

## Harness notes

- Isolated subagent: Claude Code `Agent` tool with `subagent_type: "general-purpose"`; other harnesses: their subagent or task tool. Without subagents, run the critic as a separate pass that sees only its contract and inputs.
- Keep `agents/toolkit-critic.md` in this folder; never copy it into a harness agents folder (it would show in the slash menu).
