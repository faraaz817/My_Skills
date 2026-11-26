---
name: keep-track
description: >-
  Create or continue a repo-root progress.md that tracks learning sessions:
  checklist of lessons, baseline, and a running log of what landed and what is
  still open. Use when the user invokes keep-track, asks to track learning
  progress, resume a learning path, or maintain progress.md while studying a
  codebase or course repo.
disable-model-invocation: true
---

# Keep Track

Maintain a single `progress.md` at the **repository root** so learning can pause and resume without losing place.

## When invoked

1. Look for `progress.md` at the repo root (or a path the user names).
2. **Missing** → create it (Creation workflow), then start teaching/practice from the first open item.
3. **Present** → read it fully (Resume workflow), orient the user in 2–4 sentences, continue from the open item.

Do not create a second progress file. Do not replace an existing log.

## Creation workflow

1. Scan the repo for the learning path (README contents, `examples/`, `lab.md`, numbered lessons, course outline).
2. Ask briefly only if the goal is unclear: what they already know, where they are stuck, what “done” means.
3. Write `progress.md` using the structure in [template.md](template.md).
4. Mark the first lesson `(in progress)`. Append a `### Session N` log line with the baseline.
5. Begin the lesson (pair with socratic-tutor when the user wants teaching through questions).

## Resume workflow

1. Read `progress.md` — especially **Lessons** checkboxes and the end of **Log**.
2. Tell the user: last completed item, current `(in progress)` item, and the open question or next step from the log.
3. Continue from that open step. Do not restart completed lessons unless they ask.
4. If they return after a break, add a new `### Session N` heading before new log lines.

## Updating progress.md

Update the file as understanding moves — not only at session end.

| Event | Update |
|---|---|
| Lesson starts | Mark `(in progress)` on that checklist line |
| Lesson done | `[x]`, clear `(in progress)`, point next lesson at `(in progress)` |
| User shows understanding | Short log note of what they said back correctly |
| Misconception corrected | Log the wrong idea and the fix in one line |
| Side quest / digression | Log it; return to the open lesson afterward |
| New session after a break | New `### Session N` under **Log** |

### Log style

- Append-only under the current session. Do not rewrite history.
- Dense but readable: what landed, what is still open, one line per beat.
- Prefer: `Said X. Correcting Y. Next: Z.`
- Keep checklist and log in sync with reality.

### Checklist style

```markdown
- [x] 1. Title — `path/to/example`
- [ ] 2. Title — `path/to/example` (in progress)
- [ ] 3. Title — `path/to/example`
```

Only one `(in progress)` at a time.

## Teaching posture while tracking

- One idea at a time; check understanding before advancing the checklist.
- When confused, stay on the same lesson — log the doubt, do not mark complete.
- Paste or cite the relevant example code when they ask what is going on or after a long break.
- Goal of the tracker: resume cold without relying on chat history.

## Anti-patterns

- Do not mark a lesson complete because it was explained — wait until they show it.
- Do not delete or compress old session logs unless the user asks.
- Do not put secrets, credentials, or huge code dumps in `progress.md`.
- Do not invent lessons that are not in the repo; derive the list from the material.

## Example invoke lines

- `/keep-track`
- `keep-track — resume where I left off`
- `keep-track and teach me the next lesson`
