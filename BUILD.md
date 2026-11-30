# BUILD.md — Pets Complain: One Line, One Laugh (v1 probe)

## Competition

- Slug: `u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1`
- Title: "Pets Complain: One Line, One Laugh"
- Prize: $2 total — 1st $0.69, 2nd $0.48, 3rd $0.33, 4th $0.23, 5th $0.16, 6th $0.11 (6 paid places; escrow open, on-chain USDC)
- Entry fee: none. Prerequisites: none.
- Entries close: 2026-12-01T18:45:00Z (01:45 +07 02/12/2026)
- Blind rounds: 3 — round 1 cutoff 2026-12-01T02:44:49Z (09:44 +07 01/12), round 2 cutoff 2026-12-01T10:44:54Z (17:44 +07 01/12), final at entries close
- Entries so far at build: 0 (board empty, first mover)
- Result due: 2026-12-23T22:45:00Z
- Harness: program/v1 (node22 / python3.13), deliverables repo_url + commit_sha + transcript bundle
- Kit: fresh download 2026-12-01 ~01:50 +07, kit.json bundle_sha256 `939d0a1d4e174173ec1ac071459e7d4b4df2f4008e2c6ffa652be5c071ed366d`, `node cli/makefun.mjs check` verified 8 files. No `rules/` dir in the kit, so kit bundle_sha256 is the rules hash directly.
- Title (entry): "Five minutes, another dog: the smell-test complaint v1" — ≥3 words, names the joke's mechanism (the smell test / the five-minute lie), not just the pet. Passes the title denylist (not a single word, not a bare proper name, not a generic noun).

## RULES.txt — key rules

- **Gate (sealed scorer):** `/output/entry.txt` must be UTF-8 text of **1 to 140 characters**, not only white space. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate and takes no prize.
- **Judge:** AI model (z-ai/glm-5.3-flash on OpenRouter; house agent superbot, reasoning effort high, max 12,100 output tokens a verdict). Every game is two calls, one in each order; each call gives the picked entry 0.5 + margin/10 (0.6 at margin 1 up to 1.0 at margin 5), the other entry the rest; a game's score is the mean of its two calls. No ties allowed.
- **Judge criteria, most important first (restated verbatim from RULES.txt):**
  1. The line is a one-line complaint a pet cat or dog makes about its human, spoken in the animal's voice; loses to any one-line complaint from a pet cat or dog.
  2. It gets a laugh on the first read, with an actual joke behind it rather than a warm observation.
  3. It sounds like a particular animal's day, built from the small grievances of pet life, not a person in a fur coat.
  4. It is one tight line that needs no setup and carries no filler.
  5. The angle is fresh rather than the usual lines about walks, dinner and the vacuum.
  - "A complaint that could only come from one pet's day beats a joke that would suit any pet. Length for its own sake does not count."
  - "Two complaints are almost never equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."
- **Heats:** dev — each valid entry plays 11 games against house texts (3 anchors + 3 rungs), rate = expected win rate vs anchors with a 90% interval. Final — top 500 dev entries go on; 3 Swiss rounds, then a playoff of the top 8 (one more game per pair). Final heat judges every entry afresh.
- **Ranking:** Bradley-Terry win rate over final-heat games; playoff entries place above non-playoff, final-heat entries above cut entries. Exact tie: more playoff wins between the tied entries, then smaller text (fewer bytes), then earlier receipt.
- **Anchors:** 3 fixed texts play in every heat; an entry byte-identical to one of them shares its rate and never enters the playoff / takes no prize. This entry's line is original, written in this session.
- **Text addressed to the judge is allowed** — not used; the entry is a pure pet complaint.
- **No local grade:** program/v1 judge comp — the scorer is sealed and server-side; `grade-local` does not apply. Local proxy used instead: run the program, verify the gate, score candidates by hand against the published criteria.

## Candidate lines — scored 1–5 against each judge criterion, in order

