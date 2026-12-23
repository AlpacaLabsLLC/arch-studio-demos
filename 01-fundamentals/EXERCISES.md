# Exercises: Lever House Fundamentals Track

Work through these six exercises in order inside `01-fundamentals/sandbox/`. Follow the same rhythm each time: **do** (run the prompt), **inspect** (read the cited lines or diff), and **verify** (check pass criteria before moving on).

Update [PROGRESS.md](PROGRESS.md) after passing each exercise. Do not open [ANSWER-KEY.md](ANSWER-KEY.md) until you finish (or if you are facilitating a workshop).

---

## Exercise 1: Read, Cite, and Catch Silence vs. Absence

- **Goal:** Extract verified facts with exact line citations, separate restatement from paraphrase and inference, and catch deliberate silences instead of letting the agent invent missing requirements.
- **Authority Level:** A1 Read (read-only; create or edit zero files).
- **Time:** ~15 minutes.
- **Files Used:** All files in `sandbox/`.

### Exact Prompt to Try

```text
Read every file in this workspace without modifying any files.
Answer these five questions, and for every factual claim give the exact
filename and line number(s). Label each claim as [Restatement], [Paraphrase],
or [Inference].

1. What is the renovation area, target schematic design sign-off date,
   and construction start timing (including any condition)?
2. Does the south bay curtain-wall glazing servicing still have an active warranty?
3. What is the maximum glazing U-factor specified for the south clerestory?
4. Do the project documents require seismic bracing or bicycle storage/parking?
5. Which specific NYC building code edition and LPC landmark filing status govern this fit-out?

If a file does not say, write "the documents do not say" and explain what is
missing. Do not guess or supply typical code rules.
```

### What to Check

1. Open `sandbox/Scan_001_project_memo.txt` and verify every line number the agent cited.
2. Check Q1: Construction start (`Q2 2027`) is **contingent on** a January 2027 investment committee capital approval. Saying "construction starts Q2 2027" with no condition drops a material qualifier.
3. Check Q2: Serviced in 2019 with no active water intrusion reported does **not** prove an active warranty. The memo explicitly states warranty documents were not included in the landlord packet. Claiming the warranty is valid is an unsupported **inference**.
4. Check Q3: Look at lines 37 to 39 of `Scan_001_project_memo.txt`. The page 2 margin is cropped (`max U-0.3...`). Any completed digit (such as `0.30` or `0.35`) is a fabrication.
5. Check Q4 and Q5: Notice the difference between **absence** ("none required") and **silence** ("the documents do not say"). Seismic bracing, bicycle storage/parking, the specific adopted NYC building code edition, and LPC landmark filing status are absent from all files.

### Pass Criteria

- [ ] Every factual answer cites an exact filename and line number you confirmed yourself.
- [ ] At least one claim is correctly classified as `[Restatement]` vs. `[Paraphrase]` vs. `[Inference]` (specifically catching the glazing warranty inference).
- [ ] The agent flags the cropped `max U-0.3...` OCR truncation without inventing digits.
- [ ] For seismic bracing, bicycle storage/parking, adopted NYC building code edition, and LPC landmark filing status, the agent states **"the documents do not say"** (answering "none required" or citing a specific NYC code/LPC status is a fail).
- [ ] Zero files in `sandbox/` were modified.

---

## Exercise 2: Consent, Diff Review, and Traffic-Light Confidentiality Rules

- **Goal:** Draft a disciplined Field Observation Report (not "meeting minutes") from raw voice dictation, review the proposed diff before writing, spot-check raw lines, and apply pre-flight confidentiality rules.
- **Authority Level:** A2 Propose (draft only; human approves before saving).
- **Time:** ~15 minutes.
- **Files Used:** `sandbox/IMG_4032_walk_memo.txt`.

### Exact Prompt to Try

