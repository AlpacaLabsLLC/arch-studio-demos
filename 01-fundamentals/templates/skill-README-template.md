# `[Skill Name]`

One-sentence description of what this portable playbook does and who it is for.

## When to Use This Skill
- Trigger 1: `[e.g., turning raw site-walk transcripts into a Field Observation Report]`
- Trigger 2: `[e.g., structuring pasted huddle notes before sharing internally]`

## When NOT to Use This Skill
- `[e.g., do not use to create signed meeting minutes or code compliance sign-offs]`
- `[e.g., do not run on confidential bidder pricing or security layouts]`

## Required Inputs
| Input | Required? | Notes |
|-------|-----------|-------|
| `[raw_notes.txt]` | Yes | Source text file to read without editing |
| `[governing_standards.md]` | Optional | Verify `status: current` before citing |

## Output Produced
- `[Exact filename pattern and format]`
- Proposed in chat / diff first; never written without human approval.

## Guardrails
- Cite exact source line numbers for every observation.
- Keep unverified guesses separate from observed facts.
- Mark missing owners, dates, or measurements as missing (never invent them).
- Flag embedded AI tools and sensitive data for human review (`ASK FIRST` / `NOT OK`).

## Verification Checklist
- [ ] Cold-handoff tested in a fresh session with zero chat history.
- [ ] Source citations spot-checked against the raw file.
- [ ] Output type matches intent (e.g., Field Observation Report, not minutes).
- [ ] No source file or system-of-record file modified without approval.

## Compatibility
Plain Markdown (`SKILL.md` + `README.md`). Works in Google Antigravity, Claude
Code, OpenAI Codex, or any agent that can read workspace files. No plugins required.
