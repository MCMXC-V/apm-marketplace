# Notes: `<github-user>-delivery-pack`

<!-- Your notes: one section per week 1 block. It comes with the basic pack, so your copy has it too. It isn't published with your pack. -->

## A. The basic pack's run

Tokens (`/usage`): Input 80 Output 31.1K Cache read 3.5M Cache write 75.4K· Time: API 3m 43s Active 13m 47s· Times I stepped in: 2
- What did it read? *(the tool calls in the session)* 
gh issue view 1, git status, package.json, and the file list of src/ and tests/, Code, Tests, Config
- What did it decide without asking? *(the diff, next to the spec)* Where the postcard goes: after the stop list, before Reset trip. Write my postcard is a full-width primary button.Pressing Write my postcard again doesn't close the postcard; it only moves focus back to its heading. There's no close button. And 9 more points
- Where did it guess? *(its messages, and the `[NEEDS CLARIFICATION]` item)*
Wrong guesses about the environment (It assumed the clipboard would hold \n, but Windows stores \r\n.) 
Guesses about what the requirements mean (It read "the postcard closes" as "it stays closed even when a stop is added again".)
- Where would I have stepped in? 
"Issue #1 leaves open whether screen readers should read the postcard's emoji line (🏙️⛰️🏛️). Which do you want?"
"The issue also asks for transcript.md and a Reflection issue in apm-marketplace. Should I handle those?"
"Should I push issue-1 and open a pull request?"
- What did its own list of decisions leave out?
- **Screen reader output** was not checked with a real screen reader. The emoji line's `aria-hidden` and the live-region messages are checked through the DOM in tests only.
- **Clipboard failure in a real browser** is tested only with a mocked rejection in jsdom; the browser tests grant clipboard permission.
- **Other browsers:** browser tests and evidence ran in Chromium only (the project's configuration).
- Not produced, by the user's choice: `transcript.md` and the apm-marketplace Reflection issue.

## B. Audit

| Criterion marked `Met` | Does its test check what the criterion says? | What I broke, and did a test fail? |
| --- | --- | --- |
| Keyboard only or 320 px wide: can open and copy; clear accessible button names; postcard has a heading |Yes  |rename  "Copy postcard" |
|  |  |  |


## C. Plain prompt

Tokens:Input 32; Output 18.9K; Cache read 1.4M; Cache write 81K  · Time: API 2m 4s Active 3m 16s· Times I stepped in: 1

- What did the basic pack add, and what did it cost?
The basic pack mainly added process discipline: it ran verify on a clean start before changing anything and left a more detailed report (commands run, verify.log line references). It added little to the result itself: the plain prompt also asked about the emoji line, covered all 7 criteria with tests, and left a plan, screenshots, video and verify.log, probably because AGENTS.md already describes the evidence. The plain prompt was cheaper: the basic pack used about 1.6× the output tokens (31.1K vs 18.9K), 2.5× the cache reads (3.5M vs 1.4M) and 1.8× the API time, and needed one more intervention; only its cache writes were slightly lower (75.4K vs 81K). This is one run each, so the difference may partly be chance.

## D. Change log

| Version | What I changed | What I expected | What happened |
| --- | --- | --- | --- |
| 0.1.0 | Copied the basic pack under my name and added one line to Verify: print how many tokens the verification step spent | The run reports the token cost of verification | Issue #1 delivered and pushed on request (48 unit/component and 8 browser tests). It asked about the emoji line before writing code and counted the verification tokens |
| 0.1.1–0.1.3 | Restate the goal, list requirements and acceptance criteria, in a visible message before any change | The three items appear before the agent touches anything | Did not work: in the runs on issue #1 it went to the question dialog or to the code without that message, and the three items showed up only in the final reply |
| 0.1.4 | Mark ambiguous, contradictory or missing decisions as `[NEEDS CLARIFICATION]`, ask, and end the turn | It asks and waits, even without the hint sentence in the issue | On issue #2 while it had no open item, it delivered without asking. After the item about screen readers was added to the issue, it asked and waited, with no branch or file changed |
| 0.1.5 | New Plan step: `plan.md` with criterion, approach and proof before any code | The plan exists before the first source file | Worked: it asked, waited, wrote `plan.md` before the code, and recorded the differences under "Changes to the plan" |
| 0.1.6 | `tasks.md` next to the plan, also before code, ticked one task at a time | Both files exist before code, and ticks follow the work | It asked and waited, wrote both files before the code and delivered issue #2 (51 unit/component and 7 browser tests). Ticking only partly worked: tasks were ticked in batches, and the report says so |
| 0.1.7 | A behaviour the issue says nothing about counts as a missing decision; `plan.md` starts with **Decisions** (from section E) | Every run asks about the close button and records the answer | Run once, with 0.1.8, on issue #2: it asked about the close button and recorded who decided. 0.1.8 also added "start from `main`" |
| 0.2.1 | Live ledger: a row per stage in `.verification/issue-<n>/ledger.md`, time from `date -u`, append only, never deleted | `ledger.md` exists with rows for each stage and times from during the run | Run 1 on issue #3: `ledger.md` exists with a row per stage, but it was written once, 1 s before the commit (file time 17:15:09 UTC; `plan.md` was written at 17:13), the first row has a placeholder time `17:1x`, and four stages share 17:15. Format and stage list were right |
| 0.2.2 | Each ledger row is its own `echo "...$(date -u +%H:%M)..." >> ledger.md` right after the stage; no placeholder times; times before the branch exists are read from the clock and remembered, else `not recorded` | Times differ by stage and the file's last write is at the end of the run, not before the commit | Run 1 again on issue #3: improved. Every row has a real time that matches the file times (branch 17:23:44, `plan.md` 17:24:04, `verify.log` 17:25:19, commit 17:25:51), no placeholder, rows before the branch are marked as added after it. Still missing: a row for the commit stage. I can't tell from the files whether rows were appended one by one: `ledger.md` was last written at 17:25:50, with `report.md` |
| 0.2.3 | The commit is a ledger stage: append its row just before `git commit` so it is in the commit | The ledger ends with a Commit row | Run 1 on issue #3: worked. The ledger has all 8 stages including the Commit row, which is in the commit. Times match the file times (branch 17:45:39, `plan.md` 17:46:02, `verify.log` 17:47:15, commit 17:47:48), no placeholders, rows before the branch marked as added after it, and counts match `verify.log` (51 unit/component, 9 e2e). Plan, Tests first and Implement share 17:46, so I can't prove from the files that rows were appended one by one |
| 0.2.4 | End of run: code and tests committed first, then `verify`; run details (issue, pack name and version, date, repo and branch, implementation commit, verify result) at the top of `report.md`; one type per evidence row; evidence committed on its own, then a `git ls-tree` check that names what is missing; Reflection drafted, created only on yes | Run details present, evidence commit after the implementation commit, missing files named | Run 2 on issue #3: mostly worked. Run details were at the top and matched `verify.log` (pack 0.2.4, implementation commit `d883d60`, 46 unit/component and 8 browser tests); code and tests were committed first, then `Evidence for #3` on its own with no code after; the `git ls-tree` check found everything (report, ledger, verify.log, plan, tasks, 10 screenshots, 2 videos). Problems: it wrote the code before `plan.md` and the tests (the ledger says so, rows marked `added late`, and Implement, Plan and Tests all at 18:02), the Verify row said "exit code see report", the check row named `transcript.md` as missing though it isn't required, and AC-4 to AC-7 mixed test and runtime evidence in one row |
| 0.2.5 | Gate in Implement: no file outside `.verification/` before `plan.md`, `tasks.md` and the Plan row exist, and failing tests are recorded before the code; the Verify row says passed or failed with counts; `missing: none` in the ls-tree check; two evidence types, two rows; `added after the branch was created` in Action | Plan before code, failing tests recorded, no vague rows | Run 2 again on issue #3 (run with 0.2.6): worked. Plan came before the tests and code; 14 failing tests were recorded before the implementation; the Verify row had counts (53 unit/component, 10 browser); the check row said `missing: none` (5 files, 16 screenshots, 2 videos); test and runtime evidence were in separate rows; the marker `added after the branch was created` was in Action. Implementation commit `4570236`, evidence `6d268d2`, no code after it. Reflection was drafted and not created |
| 0.2.6 | Questions are asked one at a time, one per message with a recommended answer, not as a numbered batch | Each question gets its own message and answer | Run on issue #3: not really tested. Only one question was asked ("approx."), so I can't see "one at a time". The pack also decided where the total sits on its own, as a "read-only display", although the 0.1.7 rule asks about every new UI element. To test it I need a run with two or more questions, which Run 3 will give |
| 0.2.7 | Stop: at a question it can't go on without, the pack creates `issue-<n>`, writes a `waiting for an answer to <question>` ledger row, commits the ledger on that branch, prints each question in its own block and posts nothing on GitHub; the branch of a waiting run is never deleted | The run ends at the `[NEEDS CLARIFICATION]` with a committed ledger and a copyable question | Run on issue #3: worked. It stopped before any code, created `issue-3` and committed only `ledger.md` (`d0ceb7b`, "Waiting for an answer on #3") with the row `waiting for an answer to: should the total carry an "approx." label?`, Result `Waiting`; the question was printed with where it comes from, why it matters and a recommendation; nothing was posted on GitHub (still one comment, the grill-spec one) |
| 0.2.8 | Resume: when `issue-<n>` has a ledger that ends in `Waiting`, switch to it, read ledger, plan and `gh issue view --comments`, record who answered and where (login and comment URL), carry on from the last finished step without redoing earlier ones; a `Clarification` line in the report's run details | A new session carries on after the answer, nothing redone, and the report says who answered | Run 3 on issue #3: worked, with one gap. The new session switched to the waiting `issue-3`, read the ledger and the issue, picked the right comment (the answer at 18:31:16, not my question at 18:30:37), and logged `Resume` with @MCMXC-V and the comment URL; the same went into Decisions and the report's `Clarification` line. The six waiting rows stayed, nothing was redone or lost (the run had stopped before any plan), and the answer ("approx." in the total) is in the code and the live region. Gap: it skipped the baseline `verify` ("not run on main", row added late) and wrote the plan before the Check the start row, so there is no proof that the tests passed before the change |
| 0.2.9 | Resume skips only `git switch main` and creating the branch; `setup` and the baseline `verify` still run before the plan unless the ledger has a passed `Check the start` row | The resumed run has a Check the start row with a passed `verify` before the Plan row | Worked in the later resumed runs on issue #3: the resumed session ran `Check the start` (the baseline `verify` on the branch, passed) before the Plan row, instead of skipping it |
| 0.2.10 | Assume: when told to go on without an answer, the pack takes its recommended answer, logs an `Assumed` row, records it in Decisions as not answered, and every `Met` that depends on it starts its Evidence with `assumption-bound: <the assumption>` | Those rows are marked, the others are not | Run 4 on issue #3, first try: the pack found my answer in the comments and used it, so there was no `Assumed` row; only the wording of the label was marked `assumption-bound`. After I changed the answer comment to "answer withheld for the test" and ran it again: worked. It wrote an `Assumed` row (no label), recorded it in Decisions as "assumed by the pack, not answered", put `assumed, not answered` in `Clarification`, and marked 7 test rows (AC-1, 3 to 8) `assumption-bound`. Gaps: AC-2 ("same tests") and the grouped runtime row for AC-1 to AC-8 were not marked, though the screenshots depend on the assumption |
| 0.2.11 | Every row that depends on the assumption is marked `assumption-bound`: also "same tests" rows and runtime rows; criteria aren't merged into one row | AC-2 and the runtime rows are marked | Worked, checked in the run on pack 0.2.13 with no answer (issue #3, `272e90d`, evidence `e36469c`): all 16 rows for AC-1 to AC-8 (`test` and `runtime`) start with `assumption-bound: no "approx." label on the total`, including the "same tests" row for AC-2 and the runtime rows that were grouped before. Rows that don't depend on it (FR-2, FR-7, the table, dependencies, lint) are not marked. Before 0.2.11, in the 0.2.10 run, 7 of 9 dependent rows were marked |
| 0.2.12 | Required rules check: decide resume by the branch `issue-<n>`, not by the current checkout; ask where a new UI element appears; an existing test may change only to be at least as strict, and the change is recorded; a criterion without a test states why | Fewer silent guesses and no stop on a finished delivery in another branch | Not run on its own: the rules (decide by the branch, ask where a new UI element appears, existing test only stricter and recorded, reason for a criterion without a test) showed up in the run below: the existing journey test was made stricter and recorded under Changes to the plan, and no stop on a finished delivery in another branch |
| 0.2.13 | Moved the ledger and report layouts into `ledger-template.md` and `report-template.md` in the skill's folder; `SKILL.md` keeps the rules and points to them | Nothing breaks: one more run gives the same ledger, report and commits | Run on issue #3 (Stop, then Resume, with the templates): nothing broke. Run details, typed criteria table (separate rows for `test`, `runtime` and `static`), ledger with `Waiting` and `Resume` rows, and `verify.log` were all there; code `a92c579` and `2593967`, evidence `887596d` on its own, `missing: none`. Two notes: it ran the evidence walkthrough before committing and verifying (the code did not change after, so the screenshots are valid), and the first `verify` failed on an existing test it had planned to update but had not |
| 0.2.14 | Runtime evidence in words for any project: every criterion a person can see gets runtime evidence besides a test, recorded the way `AGENTS.md` describes and cited as `runtime`; a walkthrough is code, written with the tests and committed in the implementation commit; one image per size is checked; a video not watched goes under Not verified | Each visible criterion has a runtime row with screenshots at both sizes and a video, and the commit order holds | Run on issue #3 (Stop, then Resume): worked. Every criterion a person sees has its own `runtime` row, with 20 screenshots at both sizes named after the criterion and a video per size; the walkthrough was written with the tests and is in the implementation commit `a234a91`, evidence `04ff88d` on its own; two images were opened and the videos are under Not verified. The videos are about 60 s long |
| 0.2.15 | Every `runtime` row cites the video files as well as the screenshots, at every size (also in `report-template.md`) | Block C's "Done when": the video is cited in the criteria table | Run on issue #3: worked. All 9 `runtime` rows cite the screenshots at both sizes and both videos; implementation `02373a7`, evidence `ea156fb` with no code. It did not stop: it read the comments and took the earlier answer, though the skill did not say to and the run before had stopped on the same comments. The videos are cited under `Met` but listed as not watched; the baseline `verify` ran on the new branch, not on `main` |
| 0.2.16 | A fresh run reads the issue comments too: a comment that clearly answers an open question is used and recorded, and the run doesn't stop for it | Whether a fresh run stopped was left to chance | Run on issue #3 (frozen baseline, Stop then Resume): worked. It stopped on two questions, resumed from the ledger with the comment answer, and every criterion was Met with test and runtime evidence; Reflection #51; videos not watched |
| 0.2.17 | `/grill-spec` also asks where a new visible thing appears (and whether it shows when empty), and which criterion checks each non-functional requirement | My pack stopped to ask where the total goes, and FR-7 (320 px) had no criterion; the grill missed both | *(not run yet)* |

## E. Run it twice

- What differed between the two plans, and what rule would stop it?

Both runs: pack 0.1.6, issue #2, branches `own-pack-run-1` and `own-pack-run-2`.

**What differed**

- **Close button (biggest).** Run 1 asked about it and recorded the answer in `plan.md`. Run 2 never asked and chose "no close button" without recording it.
- **Browser tests.** Only run 2 had e2e tests for the example postcard and for a failed copy.
- **No network requests.** Run 1's plan named the test that checks it; run 2's did not.
- **Screen reader limit.** Only run 2's plan said it can't be proved by a test.
- **Repeated copy message.** Implemented differently, same behaviour.

Same in both: every criterion had a test, the same `src` files changed, the emoji line answer.

**Rule I'll add** (in 0.1.7): a behaviour the issue says nothing about is a missing decision. For each new UI element, check how it opens, how it closes, what pressing its button again does, and what survives a reload; ask about every one the issue doesn't answer. `plan.md` starts with a **Decisions** section saying what was decided and by whom.

Also added in 0.1.9, for the smaller differences: an e2e test for everything the user sees or does (success and failure), a plan row for each non-functional requirement, and a **Not provable by tests** section. 0.1.8 (always start from `main`) is not from this comparison.

| Run | Input | Output | Cache read | Cache write | Wall clock |
| --- | --- | --- | --- | --- | --- |
| 1 | 28 | 19.4K | 1.03M | 74.8K | 7m 44s |
| 2 | 28 | 20.4K | 1.07M | 69.8K | 3m 24s |

Tokens are summed from the session logs up to delivery, not read from `/usage`. Wall clock includes waiting for my answers, so the two times don't compare.


## 2A. My spec

- Spec: [MCMXC-V/island-hopper#3](https://github.com/MCMXC-V/island-hopper/issues/3), Show total travel time of the route in My Trip
- The grill's best question, and what it changed:
  > Today the `role="status"` live region holds one message, set by each action (for example "Added Paphos to My Trip." or "Moved Paphos to stop 1 of 3."). The spec says a change to the total is announced there, but not how that fits with those existing messages. This matters because the region can only announce one thing at a time, and a test needs to know the exact text.
  >
  > How should the announcement work?

  What it changed: I chose to append the total to the action's own message. FR-5 now says that, and AC-8 now says the live region text contains the new total after the action's message. It also led to a second question, which made FR-5 and AC-8 say that an unchanged total (first stop added, swap of two stops, reset) is left out of the message. The last change was a new proof note: AC-8's proof must show the status region text.
- What I fixed in `/grill-spec` after the first try:
  > Questions that changed nothing: none. All 4 changed the spec.
  > Two things to check:
  >
  > - Under Q2, I wrote the second half of AC-8 ("given the total does not change, the message contains no total") as the direct consequence of your answer. I also treated reset as covered by the same rule.
  > - For Q4, I took your "Show 'approx.' label?" as the open question itself, not as a decision.
  >
  > Apply this to issue #3?
- The criterion that was hardest to make provable, and how I rewrote it: AC-8, the live region. At first it only said the change is announced, which no test can check exactly, because the region already holds one message per action. After the grill it says the region's text contains the new total after the action's message, and no total when the total does not change, with a proof note that the proof must show the text of the `role="status"` region itself.

## 2B. The gap

- What my week 1 run was missing, or had wrong, against the Required table:
  (`own-pack-run-1`, `.verification/issue-2/`: my fork's postcard issue is #2, not #1)
  - No `ledger.md` at all (rubric A: 0 of 10).
  - `report.md` has the issue link but no pack name, pack version or date (2 of 8). It also has a token-use section, which belongs in `NOTES.md`, not the report.
  - Commit order: one commit (`f55800b`) holds the code, the tests, `report.md` and `verify.log`, so the implementation commit doesn't come before the last change to the evidence (0 of 2).
  - Criteria table: results and evidence are specific, but evidence types are merged (`test, runtime`, `static, test`), so a row doesn't say which evidence has which type.
  - `verify.log` and the runtime evidence (screenshots and video, desktop and 320 px, walkthrough committed) are fine; `plan.md` and `tasks.md` are there too.
- What my pack asked and guessed on its first run of my spec:
  (the existing run on `issue-3`, commit `bf120fd`, pack 0.2.0; read from `plan.md` and `report.md`)
  - **Asked** (3 decisions, each recorded as "User accepted my recommendation"): whether the total gets an "approx." label; where the total sits and whether it shows on an empty trip; the live-region format (action text, a space, `Total travel time: X.`, only when the total changed).
  - **Guessed:**
    - Added a small "Approximate driving time" note under the total, outside the figure. My answer didn't cover a new UI element; it is a compromise on the "approx." question.
    - Changed an existing e2e assertion (`Moved Troodos to stop 2 of 3.`) to include the appended total. AC-8 requires it and the plan says so, but it is an edit of an existing test.
    - Decided on its own that screenshots and video are produced only "if requested", and labelled every criterion `test`. The default rule asks for test and runtime for anything a person sees.
  - **Left out:** no ledger, no run details (pack name, version, date), no screenshots or video, one commit for code and evidence, no token use.
  - Could not check: the session itself, so "asked" comes from the Decisions table, not from the conversation.

- What happened when it resumed in a new session, and anything it redid or lost:
  - Each time, the new session switched to the waiting `issue-3`, read the ledger and the issue, and logged `Resume` with the login and the comment URL; the same went into Decisions and the report's `Clarification` line.
  - It chose the right comment: the answer after the waiting commit, not my question or older comments. A comment I only edited was not found, because it was created before the waiting commit; I had to post a new one.
  - Nothing redone or lost: the waiting rows stayed at the top of the ledger and new rows were appended. The runs had stopped before the plan, so there was little to redo.
  - What I had to fix: the first resume skipped the baseline `verify` and wrote the plan before the check row (fixed in 0.2.9); a run started on a branch with a finished delivery asked what to do instead of starting from `main` (fixed in 0.2.12); at one point the pack read the answer in the comments in a fresh run, so I changed the comment to test the Assume path.
  - Not tested: resuming a run that stopped after the plan or after some code, where "carry on from the last finished step" would really matter.


*(Add a change-log row in section D for each change.)*

## 2C. Runtime evidence

- The example video's length before my fix: 1.32 s (desktop) and 1.36 s (320 px) · after: 15.4 s and 13.7 s (measured from the webm headers, no ffmpeg here)
- What I changed in the recorder:
  - `tests/evidence/fixtures.ts`: a caption stays at least 2.2 s, longer for long text (70 ms per character); `highlight()` waits 0.9 s so the outline is seen before the click; `shot()` holds the moment for 1.8 s after the screenshot.
  - `playwright.evidence.config.ts`: `slowMo: 500` so every click and key press is paced, and a 180 s test timeout.
  - Committed to `main` of my fork as `559b9fc` "Pace the evidence videos".
  - A second fix, `35640cd` "Hold evidence captions until the proof is on screen": in the first version `caption()` waited right away, so on 320 px the caption was held while the page still showed the previous place, and only then scrolled to the My Trip panel it described. Now `caption()` doesn't wait; `highlight()` (after it scrolls to the proof) and `shot()` wait until the caption has been on screen long enough. That moved the video from 17.9 s and 17.0 s to 15.4 s and 13.7 s.
  - `npm run verify` passes after both (39 unit/component and 4 browser tests).
  - Watched both sizes: the caption is readable in full (on 320 px it wraps to two lines) and, after the second fix, it is on screen together with the map and the numbered stops it names. Two things went wrong on the way and are mine: I ran `verify` right after recording and it wiped `test-results/`, and a video player holding a file made the next recording fail with `EBUSY`.
- One thing my feature's video showed that the tests didn't, or the other way round: at 320 px the Add buttons are far above the My Trip panel, so when I add a stop the new total is off screen, and "1 h 0 min" wraps in the middle of the value. The tests only check that the text is visible and that nothing scrolls sideways. (From the videos of the run on pack 0.2.14, `a234a91`.)

## 2D. Baseline and ship

Version: 0.2.16, frozen. Branch `issue-3`: `88090dc` (waiting) → `5fec9d7` (code) → `a0611ef` (evidence), pushed. Reflection: [apm-marketplace#51](https://github.com/calum-tomeny-epam/apm-marketplace/issues/51).

The baseline run on `issue-3` was against the spec before this block's fix, so its report has no AC-9 row. AC-9 came from that run (FR-7 had no criterion), and the report's `FR-7 320 px` rows cover the same check. I didn't edit the report or rerun, so the baseline stays as the pack left it.

I watched both baseline videos (`a0611ef`, desktop and 320 px): each caption matches what is on screen at that moment. The report lists them as not watched because the pack itself didn't open them.

| Tokens (`/usage`, both sessions) | Time | Times I stepped in |
| --- | --- | --- |
| Input 1.5K · Output 26.2K · Cache read 2.58M · Cache write 128.3K, about 2.74M in all, $1.04 (stop: 0.43M; resume: 2.31M, with the Reflection) | API 2.5 min; 7 min on the ledger (10:25–10:32 UTC), including the wait for my answer | 3: the answer comment on the issue, starting the second session, "yes" to the Reflection |

- What did the proof cost, compared with `own-pack-run-1`? Is the gap bigger than the drift between your two week 1 runs? About 2.74M tokens against 1.12M (2.4 times, +1.6M), and 26.2K output against 19.4K. My two week 1 runs differed by about 0.04M (1.12M and 1.16M), so the gap is far bigger than the drift. It is not all the cost of proof: this is another spec (#3, not #2), two sessions instead of one, the count includes the Reflection, and the week 1 numbers were summed from session logs up to delivery, not read from `/usage`. Time doesn't compare either: both include waiting for my answers.
- Spec gaps found while closing the gap (my list for this block):
  - The spec doesn't say where the total sits or whether it shows on an empty trip (FR-1 only says "My Trip shows"). The pack asked in some runs and decided alone in others.
  - AC-8 changes the text of the existing status messages, so an existing exact-text e2e assertion (`Moved Troodos to stop 2 of 3.`) must change. The spec doesn't say so.
  - The "approx." question leaves the wording and the position of the label open ("approx. 1 h 50 min" or a note beside it?), and the criteria assert the exact strings.
  - No proof note asks for runtime evidence for the criteria a person sees (AC-1 to AC-6), so the pack decided by itself whether to take screenshots and video.
  - 320 px is a requirement (FR-7) but has no acceptance criterion, so nothing says what its proof must show.
- What I changed in my spec after the run, and why: FR-1 now says where the total is and that an empty trip shows it (the run stopped to ask); FR-5 says the existing status messages keep their text (an exact-text test had to change); added AC-9 for 320 px (FR-7 had no criterion, and the value wrapped); the [NEEDS CLARIFICATION] stays open but says what the text would be if the answer is yes. Commented the same on issue #3.

## 3. The bottle

- The spec on my board: *(link)* · Question asked: · Answered by:
- What went wrong on a spec my pack wasn't tuned for?
- What my audit of my spec's delivery found, and the break I tried:
- What my spec's auditor found in my delivery:
