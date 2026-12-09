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

Tokens: · Time: · Times I stepped in:

- What did the basic pack add, and what did it cost?

## D. Change log

| Version | What I changed | What I expected | What happened |
| --- | --- | --- | --- |
| 0.1.0 |  |  |  |

## E. Run it twice

- What differed between the two plans, and what rule would stop it?