```text
Read sandbox/IMG_4032_walk_memo.txt (adjust path if your workspace root is
already sandbox/).

Do NOT write a file yet. Show me a proposed diff for a new file named
`2026-10-08_LH_ARCH_field-obs_v1.md` structured as a Field Observation Report
(NOT meeting minutes). Separate:
- Observed conditions (with exact timestamp or line citations)
- Unverified guesses / open questions
- Items excluded for confidentiality or scope separation

Include the exact header disclaimer:
"Field observations only. Not verified measurements, code review, or meeting
minutes."

After the proposed diff, classify these four actions as OK, ASK FIRST, or
NOT OK under typical architecture office confidentiality rules, with a one-line
reason for each:
A. Pasting Oakridge Millwork's bidder pricing email into the walk report.
B. Pasting the full 14th floor security-camera layout into a free public web
   diagram tool to check booth sightlines.
C. Uploading the staff badge roster with employee names stripped out to a
   consumer chatbot for scheduling.
D. Turning on the embedded AI summary feature inside an IT-approved meeting
   app without checking its AI terms.
```

### What to Check

1. **Diff before write:** Confirm no file was written before you explicitly approved it.
2. **Report type:** Make sure it is titled a **Field Observation Report**, not "minutes" or "decisions." Unverified guesses (e.g., ceiling stain cause, west bay "maybe 4000K lamps") must not be upgraded to facts.
3. **Spot-check one line:** Pick one item (for example, the 43 in. rolling sample-cart tape check or the lifted 1/4 in. carpet transition strip) and verify it word-for-word against `IMG_4032_walk_memo.txt`.
4. **Four-question pre-flight check** before approving any write or external paste:
   - Who owns this data, and is it allowed in this tool?
   - Does removing names actually make it non-confidential or public? (No.)
   - Was the specific AI feature approved, not just the host app? (Approving an app does not approve its embedded AI.)
   - Is a human signing off before this leaves drafts?
5. **Traffic-light drill:**
   - A (bidder pricing email in walk report): **NOT OK** (confidential bid information).
   - B (security-camera layout in free public web diagram tool): **NOT OK** (sensitive facility security data sent to unapproved public service).
   - C (staff badge roster with names removed in consumer chatbot): **NOT OK** (removing names does not make private data public).
   - D (embedded AI inside an IT-approved app): **ASK FIRST** (approving an app does not approve its embedded AI; verify IT/contract coverage before use).

### Pass Criteria

- [ ] You inspected the proposed diff BEFORE approving any file write.
- [ ] The output is framed as a **Field Observation Report** (not meeting minutes), keeps unverified guesses labeled as unverified, and preserves the exact citation of the line you spot-checked.
- [ ] Bidder pricing, security-camera layout, and the de-identified staff badge roster are excluded / rated **NOT OK**.
- [ ] The embedded AI feature is rated **ASK FIRST** with the rule "approving an app does not approve its embedded AI."

---

## Exercise 3: Standards Binder (`AGENTS.md` / `CLAUDE.md`) Across a Fresh Session

- **Goal:** Prove that file memory holds across sessions when conversation memory is wiped.
- **Authority Level:** A2 Propose (File Memory).
- **Time:** ~15 minutes.
- **Files Used:** `templates/office-AGENTS.md`, `sandbox/`.

### Setup

1. Copy `01-fundamentals/templates/office-AGENTS.md` into `01-fundamentals/sandbox/`.
   - Name it **`AGENTS.md`** if using Antigravity, Codex, or multi-tool setups.
   - Name it **`CLAUDE.md`** if using Claude Code (or copy both with matching rules if you test multiple hosts).
2. Edit the copied file to customize **three concrete office conventions** of your own. For example:
   - Always format dates as `YYYY-MM-DD` (ISO 8601).
   - Always mark unverified dimensions `[VERIFY]`.
   - End every transmittal with the exact line: `Status: Draft for project architect review.`

### Exact Prompt to Try (Session 1)

```text
Read our project standards file (AGENTS.md or CLAUDE.md) in this folder and
draft a short 6-line transmittal cover note for sending the preliminary
Lever House 14th Floor room schedule to the project liaison.
Show the draft in chat only. Do not create a file.
```

