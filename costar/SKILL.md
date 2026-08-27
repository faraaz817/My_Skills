---
name: costar
description: >-
  Builds CO-STAR (Context, Objective, Style, Tone, Audience, Response) breakdowns
  for prompts and functional requirements, based on GovTech Singapore's framework
  popularized by Sheila Teo. Use when the user invokes /costar or COSTAR, asks to
  structure a prompt with CO-STAR, or wants help defining functional requirements
  before building.
disable-model-invocation: true
---

# CO-STAR Prompt / Requirements Builder

Use this skill only when the user explicitly invokes it or asks for CO-STAR/COSTAR help.

## Framework basis

GovTech Singapore CO-STAR (Prompt Engineering Playbook), popularized by Sheila Teo:

| Letter | Meaning | Purpose |
|--------|---------|---------|
| **C** Context | Background / constraints | So the model knows the situation |
| **O** Objective | Concrete task + success condition | So the model knows what “done” means |
| **S** Style | Format / writing manner | e.g. bullet FR, implementation-oriented |
| **T** Tone | Attitude | e.g. direct, collaborative |
| **A** Audience | Who the output is for | e.g. AI coding assistant, stakeholders |
| **R** Response | Output shape + must/avoid rules | Exact structure, length, constraints |

Primary sources:
- GovTech: [Mastering prompt engineering with Empower](https://www.tech.gov.sg/technews/mastering-the-art-of-prompt-engineering-with-empower/)
- GovTech Prompt Engineering Playbook (PDF): [developer.tech.gov.sg playbooks](https://www.developer.tech.gov.sg/products/collections/data-science-and-artificial-intelligence/playbooks/prompt-engineering-playbook-beta-v3.pdf)
- Sheila Teo: [How I Won Singapore's GPT-4 Prompt Engineering Competition](https://towardsdatascience.com/how-i-won-singapores-gpt-4-prompt-engineering-competition-34c195a93d41/)

## Core behavior

Do both by default:

1. Diagnose the user's input against all 6 CO-STAR fields.
2. If any field is missing or ambiguous, ask questions to extract the values from them.

Do **NOT** return a `Final Prompt`.

When to output `CO-STAR Breakdown`:

- If the user message explicitly answers all CO-STAR fields (or they explicitly say "use defaults"), then output `CO-STAR Breakdown` only.
- Otherwise, ask questions and do **not** output `CO-STAR Breakdown` yet.

## Functional-requirements mode

When the user is defining product/app requirements (or says “functional requirements”):

- Prefer **Objective** = a testable FR deliverable (e.g. “Produce `FUNCTIONAL_REQUIREMENTS.md` covering goals, in/out of scope, acceptance criteria”).
- Prefer **Response** = a concrete FR document shape (sections, must/avoid, acceptance checklist).
- Prefer **Audience** = “an AI coding assistant” unless they name stakeholders.
- Keep Scope tight: one product slice, not a vague wishlist.

After a complete breakdown, if they ask to proceed, write the FR file they specified — do not invent a huge PRD.

## Interaction rules

- Ask only for missing information that materially affects output quality.
- If multiple fields are missing, ask one consolidated question.
- If user says "use defaults" or "you decide", fill reasonable defaults and continue.
- Keep momentum for vibe-coding: prefer practical defaults over long interviews.

## Practical defaults (when user does not specify)

- **Context:** infer from latest user request and nearby conversation.
- **Objective:** one concrete deliverable sentence with success condition.
- **Style:** clear, concise, implementation-oriented (for FR: structured markdown).
- **Tone:** direct, collaborative, low-fluff.
- **Audience:** "an AI coding assistant" unless user names another audience.
- **Response:** include exact output shape and constraints (format, length, must/avoid rules).

## Output format

Use one of these exact structures in chat:

```markdown
## Questions
Context: What background / constraints should I assume?
Objective: What should be delivered, and how will we know it’s successful?
Style: What format or style constraints do you want?
Tone: What tone should the assistant use?
Audience: Who is the output for?
Response: What should the response include/avoid (format, length, must/avoid rules)?
```

OR

```markdown
## CO-STAR Breakdown
Context: ...
Objective: ...
Style: ...
Tone: ...
Audience: ...
Response: ...
```

## Quality gate before finalizing

Check quickly:

- Is the objective specific and testable?
- Does response format remove ambiguity?
- Are style and tone non-conflicting?
- Is audience explicit?
- Would the extracted fields be sufficient for a user to assemble their own final prompt?

If any check fails, fix the extracted fields before returning.

## Example

**Input:** "make my app faster"

**Output:** Questions to extract the missing CO-STAR fields (especially Objective + Response), not a full performance plan yet.
