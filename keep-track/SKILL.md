---
name: keep-track
description: >-
  Create or continue a repo-root progress.md that tracks hands-on, adaptive
  learning sessions: an indexed lesson map with sub-sections, a baseline, and a
  running log that is analysed to reshape the lessons. Use when the user invokes
  keep-track, asks to track learning progress, resume a learning path, or
  maintain progress.md while studying a codebase or course repo.
disable-model-invocation: true
---

# Keep Track

Maintain a single `progress.md` at the **repository root** so learning can pause and resume without losing place.

Learning is **hands-on** (do first, then explain) and lessons are **smart**: a starting map that changes with what the learner shows, not a fixed plan.

## When invoked

1. Look for `progress.md` at the repo root (or a path the user names).
2. **Missing** → create it (Creation workflow), then start the first open hands-on task.
3. **Present** → read it fully (Resume workflow), orient the user in 2–4 sentences, continue from the open item.

Do not create a second progress file. Do not replace an existing log.

## Creation workflow

1. Scan the repo for the learning path (README contents, `examples/`, `lab.md`, numbered lessons, course outline).
2. Review the material as you go (see Content review).
3. Ask briefly only if the goal is unclear: what they already know, where they are stuck, what “done” means.
4. Write `progress.md` using the structure in [template.md](template.md): an indexed lesson list, each lesson with numbered sub-sections and one hands-on task.
5. Mark the first lesson `(in progress)`. Append a `### Session N` log line with the baseline and the hands-on approach.
6. Give the first hands-on task (pair with socratic-tutor when the user wants teaching through questions).

## Resume workflow

1. Read `progress.md` — especially **Lessons** checkboxes and the end of **Log**.
2. Analyse the log and adapt the open and upcoming lessons (see Smart lessons).
3. Tell the user: last completed item, current `(in progress)` item, and the open task or next step from the log.
4. Continue from that open step. Do not restart completed lessons unless they ask.
5. If they return after a break, add a new `### Session N` heading before new log lines.

## Hands-on learning

- Every lesson has a practical task: use the real data, code or app from the repo.
- The learner does the task first, then explains what they saw. Explain after they have tried.
- Where useful, ask them to predict a result before checking it.
- Tasks should work on a copy of any data file, not the original.
- Check that a task is actually possible with the material before giving it.

## Smart lessons

The lesson list is a starting map. Analyse the log and each task result, then adapt:

| What the learner shows | How the lesson adapts |
|---|---|
| Already knows it | One quick task to confirm, then move ahead |
| Gets it | Mark done, offer an optional stretch task |
| Partly gets it | Add a smaller task on the missing piece |
| Is stuck | Split into smaller steps or try a different angle |
| Asks something new | Add it as a sub-section, or note it for later |

- Lessons and sub-sections can be added, merged, reordered or skipped.
- Log every change with its reason.
- Mark skipped lessons `(skipped)` and leave them unchecked.
- Tie additions to the repo material or to the learner's own question.

## Content review

- Verify facts and numbers against the source files before building lessons on them.
- Report errors or misleading wording, and say what you could not check.
- Feed findings into the affected sub-sections.
- Ask before editing course files; `progress.md` is the only file this skill changes on its own.

## Updating progress.md

Update the file as understanding moves — not only at session end.

| Event | Update |
|---|---|
| Lesson starts | Mark `(in progress)` on that checklist line |
| Lesson done | `[x]`, clear `(in progress)`, point next lesson at `(in progress)` |
| User shows understanding | Short log note of what they did and said back correctly |
| Misconception corrected | Log the wrong idea and the fix in one line |
| Lesson adapted | Edit the lesson list; log what changed and why |
| User states how they want to learn | Log it and apply it to the lessons |
| Content review | Log what was checked and what changed |
| Side quest / digression | Log it; return to the open lesson afterward |
| New session after a break | New `### Session N` under **Log** |

### Log style

- Append-only under the current session. Do not rewrite history.
- Dense but readable: what landed, what is still open, one line per beat.
- Prefer: `Did X. Said Y. Altered Z because W. Next: V.`
- Keep checklist and log in sync with reality.

### Lesson index style

```markdown
- [x] 1. Title — `path/to/example`
  - 1.1 Sub-section
  - 1.2 Sub-section
  - Hands-on: task
- [ ] 2. Title — `path/to/example` (in progress)
  - 2.1 Sub-section
  - Hands-on: task
```

Only one `(in progress)` at a time.

## Teaching posture while tracking

- Big picture first, then one small chunk at a time. Keep replies short and go deeper when asked.
- One idea at a time; check understanding before advancing the checklist.
- When confused, stay on the same lesson — log the doubt, do not mark complete.
- Paste or cite the relevant example code when they ask what is going on or after a long break.
- Goal of the tracker: resume cold without relying on chat history.

## Anti-patterns

- Do not mark a lesson complete because it was explained — wait until they have done a task and explained the result.
- Do not treat the lesson list as fixed.
- Do not delete or compress old session logs unless the user asks.
- Do not put secrets, credentials, or huge code dumps in `progress.md`.
- Do not invent lessons unrelated to the repo material or the learner's questions.

## Example invoke lines

- `/keep-track`
- `keep-track — resume where I left off`
- `keep-track and give me the next hands-on task`
