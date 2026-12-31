# CF 2062B: Clockwork (900)

**Result:** AC on 2026-12-31 after the review. Tried first on 2026-12-28 and couldn't solve it. Highest hint: 3 (key idea).
**Error code:** I (idea)

## Post-mortem

1. I understood the question and got an idea of what kind of solution it needed from the constraints.
2. I felt overwhelmed coming up with the greedy idea of finding out whether a sequence goes on forever or not.
3. I could have arrived at the solution by testing enough small cases and looking at the pattern of YES and NO. A cycle that comes back to the original position after a few seconds goes on forever.

## Key idea

Clock `i` has to survive one trip to the farther end of the line and back. Standing on clock `i` (0-indexed), the farther end is `max(i, n-1-i)` steps away, so the trip takes `2 * max(i, n-1-i)` seconds. The clock needs a time strictly greater than that: `a[i] > 2 * max(i, n-1-i)`. YES if every clock passes, NO if any fails.

## Redo

Cold redo from a blank file: pending (due around 2026-01-02 to 2026-01-03).