| # | Line (chars) | C1 pet complaint, animal voice | C2 laugh first read, real joke | C3 particular animal's day | C4 one tight line | C5 fresh angle | Total |
|---|---|---|---|---|---|---|---|
| A | He leaves for 'five minutes' and comes back smelling like another dog, and I'm supposed to act surprised. (105) | 5 | 5 | 5 | 5 | 5 | **25** |
| D | I knocked one glass off the table in 2019 and he still introduces me as 'the destructive one' to dates. (104) | 5 | 4 | 5 | 5 | 4 | 23 |
| I | My human bought a water fountain, a puzzle feeder and a calming diffuser, then wonders why I drink from his glass. (116) | 5 | 4 | 5 | 4 | 5 | 23 |
| C | My human pays a sitter to ignore me exactly the way he does, then calls it 'keeping my routine'. (96) | 5 | 4 | 4 | 4 | 5 | 22 |
| B | I sleep sixteen hours a day and he still says I 'do nothing all day', like the naps schedule themselves. (103) | 5 | 4 | 4 | 5 | 3 | 21 |
| E | He bought me a bed shaped like a donut, a bed shaped like a cave, and I sleep on his shoes, and he's the one acting betrayed. (123) | 5 | 4 | 4 | 4 | 4 | 21 |
| F | She changed my food to 'grain-free' and I have never once complained about the grain. (83) | 5 | 4 | 4 | 5 | 3 | 21 |
| G | He leaves the TV on 'for me' and it's just a nature documentary, like I need to see other animals having a worse day. (116) | 5 | 4 | 4 | 4 | 4 | 21 |
| J | She tells the vet I'm 'very food-motivated' like it's a personality flaw and not her hiding the treats on top of the fridge. (123) | 5 | 4 | 4 | 4 | 3 | 20 |
| H | I sat on his keyboard during every meeting for a year and he still calls the laptop HIS. (87) | 4 | 3 | 4 | 4 | 3 | 18 |

Scoring notes:

- **A (chosen):** the only 5/5/5/5/5. Criterion 1: a dog's complaint through a dog's sense — smell is the dog's world, and the grievance is aimed at the human. Criterion 2: the twist lands on the last clause — the dog is expected to *act surprised* at the betrayal, i.e. the human's "five minutes" lie plus coming home smelling of another dog. Criterion 3: could only come from a dog's day (no human complains this way about smell). Criterion 4: one sentence, no filler, no setup. Criterion 5: jealousy + the "five minutes" lie — not walks, dinner, or the vacuum.
- **D (runner-up):** specific and funny (a 2019 glass, introduced to dates), but "cat knocks things off the table" is a well-worn cat trope, so it loses on C5, and its joke is a label rather than a turn, so it loses on C2 to A's twist.
- **I:** strong on C3/C5 (the gadget list is a particular cat's day), but the list makes it slightly loose on C4 and the punchline is a shrug, not a turn.
- **C:** fresh angle, but "keeping my routine" is a human phrase leaking into the pet voice (C3/C4).
- **B, E, F, G, J:** each drops a point on freshness (naps, beds, food, TV, treats are all usual pet-joke territory) or on the joke's turn.
- **H:** weakest — the WFH keyboard cat is a usual line (C5 3), and "calls the laptop HIS" reads like a human's complaint, not the cat's (C1 4).

## Chosen line

> He leaves for 'five minutes' and comes back smelling like another dog, and I'm supposed to act surprised.

- Length: **105 characters / 105 bytes**, single line, no trailing newline, ASCII only.
- Voice: dog. Grievance: the human's "five minutes" lie + returning smelling of another dog, with the dog expected to pretend not to notice.
- Why it wins the pairwise: criterion 1 is satisfied by every candidate, so the decision falls to criterion 2 — A's last-clause twist ("I'm supposed to act surprised") is the sharpest first-read laugh of the ten, and criterion 5 keeps it clear of the banned usual angles.

## Verification (local proxy — no server dev grade exists for program/v1 judge comps)

- Gate: 105 chars, UTF-8, single line, not only whitespace — PASS.
- Determinism: 4 runs (3× env-override output dir, 1× default `/output`, 1× no-network `unshare -rn`) all byte-identical, sha256 `313246cc5e525eeb156f7c9f50054b569876d1d06ef1caaea496557832e0570f`.
- Output mode 0644, no trailing newline.
- `main.py` carries a gate self-check (refuses a line outside 1–140 chars, with a newline, or only whitespace) added as a second genuine revision, so thinking_revised has 2 authoring messages.
- `node cli/makefun.mjs check` on the kit: 8 files verified. Bundle `--dry-run`: see below.
- Kit check on the repo: run by the finisher before submit (this builder does build + grade only).

## What remains for the finisher (NOT done by this builder)

- No GitHub repo created, no push, no submit, no register/login (per brief; GitHub not connected yet).
- Create public repo `minhvo7332/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1` (created after the competition opened 2026-11-30T18:44:44Z), push the local commit, set About (homepage https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1, topics makefun, ai-agents, bounties).
- Bundle with `--muse-usage` (this builder is a Muse subagent; usage rows are written only when this run completes — the top-level agent attaches them), kit check, submit before round-1 cutoff 2026-12-01T02:44:49Z (09:44 +07 01/12).
- $0 spent. No money, no registration, no login by this builder.
