# Tests and fixtures

Every package must keep at least:

- `smoke-install.sh`: installs the package into an empty consumer repository
  and checks that `/deliver-item` is deployed. Keep it passing.
- One or more fixtures or tests that exercise your package's own behaviour.

`fixtures/work-items/TRIP-000.md` is a synthetic work item you can use to
test parsing and reporting without island-hopper.

TODO(participant): add the tests that match your design, for example a
fixture report that your report checker must accept, a sample run manifest,
or a script that checks a report contains one result per criterion.
