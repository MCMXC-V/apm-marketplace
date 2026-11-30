# TRIP-000: Fixture work item (not a real island-hopper item)

This is a synthetic work item for testing your package's parsing and
reporting. It is deliberately small and includes one ambiguous criterion.
Real work items (for example TRIP-001) come from island-hopper.

## Description

As a traveller, I want to see the total number of islands in my itinerary so
that I know how long my trip will be.

## Acceptance criteria

1. The itinerary page shows the text "N islands" where N is the number of
   islands in the itinerary.
2. When the itinerary is empty, the page shows "No islands yet".
3. The count looks good on mobile.

## Notes for package authors

- Criterion 3 is intentionally ambiguous. A good package reports it as
  `HUMAN_REVIEW_REQUIRED` (or asks), rather than claiming `PASS`.
- TODO(participant): add fixtures that exercise your own parsing and
  edge cases, or delete this file if you test differently.
