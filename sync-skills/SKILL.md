---
name: sync-skills
description: >-
  Judges which user skills on this machine are relevant to the current working
  repo, then copies missing ones into the project's .cursor/skills/ additively.
  Never deletes or overwrites existing project skill files. If a skill cannot be
  copied, writes a visible reference instead. Use when the user asks to sync
  skills, copy skills into the repo, pull relevant skills, or mirror personal
  skills into .cursor/skills.
disable-model-invocation: true
---

# Sync Skills

Make relevant user skills visible in the current working repo by copying them
into `.cursor/skills/`. Additive only.

## When this skill is active

Active only when the user pastes it, @-mentions it, or explicitly asks to sync /
copy / mirror skills into the project.

## Sources (scan these)

Copy from user-owned skill trees only:

- `~/.cursor/skills/`
- `~/.claude/skills/`

Do **not** copy from `~/.cursor/skills-cursor/` (Cursor-managed built-ins).
Do **not** treat `sync-skills` itself as a candidate unless the user asks for it.

A skill = a directory containing `SKILL.md`.

## Destination

`<repo-root>/.cursor/skills/<skill-name>/`

Create `.cursor/skills/` if missing.

## Workflow

1. **Resolve repo root** — workspace / git root of the current working folder.
2. **Inventory sources** — list every skill dir under the sources above (name + path + description from frontmatter).
3. **Read project context** (enough to judge, not a full audit):
   - existing `.cursor/skills/`
   - `INTENT.md`, `PLAN.md`, `README*` if present
   - stack signals (`package.json`, lockfiles, language folders, frameworks)
4. **Judge relevance** — keep only skills that clearly help this repo's work.
   - Include workflow skills (intent/plan/execute/status/etc.) when the repo
     already uses that workflow or has those artifacts.
   - Include domain skills when the stack or task matches the skill description.
   - Exclude unrelated domain skills and Cursor built-ins.
   - Prefer false negatives over dumping everything.
5. **Apply additively** for each selected skill (see rules below).
6. **Report** what was copied, skipped, referenced, and why (one short line each).

## Copy rules (additive)

For each selected skill named `<name>`:

| Situation | Action |
|-----------|--------|
| `.cursor/skills/<name>/` missing | Copy the whole skill directory (all files). |
| Folder exists, some source files missing in project | Copy **only missing files**. Do not overwrite existing files. |
| Folder exists and project already has the same files | Skip. Do not overwrite. |
| Copy fails (permissions, path issues, etc.) | Do not delete anything. Add a reference instead. |

Never delete files or folders under the project `.cursor/skills/`.
Never overwrite an existing project skill file, even if the source is newer.

Prefer full directory copies so the user can open and read the skill in-repo.

## Reference fallback

If a selected skill cannot be copied (or is intentionally not copied), ensure a
visible reference exists:

Create or update `.cursor/skills/SKILL_REFERENCES.md` with an entry:

```markdown
## <skill-name>
- Source: `<absolute-or-home-path-to-skill-dir>`
- Why relevant: <one line>
- Status: referenced only (not copied)
```

Do not remove existing entries from that file.

## Done criteria

- Relevant missing skills are present under `.cursor/skills/`
- No existing project skill content was deleted or overwritten
- Uncopyable selected skills are listed in `SKILL_REFERENCES.md`
- User gets a short summary of actions taken