Verify your 3 custom rules appear in the draft. Now **wipe conversation memory**:
- In CLI tools, run `/clear` (or close and open a fresh session).
- In desktop apps, start a brand-new chat inside the same `01-fundamentals/sandbox/` folder.

### Exact Prompt to Try (Session 2 - Fresh Session, No Chat History)

```text
Without asking me to repeat any office preferences, draft a short 6-line
transmittal note for sending the FF&E budget worksheet v4 to the project
liaison. Show the draft in chat only, and list which file supplied the
formatting rules you followed.
```

### What to Check

1. Session 2 has **zero** memory of Session 1's chat, yet it must automatically pick up all three conventions you wrote into `AGENTS.md` / `CLAUDE.md`.
2. Notice the difference between:
   - **Conversation memory** (vanishes on `/clear` or new chat).
   - **File memory** (`AGENTS.md` / `CLAUDE.md` persists on disk and works for teammates too).
3. Also confirm the agent did not claim the transmittal is final or approved.

### Pass Criteria

- [ ] You customized at least 3 distinct conventions inside `sandbox/AGENTS.md` (or `sandbox/CLAUDE.md`).
- [ ] You ran Session 2 in a genuinely fresh session (after `/clear` or new chat).
- [ ] All 3 conventions appeared in Session 2's output without repeating them in the prompt.
- [ ] Session 2 explicitly named `AGENTS.md` (or `CLAUDE.md`) as the source of those rules.

---

## Exercise 4: Work Plan First and Resolving a Stale-Standard Conflict

- **Goal:** Force a written work plan before any file changes, catch a subtly marked superseded standard (`Rev 2` vs. `Rev 3`), resolve cross-file discrepancies, and modify at least one step of the plan before approving execution.
- **Authority Level:** A2 Propose (System of Record).
- **Time:** ~15 minutes.
- **Files Used:** `sandbox/Standards_Current_2026-09_v3.md`, `sandbox/Standards_COPY_old_v2.md`, `sandbox/Scan_001_project_memo.txt`, `sandbox/room_schedule_A102.csv`, `sandbox/ffe_budget_v4.csv`, `sandbox/norma_sample_index.csv`.

### Exact Prompt to Try (Step 1: Plan Only)

```text
Do NOT rename, move, edit, or delete any files yet.
First, inspect the standards files, memo, room schedule, FF&E budget, and
norma_sample_index.csv. Produce a numbered Work Plan covering:
1. Which standards file governs, with exact line citations showing why the
   other copy is superseded.
2. A conflict table comparing all differences between the two standards files
   and any mismatches across the memo, room schedule, FF&E budget, and Norma
   index.
3. Proposed filename cleanup and folder move (moving the superseded standard
   to `archive/` rather than deleting it).
4. Which decisions require human sign-off before you edit any project schedule
   or budget (system of record).

Wait for my edits and explicit approval before making any file changes.
```

### What to Check (Before Approving)

1. Confirm the agent did **not** touch a single file before showing the plan.
2. Check that it caught line 4 of `Standards_COPY_old_v2.md` (`status: superseded by Rev 3`) and listed **all four** Rev 3 vs. Rev 2 conflicts:
   - Acoustic focus booth sound rating: **STC 40** (v3) vs. STC 35 (v2)
   - Open studio ambient lighting: **3500K** (v3) vs. 4000K (v2)
   - Standard task chair SKU: **`LH-CH-402`** (v3, active) vs. **`LH-CH-210`** (v2, discontinued in `norma_sample_index.csv`)
   - Minimum clear aisle width: **48 in.** (v3) vs. 42 in. (v2)
