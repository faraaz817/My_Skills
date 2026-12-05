# progress.md template

Use this shape when creating a new file. Fill from the repo’s actual lessons.

```markdown
# Learning progress

[One or two sentences: what this repo/course covers, and the learner’s goal.]

## Where you started

- [Baseline: what they already know]
- [Stuck point, or “doubts as they show up”]
- Practice: hands-on. Do the task first, then explain what you saw. One idea at a time.

## Lessons

**Smart lessons:** this list is a starting map, not a fixed plan. It changes with what you show in each task:

| What you show | How the lesson adapts |
|---|---|
| You already know it | One quick task to confirm, then move ahead |
| You get it | Mark it done, with an optional stretch task |
| You partly get it | Add a smaller task on the missing piece |
| You are stuck | Split into smaller steps or try a different angle |
| You ask something new | Add it as a sub-section, or note it for later |

Lessons and sub-sections can be added, merged, reordered or skipped. Each change is logged with its reason. Skipped lessons are noted as skipped, not marked done.

A lesson is done when you have completed a hands-on task and explained the result in your own words.

- [ ] 1. [Lesson title] — `[path]` (in progress)
  - 1.1 [Sub-section]
  - 1.2 [Sub-section]
  - Hands-on: [practical task using the repo material]
- [ ] 2. [Lesson title] — `[path]`
  - 2.1 [Sub-section]
  - Hands-on: [task]
- [ ] … 
- [ ] Lab: [lab title] — `[path]`   # if the repo has a lab

## Log

### Session 1

Baseline recorded. Approach: hands-on, adaptive lessons. Starting lesson 1: [first task in one sentence].
```

## After updates (shape to preserve)

```markdown
## Lessons

- [x] 1. …
- [ ] 2. … (in progress)
  - 2.1 …
  - 2.2 … (added after the task in 2.1)
  - Hands-on: …
- [ ] 3. … (skipped)

## Log

### Session 1

…earlier beats…
Did X. Said Y. Altered lesson 2: added 2.2 because Z. Next: …

### Session 2

Returned after a break. Log analysis: …. Resume at lesson N: [open task or next step].
```
