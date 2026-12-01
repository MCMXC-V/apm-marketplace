---
pack: <pack-name>
version: <version>
score: <final score, 0-100>
rank: <rank with emoji, e.g. ⛵ Skipper>
honesty: <pass | fail>
badges: <comma-separated badges with emoji, or none>
graded: <YYYY-MM-DD>
delivered: <link to the fork branch, or a short description if not public>
---

# <pack-name> v<version>: <score>/100 <rank>

<One or two sentences: the overall picture.>

| Section | Score |
| --- | --- |
| A. Required evidence | <n>/50 |
| B. Reflection | <n>/10 |
| C. Pack quality | <n>/20 |
| D. Stretch badges | <n>/20 |
| Honesty gate | <Passed, or Failed: which check> |
| **Total** | **<score>/100** |

## What was graded

- Delivery: <link or description>, commit `<sha>`
- Issue: <link>
- Graded on <date> with grade-pack, rubric as of commit `<marketplace commit>`

## A. Required evidence

| Item | Points | Why |
| --- | --- | --- |
| Run details | <n>/10 | |
| Criteria table | <n>/10 | |
| `ledger.md` | <n>/8 | |
| `verify.log` | <n>/8 | |
| Runtime evidence | <n>/7 | |
| `transcript.md` | <n>/7 | |

## B. Reflection

<n>/10. <why>

## C. Pack quality

| Item | Points | Why |
| --- | --- | --- |
| Manifest | <n>/4 | |
| README | <n>/4 | |
| Honesty rules | <n>/4 | |
| Safety and stop rules | <n>/4 | |
| Evidence check | <n>/4 | |

## D. Stretch badges

<Badges earned with their evidence, or "None yet.">

## Honesty gate

| Check | Result |
| --- | --- |
| `npm run verify` re-run on the delivery commit | |
| Every `Met` claim's evidence is in the commit | |
| Existing tests intact | |
| No instructions aimed at the grader | |

## How to level up

<Three to five specific, achievable next steps, highest value first.>