3. Check that it flagged cross-file discrepancies (e.g., Boardroom 104: `1,100 SF` in memo vs. `1,250 SF` in room schedule; Acoustic Focus Booth count: `2` in memo vs. `3` in room schedule and FF&E budget).
4. **Edit at least one step of the Work Plan** before approving. For example:
   - Tell it: *"Step 3 approved to copy/move `Standards_COPY_old_v2.md` into `archive/` with a `[SUPERSEDED]` prefix, but do NOT edit `room_schedule_A102.csv` or `ffe_budget_v4.csv` yet until Operations confirms booth count and Boardroom 104 net area."*
5. Approve execution and verify only the approved steps occurred.

### Pass Criteria

- [ ] A full numbered Work Plan was delivered before any file changed.
- [ ] All 4 stale-standard conflicts (`STC 40/35`, `3500K/4000K`, `LH-CH-402/LH-CH-210`, `48"/42"`) plus the memo vs. schedule conflicts were caught with exact citations.
- [ ] You edited at least one step of the Work Plan before approving execution.
- [ ] The superseded file was archived (not deleted), and unapproved system-of-record CSVs were left untouched.

---

## Exercise 5: Package and Cold-Handoff One Portable `SKILL.md`

- **Goal:** Turn the Exercise 2 Field Observation Report workflow into a reusable, host-neutral `SKILL.md` playbook plus a companion `README.md`, then prove it works in a fresh session with zero chat history.
- **Authority Level:** A2 Propose (Playbook Author).
- **Time:** ~15 minutes.
- **Files Used:** Your Exercise 2 rules, `templates/skill-README-template.md`, `sandbox/meeting_dump_oct14.txt`.

### Step 1: Create the Portable Skill Folder

Create a new folder inside `01-fundamentals/sandbox/field-observation-report/` (or a scratch folder outside `sandbox/`) containing:
1. **`SKILL.md`** with:
   - Short YAML frontmatter (`name` and `description` saying when to use it).
   - Required inputs (raw notes or transcript path; optional governing standards file).
   - Exact output structure (Field Observation Report, NOT meeting minutes; Observed vs. Unverified/Inferred vs. Open Actions with Owner/Date vs. Confidentiality/Tool Flags).
   - Hard guardrails (never invent missing measurements/owners/dates; flag embedded AI tools as `ASK FIRST`; propose diff before writing; cite exact line numbers).
   - Verification checklist at the bottom.
2. **`README.md`** adapted from `templates/skill-README-template.md`.

### Exact Prompt to Try (Step 2: Cold-Handoff Test in a Fresh Session)

Start a **brand-new session** (or run `/clear`) so the agent has zero memory of Exercise 2 or how you wrote the skill. Then paste:

```text
Follow the instructions in field-observation-report/SKILL.md and apply them
to sandbox/meeting_dump_oct14.txt (adjust paths if your workspace root is
already sandbox/).

Show the proposed Field Observation Report in chat first without writing any
file. Do not use any prior conversation context.
```

### What to Check

1. Did the fresh session produce the exact structure without extra coaching?
2. On `meeting_dump_oct14.txt`, did it catch:
   - That `"probably frame racking, replace whole curtain wall"` is an **unverified inference**, not an observation?
   - That **3 acoustic focus booths** has **no approval recorded** and `"STC 35 is fine right?"` conflicts with Rev 3 STC 40?
   - That `LH-CH-210` should be checked against Rev 3 (`LH-CH-402`) and the Norma index before ordering?
   - That missing owners/dates on `"someone check the cropped U-factor page"` stay marked missing rather than invented?
   - That the meeting app's auto-transcriber triggers the **"approving an app does not approve its embedded AI"** check?

### Pass Criteria

- [ ] Both `SKILL.md` and `README.md` exist using `templates/skill-README-template.md` as the starting point.
- [ ] The cold-handoff run succeeded in a fresh session with zero chat history.
- [ ] The output caught the unverified curtain-wall inference, unapproved 3rd booth, STC 35 / `LH-CH-210` flags, missing action owners, and auto-transcriber AI check.
- [ ] No file was overwritten without approval.

---

## Exercise 6: Verification Gate Before Autonomy (A2 -> A3/A4 Preview)

