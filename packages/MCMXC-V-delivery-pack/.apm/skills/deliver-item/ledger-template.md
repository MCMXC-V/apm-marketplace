# Ledger: issue #<number>

| Time (UTC) | Step | Action | Result |
| --- | --- | --- | --- |
| 14:02 | Read the issue | added after the branch was created: gh issue view 3; 8 criteria | 1 [NEEDS CLARIFICATION] found |
| 14:03 | Read the issue | waiting for an answer to: <the question> | Waiting |
| 14:30 | Resume | switched to issue-3, read the ledger and the plan, answer by @<login> at <comment URL> | Carrying on from Read the issue |
| 14:31 | Assumed | <the question>. Assumption: <the assumption> | assumption-bound |
| 14:32 | Check the start | npm run verify | Passed, 38 tests |
| 14:40 | Tests first | Added tests/component/Postcard.test.tsx | 5 failing, as expected |
| 14:55 | Commit | Deliver #3: <issue title> | committing |
| 14:56 | Verify | npm run verify > verify.log | Passed, 46 unit and component tests, 8 browser tests |

One row per stage, appended with its own command when the stage ends. Time is the output of `date -u +%H:%M`. The `Waiting`, `Resume` and `Assumed` rows appear only in runs that need them.
