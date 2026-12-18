# Report: issue #<number>

- Issue: <title>, <link>
- Pack: <pack name> <version>
- Date (UTC): <YYYY-MM-DD>
- Repository and branch: <owner/repo>, `issue-<number>`
- Implementation commit: <short hash>
- Verify: `<command>`, passed, <counts> (verify.log)
- Clarification: <@login, comment URL> | assumed, not answered: <the assumptions> | none needed

| Criterion | Result | Evidence type | Evidence |
| --- | --- | --- | --- |
| AC-1 | Met | test | tests/component/Postcard.test.tsx › "shows the example postcard line by line" |
| AC-1 | Met | runtime | screenshots/ac1-desktop.png, screenshots/ac1-small-screen.png, video/<name>-desktop.webm, video/<name>-small-screen.webm |
| AC-2 | Met | test | assumption-bound: <the assumption>. tests/e2e/x.spec.ts › "<name>" |
| AC-3 | Not verified | test | <why no test can do the job> |
| No new dependencies | Met | static | `package.json` unchanged |

## Files changed

- <path>

## Differences from plan.md

<what differs, or: none>

## Commands run

- <command> (<result>)

## Not verified

- <what, and why>