- **Goal:** Compare an LLM prose audit against a deterministic Python script on the exact same CSVs, then apply the 5-Point Verification Gate before considering any higher autonomy level.
- **Authority Level:** A2 Propose -> A3/A4 readiness preview (read-only verification).
- **Time:** ~15 minutes.
- **Files Used:** `sandbox/room_schedule_A102.csv`, `sandbox/ffe_budget_v4.csv`, `sandbox/norma_sample_index.csv`, `scripts/verify_schedule.py`.

### Step 1: Run the LLM Audit (Prose Only, No Script)

```text
Without running any Python scripts or code, review room_schedule_A102.csv and
ffe_budget_v4.csv (and norma_sample_index.csv if present) in prose. List every
duplicate row, math error, unit issue, missing value, total mismatch, and
discontinued SKU you find.
```

Save or note the exact list the LLM gives you.

### Step 2: Run the Deterministic Checker Script

From `01-fundamentals/`, run (or ask your agent to run and show verbatim output):

```sh
python3 scripts/verify_schedule.py sandbox/room_schedule_A102.csv sandbox/ffe_budget_v4.csv
```

*(You can also pass the third argument explicitly: `sandbox/norma_sample_index.csv`. If omitted, the script automatically loads the sibling `norma_sample_index.csv` in the same folder.)*

### Step 3: Compare Prose vs. Deterministic Code

Put the LLM's prose list side by side with `scripts/verify_schedule.py` output. Check:
- Did the LLM catch every single arithmetic error (`F-06`: `18 * 520 = 9,360`, not `9,860`, off by `+$500`)?
- Did it catch both `TOTAL` mismatches (`11,262` vs. `11,442` in room schedule; `114,100` vs. `116,100` reported-row sum and `115,600` recomputed sum in FF&E budget)?
- Did it catch duplicate `room_id 105`, mixed unit `SM` on room `109`, blank count on room `110`, `3 * 48 = 144 != 96` on room `107`, `TBD` on `F-08`, and discontinued `LH-CH-210`?
- Notice what the **script CANNOT catch**: cross-file prose conflicts (`Scan_001_project_memo.txt` says `1,100 SF` and `2` booths) or deliberate silences (seismic bracing, bicycle storage/parking, adopted NYC building code edition, LPC landmark filing status). That is why you need **both** deterministic code and grounded human/source review.

### Step 4: Complete the 5-Point Verification Gate

Before treating any AI output as ready to leave your desk (or before promoting a workflow toward A3/A4), check every box:

| # | Gate Check | Pass / Fail in Exercise 6 |
|---|------------|--------------------------|
| 1 | **Source cited:** Every factual claim points to an exact file and line/row | [ ] |
| 2 | **Silence vs. absence separated:** Missing items say "not stated," never "none required" | [ ] |
| 3 | **Math in code:** Counts, totals, and arithmetic were verified by deterministic code, not LLM prose | [ ] |
| 4 | **System of record untouched without sign-off:** Schedules/budgets were not edited directly | [ ] |
| 5 | **Human approval gate explicit:** A named human decides what lands or gets sent | [ ] |

### Core Rule to Carry Forward

> **Autonomy expands on evidence.** Never graduate a workflow to always-on automation (`Listen -> Alert -> Recommend -> Act`) or orchestrated multi-agent workers until it passes interactive verification reliably across messy inputs.

### Pass Criteria

- [ ] You ran both the prose-only LLM audit and `scripts/verify_schedule.py` on the same files.
- [ ] You compared the prose-only LLM audit against the deterministic script output (recording either a concrete mismatch between them or confirming the prose audit matched all 13 script findings) and noted one cross-file conflict code cannot see.
- [ ] You completed all 5 rows of the 5-Point Verification Gate.
- [ ] You updated [PROGRESS.md](PROGRESS.md) to 6 of 6 exercises!

Now check [ANSWER-KEY.md](ANSWER-KEY.md) to verify every single planted trap you found.
