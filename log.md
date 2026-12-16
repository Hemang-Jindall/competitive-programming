# Problem log

One row per problem attempted, solved or not. The Saturday review reads from this table.

- **Result:** AC, or Parked
- **Hint:** highest level used (0 none, 1 tags, 2 one hint, 3 editorial key idea, 4 editorial code)
- **Error code:** K knowledge, O missed observation, I implementation, P performance, R misread statement

| Date | Problem | Rating | Tags (after) | Result | Hint 0-4 | Time | Error code | Bug | Pattern | Redo result |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-16 | CF 2274B |  |  | Parked | 0 | parked |  |  |  |  |
| 2026-12-16 | CF 2275C |  |  | Parked | 0 | parked |  |  |  |  |
| 2026-12-16 | CF 2276C |  |  | Parked | 0 | parked |  |  |  |  |
| 2026-11 | CF 2283B (backfill) |  |  | AC (cold redo) | 0 | TLE first try | I, P | `s = s.sort()` returns None; missing `t` loop; printed last `total` instead of `max_count` | Keep the smallest element x and count how many elements it divides; answer is n minus the best count | Solved cold the next day |
| 2026-11 | CF 2284B (backfill) |  |  | Solved after a solution | 4 |  | O | Slice and `print(*list)` unfamiliar | Put the k largest ascending, then the rest descending | Redo cold: pending |

Rows marked backfill were reconstructed from existing notes on 2026-12-16.
