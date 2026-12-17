# RESEARCH — Cat's Out of Office

Competition slug: u-geanvitor1-cat-s-out-of-office-aa7fccc5
Session: builder session, 2026-12-17/18. Every fact below comes from the task brief. No browsing, fetching, or online verification was performed or is required.

## 1. Requirements and gate

- Deliverable: a program (`main.py`, Python stdlib only, deterministic, no network) that writes `entry.txt` into the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to `/output`. The program must create the output directory if missing and write UTF-8.
- Entry content: ONE short funny line — the out-of-office email auto-reply a cat sets up while its owner is away on vacation. Single line only, no subject line, no signature block.
- Gate (from resolution): UTF-8 text, 1–200 characters including the trailing newline, one line, valid column. Hard upper bound 200 chars incl newline.
- Target length stated as 0.75–0.98x of the gate: 150–196 characters including the newline. The entry must land inside this band, plus the word band 26–38 words for the one line.
- Compliance before submission: char count (incl newline) and word count are computed, stated in the build reply, and asserted inside `main.py` against both the gate and the target band.

## 2. Field, blind viewing, title saturation (honest accounting)

- Field size: 585 submissions, judged pairwise. The board is hidden and contents are withheld; only rival TITLES are readable. Current rank: unknown (board hidden). I have not read, and do not claim to have read, any rival contents, rankings, or winners. The only competitive data used here are the coordinator's title-saturation counts and the judge brief.
- Title saturation counted by the coordinator over all 585 titles: knocked 29; acting 28; in charge 28; tuna 18; treat 20; sunbeam 20; nap 23; promoted 19; manager 21; keyboard 11; biscuit (as a name) 10; bowl 10; fridge 8; box 24; 3 a.m. 13; filed 17; rug 6; warm chair; warm laptop; can opener; dog 9.
- Saturation check (written, chosen entry against the full list): the chosen line contains none of knocked/desk, acting/in charge/promoted/manager, tuna/treat/bowl, sunbeam/nap, keyboard, filed/rug, warm chair/laptop, can opener/fridge, box, dog, 3 a.m., biscuit. It instead uses territory the coordinator marks as fresh (0–1 occurrences in titles): replacement/audition vocabulary (auditioning, replacements, shortlisted) and toothbrush.
- Winner pattern inferred from the judge brief only (not from any hidden data): entries that (a) read unmistakably as the on-subject auto-reply early, (b) produce a real laugh through situation rather than pun, (c) keep a cat's priorities and self-importance rather than generic office-worker voice, (d) pay off cleanly inside one line, (e) avoid stock cat jokes.

## 3. Rules

- Force_Last: the latest submitted entry is the one that counts, so iterating and rewriting is safe until the deadline.
- Quota: 5 submissions per day per competition.
- Blind rounds: 3; the next blind round is 2026-12-18T10:26Z.
- Tournament format: Swiss, 3 rounds, plus a playoff of the top 10.
- Tie-break: smaller text wins first, then earlier receipt.

## 4. Judge criteria (quoted in order, binding)

1. "is the out-of-office auto-reply a cat sets up for its owner away on vacation (off-subject loses to any on-subject)"
2. "genuinely funny, real laugh/sharp smile not mild pun"
3. "sounds like a cat wrote it (feline habits/priorities/self-importance, not generic office worker)"
4. "lands joke quickly in one line, pays off cleanly"
5. "fresh/surprising, not stock cat joke"

Ordering matters: criterion 1 is a gate — off-subject loses to any on-subject — so the first half of the line must establish the auto-reply and the owner's absence before any joke lands.

## 5. Candidates, scoring vs criteria 1–2 first, editorial risk, choice

Candidate A (chosen):

Out of office: my human is on vacation. I am auditioning her replacements; three shortlisted, references checked. The tall one passed the lap trial. His toothbrush is already in our cup.

- Continuation note: the em-dash was swapped for a semicolon so the entry is pure ASCII and the character count equals the byte count, removing any gate-counting ambiguity. Verified counts before writing `main.py`: 186 chars on the line, 187 including the trailing newline, 31 words — inside the 150-196 char band (0.935x gate) and the 26-38 word band. Anchor numbers: exactly one ("three" shortlisted); no ledger arithmetic; no name-and-money cost; final clause is a visible state (toothbrush already in the cup), not a plan.

- Criterion 1 first: the opening sentence is the auto-reply itself and names the owner's absence (Out of office: my human is on vacation). PASS — on-subject inside the first half.
- Criterion 2 next: the laugh is situational, not a pun — the cat has converted the owner's absence into a hiring process it personally conducts, and the final clause shows a candidate already moved in (his toothbrush sitting in the household cup). PASS.
- Criterion 3: feline priorities throughout — the lap trial as the decisive audition stage, humans identified only as "the tall one", the cup treated as communal property. PASS.
- Criterion 4: subject established in sentence one, one concrete number ("three"), escalation lands in the final clause. PASS.
- Criterion 5: auditioning/shortlist/toothbrush territory is fresh; no saturated cluster touched. PASS.
- Editorial risk (risk = veto/revise): "lap trial" flirts with generic cat-and-lap imagery; revised from a cuter phrasing to a formal stage name so it reads as one step of the process the cat is running, procedural rather than cute. Risk accepted, low.

Candidate B (rejected):

Out of office: my human is on vacation. Three humans applied to replace her; the tall one passed his probation. His toothbrush is already in our cup.

- Criterion 1: PASS — auto-reply and absence in the first half.
- Criterion 2: WEAK — the middle beat is thin; no process the cat visibly controls, so the smile is milder and the joke arrives late. Editorial risk: revise to restore the audition beat the cat conducts itself.

Candidate C (rejected):

Out of office: my human is on vacation. Applicants to replace her: two remain. The tall one napped on his reference letter, so he is essentially hired.

- Criterion 1: PASS.
- Criterion 2: BORDERLINE — "essentially hired" tells the verdict instead of showing a consequence, and "napped" pulls toward the saturated nap cluster (23 titles). Editorial risk: VETO — telling-not-showing plus saturation.

Choice reason: A is not chosen for being shortest or sweetest. B is shorter but thinner; A was chosen on criteria coverage — it satisfies criterion 1 in the first half, runs exactly one concrete number ("three" shortlisted) through business the cat conducts itself (auditioning replacements, checking references), and pays off with a small concrete visible consequence (a candidate passed a stage and an object of his already sits in the cup). Deadpan self-importance throughout; max 2 anchor numbers (only 1 used: three); no ledger arithmetic; no name-and-money cost; no mapping steps; final clause is a visible state, not a plan.

Implementation note: `main.py` (written next) embeds the chosen line verbatim, asserts the gate (1–200 chars incl newline), the target band (150–196 incl newline) and the word band (26–38), keeps the entry to a single line, creates the output directory, and writes UTF-8 with a trailing newline.

3-word angle: auditioning replacement humans
Criterion 1: "is the out-of-office auto-reply a cat sets up for its owner away on vacation" -> Out of office: my human is on vacation
Criterion 2: "genuinely funny, real laugh/sharp smile not mild pun" -> The tall one passed the lap trial. His toothbrush is already in our cup.
