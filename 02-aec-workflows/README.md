# Tier 2: Vertical AEC Workflow Demos (Lever House, 14th Floor)

Four progressive, self-contained workflow demos built on a single canonical commercial building scenario: **Lever House, 14th Floor Commercial Fit-Out (390 Park Ave, NYC)**. Every file in `sandbox/` is a synthetic training fixture with zero client data.

These demos bridge general AI tool use and real architectural production: messy intake cleanup, cross-sheet drawing coordination, FF&E schedule auditing against the Norma product index, and vendor bid leveling.

## The Four Demos

| # | Demo | What You Practice | Paired Arch Studio Workflows | Norma Index Tie-In | Verifier |
|---|------|-------------------|------------------------------|--------------------|----------|
| 01 | [01-project-data-cleanup](./01-project-data-cleanup/README.md) | Triage chaotic intake notes, conflicting emails, mixed-unit/duplicate CSV rows, and superseded standards files | `/as:receive`, `/as:product-data-cleanup`, `/as:project`, `/as:meeting-minutes`, `/as:site-visit-report` | Optional setup via `/as:connect-mcp` before Demo 03 | `verify_cleanup.py` |
| 02 | [02-drawing-set-check-and-markup](./02-drawing-set-check-and-markup/README.md) | Cross-sheet A-101/A-102/A-201 audit, door/room schedule check, annotated SVG/HTML redline markup, and silence checks | `/as:drawing-quantity-extract`, `/as:schedule-quantity-reconcile`, `/as:rfi-submittal`, `/as:lighting-report-extract`, `/as:nyc-landmarks` | Not required | `verify_drawings.py` |
| 03 | [03-ffe-schedule-check](./03-ffe-schedule-check/README.md) | Audit a 12-item FF&E schedule against Lever House v3 standards and an offline Norma index snapshot | `/as:product-audit`, `/as:product-match`, `/as:master-schedule`, `/as:ffe-spec-book`, `/as:product-enrich` | Offline snapshot mirroring `https://normaindex.com` (`mcp.normaindex.com`) | `verify_ffe.py` |
| 04 | [04-vendor-quote-check-and-bid-leveling](./04-vendor-quote-check-and-bid-leveling/README.md) | Normalize 3 messy dealer quotes, catch quantity/arithmetic errors, unapproved substitutions, buried exclusions, and omitted lead times | `/as:product-audit`, `/as:schedule-quantity-reconcile`, `/as:change-order`, `/as:payment-certificate`, `/as:invoice` | Verifies quoted SKUs against the same Lever House index baseline | `verify_quotes.py` |

## Ecosystem Links

- **Arch Studio open-source workflows**: [AlpacaLabsLLC/skills-for-architects](https://github.com/AlpacaLabsLLC/skills-for-architects)
- **Norma product index** (read-only index for product lookup and verification): [normaindex.com](https://normaindex.com) / MCP endpoint `mcp.normaindex.com`
- **AI Reading and Teaching Guide**: [alpa.llc/docs/ai-reading-and-teaching-guide](https://alpa.llc/docs/ai-reading-and-teaching-guide/)

## How to Run in Antigravity, Claude Code, or Codex

1. Clone this repository and open any single demo directory (for example `02-aec-workflows/01-project-data-cleanup/`).
2. Read the demo's `README.md` first. Do **not** open `ANSWER-KEY.md` until your agent finishes its run.
3. Run the prompt from the demo `README.md` in your agent harness:
   - **Antigravity**: Open this repo folder, paste the demo prompt directly in chat, and ask the agent to present a work plan before editing or writing deliverables.
   - **Claude Code**: Run `claude` inside the demo folder (if Arch Studio skills are installed, invoke `/as:<skill>` as noted in each demo; otherwise run the plain prompt directly against `sandbox/`).
   - **Codex**: Run `codex` inside the demo folder (use `$<skill>` naming if Arch Studio skills are installed, or run the plain prompt directly against `sandbox/`).
4. Compare the agent's prose findings against the deterministic stdlib Python 3 verifier in `scripts/` and the ground-truth `ANSWER-KEY.md`.

```bash
# Example: run Demo 01 verifier from inside its demo folder
cd 02-aec-workflows/01-project-data-cleanup
python3 scripts/verify_cleanup.py --sandbox sandbox
```

Every verifier exits `1` on the untouched `sandbox/` because planted training traps are present. It prints each trap ID matching `ANSWER-KEY.md` 1-to-1. Input-schema failures (missing required headers, header-only CSVs, or non-finite numeric values such as `NaN` or `Inf`) exit `2`.

## Ground Rules Across All Four Demos

- **Work plan first**: Have the agent inspect `sandbox/` and state its checking plan before producing reports or markup files.
- **No guessing on silences**: If a source file omits a code edition, landmark filing status, fire-rating proof, or lead time, the right answer is "not stated in source" (open RFI/clarification), never a guessed default.
- **Prose plus deterministic checks**: LLM reasoning excels at reading footnotes, emails, and drawing notes; deterministic Python scripts lock down arithmetic, duplicates, SKU membership, and schema hygiene. Use both together.
