# Fundamentals Track: Lever House (14th Floor Commercial Fit-Out)

A standalone, six-exercise sandbox for architects, interior designers, project managers, and real-estate operators who want to build safe, verifiable AI habits on realistic messy project files before touching live client work.

No coding experience and no plugin setup are required. Exercises 1 through 5 run on plain Markdown and text files inside any desktop or CLI coding agent. Exercise 6 adds one zero-dependency Python check script so you can see where deterministic code beats prose.

This track mirrors ALPA's public [Three-Track AI Reading and Teaching Guide](https://alpa.llc/docs/ai-reading-and-teaching-guide/) and introduces the A0 to A4 Workflow Authority Ladder step by step.

---

## Quick Start

1. **Clone the repository** (or download it as a ZIP from GitHub).
2. **Open the sandbox folder** `01-fundamentals/sandbox/` as your workspace in one of these hosts:
   - **Google Antigravity App:** File > Open Folder > select `01-fundamentals/sandbox/`.
   - **Claude Desktop / Claude Code:** Open `01-fundamentals/sandbox/` as the working folder in Claude Code (or attach the files in a Claude Desktop project folder).
   - **OpenAI Codex Desktop / CLI:** Open `01-fundamentals/sandbox/` as the workspace folder.
3. **Keep [EXERCISES.md](EXERCISES.md) open** side by side and start with Exercise 1.
4. **Check off each exercise** in [PROGRESS.md](PROGRESS.md) as you pass its verification criteria.

Desktop users do not need a terminal for Exercises 1 through 5. For Exercise 6, run the included standard-library Python script (or ask your agent to run it and inspect the exact command output).

> **Note for workshop instructors:** Keep [ANSWER-KEY.md](ANSWER-KEY.md) out of the folder you point learners' agents at, or learners' agents may read the planted traps before completing the exercises.

---

## The Six-Exercise Progression (~90 Minutes Total)

| # | Exercise | Est. Time | Authority Level | Reading Guide Track | Core Habit Practiced |
|---|----------|-----------|-----------------|---------------------|----------------------|
| 1 | Read, cite, and catch Silence vs. Absence | 15 min | A1 Read | Evidence and Grounding | Line citations; restatement vs. paraphrase vs. inference; abstaining when silent |
| 2 | Consent, diff review, and traffic-light rules | 15 min | A2 Propose | Safety and Confidentiality | Field observation vs. minutes; diff review; pre-flight privacy check |
| 3 | Standards binder across a fresh session | 15 min | A2 Propose (File Memory) | Durable Context | Persistent `AGENTS.md` / `CLAUDE.md` rules that survive `/clear` |
| 4 | Work plan first and stale-standard conflict | 15 min | A2 Propose (System of Record) | Governance and File Hygiene | Plan-before-edit; resolving `superseded` vs. `current` standards |
| 5 | Package and cold-handoff one portable `SKILL.md` | 15 min | A2 Propose (Playbook Author) | Reusable Workflows | Writing a host-neutral playbook and testing it with zero chat history |
| 6 | Verification gate before autonomy | 15 min | A2 -> A3/A4 preview | Verification and Autonomy | Deterministic script check vs. prose; 5-Point Verification Gate |

### A0 to A4 Workflow Authority Ladder (Quick Reference)

- **A0 Observe:** Human reads and writes; AI is not involved.
- **A1 Read:** AI reads, summarizes, and cites sources; writes nothing.
- **A2 Propose:** AI drafts files, diffs, or plans; a human reviews and approves before anything lands.
- **A3 Act (Bounded):** AI executes narrow, reversible actions inside explicit rules and logs results for review.
- **A4 Orchestrate:** Always-on or multi-agent workflows coordinate tasks under verified gates.

Autonomy expands on evidence. This track intentionally stops at A2 with a preview of A3/A4 verification gates.

---

## What Is Inside `01-fundamentals/`

| Path | Purpose |
|------|---------|
| [EXERCISES.md](EXERCISES.md) | Step-by-step prompts, checks, and pass criteria for Exercises 1 to 6 |
| [PROGRESS.md](PROGRESS.md) | Plain-Markdown 0-of-6 progress tracker |
| [ANSWER-KEY.md](ANSWER-KEY.md) | Facilitator key listing every planted trap, line number, and script finding |
| [templates/office-AGENTS.md](templates/office-AGENTS.md) | Starter office standards binder template for Exercise 3 |
| [templates/skill-README-template.md](templates/skill-README-template.md) | Starter portable skill README template for Exercise 5 |
| [scripts/verify_schedule.py](scripts/verify_schedule.py) | Zero-dependency Python 3 checker for room schedule, FF&E budget, and SKU index |
| `sandbox/` | 8 synthetic messy project files for **Lever House, 14th Floor Commercial Fit-Out** (390 Park Ave, NYC) |

### About `sandbox/` (Synthetic Training Data Only)

Every file in `sandbox/` represents a fictional 14,500 RSF commercial tenant fit-out (14th floor office suite and ground-level gallery/retail lobby annex) set inside **Lever House** (390 Park Avenue, New York, NY), a historic landmark building used here strictly as a canonical commercial training backdrop. The adopted local building code edition and landmark filing status are intentionally omitted so agents must abstain rather than invent requirements.

Every fixture file starts with this banner:

`[SYNTHETIC TRAINING FIXTURE: Lever House, 14th Floor Commercial Fit-Out (390 Park Ave, NYC). Fictional training scenario set in a historic landmark building. Do not use on real projects.]`

The fixture `sandbox/norma_sample_index.csv` is an offline synthetic mirror of a read-only **Norma index** lookup (live public index at `mcp.normaindex.com`). No network connection or MCP setup is required to complete the exercises.

---

## Resetting the Sandbox

Run these commands from the **repository root** (`arch-studio-demos/`). If your terminal is currently inside `01-fundamentals/sandbox/`, move up two levels first with `cd ../..`.

To undo any edits made inside `sandbox/` during Exercises 2 through 6 and restore all eight tracked fixture files to their original state:

```sh
git checkout -- 01-fundamentals/sandbox/
```

If you also created new untracked files inside `sandbox/` (such as `AGENTS.md`, `CLAUDE.md`, `archive/`, or draft skills) and want a completely clean start, remove those new files manually or inspect them first from the repository root with:

```sh
git status 01-fundamentals/sandbox/
```

---

## What Comes Next

- Public skill packages: [AlpacaLabsLLC/skills-for-architects](https://github.com/AlpacaLabsLLC/skills-for-architects)
- Full learning roadmap: [ALPA Three-Track AI Reading and Teaching Guide](https://alpa.llc/docs/ai-reading-and-teaching-guide/)
- Advanced CAD and multi-agent evaluations: see Tier 2 in the [repository README](../README.md)
