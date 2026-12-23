# Arch Studio demos

Public training sandboxes and raw workflow write-ups you can clone and run yourself.

The repository is organized in three tiers: a zero-setup Fundamentals Track for practicing safe, verifiable AI habits on messy project files; four vertical AEC workflow demos bridging general tool use to architectural production; and advanced CAD and multi-agent evaluation showcases kept at their original paths.

---

## Tier 1: Fundamentals Track (`01-fundamentals/`)

Start here if you are an architect, interior designer, project manager, or real-estate operator learning to work safely with coding agents in Google Antigravity, Claude Code, or OpenAI Codex. Zero plugins and zero coding experience required.

| Folder | What You Get |
|--------|--------------|
| [`01-fundamentals/`](01-fundamentals/README.md) | 6 progressive hands-on exercises (~90 min total) set in a synthetic **Lever House, 14th Floor Commercial Fit-Out** scenario (390 Park Ave, NYC), starter `AGENTS.md` / `SKILL.md` templates, facilitator answer key, and a zero-dependency Python verification script |

---

## Tier 2: Vertical AEC Workflow Demos (`02-aec-workflows/`)

Four progressive, self-contained workflow demos set in the same synthetic **Lever House, 14th Floor Commercial Fit-Out** scenario (390 Park Ave, NYC), pairing LLM reasoning with deterministic Python 3 verifiers. Start with the [Tier 2 overview](02-aec-workflows/README.md) or jump straight into a demo.

| Folder | Summary |
|--------|---------|
| [`02-aec-workflows/01-project-data-cleanup/`](02-aec-workflows/01-project-data-cleanup/README.md) | Triage chaotic intake notes, conflicting emails, mixed-unit/duplicate CSV rows, and superseded standards files (`verify_cleanup.py`) |
| [`02-aec-workflows/02-drawing-set-check-and-markup/`](02-aec-workflows/02-drawing-set-check-and-markup/README.md) | Cross-sheet A-101/A-102/A-201 audit, door/room schedule check, annotated SVG/HTML redline markup, and silence checks (`verify_drawings.py`) |
| [`02-aec-workflows/03-ffe-schedule-check/`](02-aec-workflows/03-ffe-schedule-check/README.md) | Audit a 12-item FF&E schedule against Lever House v3 standards and an offline snapshot of the read-only **Norma index** (`mcp.normaindex.com`) (`verify_ffe.py`) |
| [`02-aec-workflows/04-vendor-quote-check-and-bid-leveling/`](02-aec-workflows/04-vendor-quote-check-and-bid-leveling/README.md) | Normalize 3 messy dealer quotes, catch quantity/arithmetic errors, unapproved substitutions, buried exclusions, and omitted lead times (`verify_quotes.py`) |

---

## Tier 3: Advanced CAD and Multi-Agent Showcases

Each folder below is one technical write-up or evaluation with its own README listing the setup, method, findings, and limits. Paths are unchanged so existing links continue to resolve.

| Folder | Summary |
|--------|---------|
| [`rhino-sheds-framing-sheets-boms/`](rhino-sheds-framing-sheets-boms/README.md) | Rhino 9 + Claude working session on a modular 4-unit shed building: options A to J, framing sheet A-101, axon sheets, BOMs, and cost estimates |
| [`two-agent-drawing-sheet/`](two-agent-drawing-sheet/README.md) | 13 headless Rhino 9 runs where two Claude agents draw one stair sheet together (plan, section, elevation, vector PDF) using `rhino-fineline` |
| [`two-agent-rhino-stair/`](two-agent-rhino-stair/README.md) | 12 headless Rhino 9 runs where two Claude agents build one switchback egress stair together, comparing in-model notes vs. notes plus a shared channel |

---

## Related Public Resources

- [ALPA Three-Track AI Reading and Teaching Guide](https://alpa.llc/docs/ai-reading-and-teaching-guide/)
- [AlpacaLabsLLC/skills-for-architects](https://github.com/AlpacaLabsLLC/skills-for-architects)
- [Norma index](https://normaindex.com) (read-only product index; MCP endpoint `mcp.normaindex.com`)
