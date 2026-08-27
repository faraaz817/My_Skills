---
name: better-way-reviewer
description: Evaluate user requests and propose a better approach by analyzing chat context, relevant repository code, and (when helpful) internet sources. Use when the user asks for "better way", "alternative", "improve", "refactor", or "is there a better approach?".
disable-model-invocation: true
---

# Better Way Reviewer

## Instructions
When invoked, follow this process:

1. **Restate the request** in 1-3 sentences, including the actual goal (not just the phrasing).
2. **Extract constraints and assumptions** from the chat context:
   - Intended outcome and success criteria
   - Known limitations (time, tech stack, performance, compatibility)
   - What the user has already tried or prefers
3. **Decide whether repo context is relevant**:
   - If the request mentions specific files, modules, frameworks, APIs, or patterns that likely exist in the repo, do a **targeted scan**.
   - Otherwise, avoid repo-wide searching and rely on the chat context.
3b. **Optionally consult the internet** (only when it’s likely to change the answer):
   - Prefer official docs, established style guides, and reputable technical write-ups.
   - Use results to compare approaches or confirm best practices.
4. **Gather targeted evidence from the repo** (only what you need):
   - Identify existing patterns (folder structure, conventions, shared utilities)
   - Locate the relevant entry points (configs, main modules, interfaces/types)
   - Use `rg` searches for key terms from the request (prefer narrow queries)
5. **Recommend a better approach**:
   - Provide a **recommended** option and 1-2 alternatives if meaningful.
   - For each option, include: pros, cons, risks, estimated effort, and expected impact (maintainability, performance, correctness).
6. **Handle missing information**:
   - If the best recommendation depends on a detail not present in chat/context, ask **one** clarifying question.

## Output format
Start with:

Verdict: <recommended approach in one sentence>

Then use these sections:
- Better approach: <what to do>
- Why: <reasoning grounded in chat + targeted repo findings>
- Trade-offs: <what you give up / risks / complexity>
- Open questions (if any): <only if you asked one>

