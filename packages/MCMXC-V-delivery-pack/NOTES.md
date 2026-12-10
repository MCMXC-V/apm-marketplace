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

## E. Run it twice

- What differed between the two plans, and what rule would stop it?


