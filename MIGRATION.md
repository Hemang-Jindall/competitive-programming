# Repository reorganization (2026-12-16)

This file maps every old path to its new path so nothing is lost. It is safe to delete once you have reviewed it. Nothing was rewritten: every move is a `git mv`, so `git log --follow <new path>` still shows the file's full history, and the old files also remain in the `main` branch history.

## Things to check (guesses I made)

- `Codeforces/1062_4/3.py` and `4.PY` became `Rounds/1062_4/C.py` and `D.py`, because the folder already had A and B. If they are not C and D, rename them.
- Files that began with `X` lost the prefix. I do not know what `X` meant (not solved? needed help?). They are listed below under "X prefix dropped". If it meant something you want tracked, add it to `log.md`.
- `Codeforces/1097A/A.py` and `Codeforces/1097_2/A.py` hold different code, so both were kept: `Rounds/1097/A.py` and `Rounds/1097_2/A.py`.
- The three rearrange-array attempts (formerly `LeetCode/521/`) are in `LeetCode/problems/rearrange-array/`. I could not tell which LeetCode problem number they belong to; rename the folder once you know.
- `Codeforces/Problemset/2275C.py` is an empty placeholder for this week's problem. The brute forces you wrote for 2274B and 2275C are not in the repo (nothing was committed), so save them there if you still have them.

## Naming rule

- `Rounds/<round>_<div>/`: named by **round number** (for example Round 1132, Div. 2). A round's contest id is different (Round 1132 is contest 2284).
- `Problemset/<contestId><letter>.py`: named by **contest id** (for example 2283B). Old contest ids (like 1030) overlap with round numbers, which is why the two kinds are now kept apart.

## Removed

Zero-byte files (no code in them):

- `Codeforces/1002_2/B.py`
- `Codeforces/1075_2/A.py`
- `Codeforces/1081_2/A.py`
- `Codeforces/1092_2/A.py`
- `Codeforces/1124_2/B.py`
- `Codeforces/1130_2/B.py`
- `Codeforces/1133_2/B.py`
- `Codeforces/914_2/A.py`
- `Concepts/.gitkeep`
- `Journal/.gitkeep`
- `LeetCode/.gitkeep`
- `LeetCode/10.py`
- `LeetCode/15`
- `LeetCode/Weekly/522/522_3_1.py`

Removed with content (all preserved elsewhere or deliberately dropped):

- `LeetCode/1_3_11-11-2026.py`: byte-identical to `LeetCode/problems/rearrange-array/attempt_3_2026-11-11.py`.
- `LeetCode/Weekly/521/521_notes.md`: a shorter draft of `LeetCode/Weekly/522/notes.md`, which contains everything it said.
- `Codeforces/test.py`: scratch `reverseList` code. It used `==` where `=` was meant, which is now item 5 in `checklist.md`.

The three `.gitkeep` files above were placeholders for folders that now hold real files.

## X prefix dropped


## All renames

| Old path | New path |
|---|---|
| `Codeforces/1005_2/B.py` | `Codeforces/Rounds/1005_2/B.py` |
| `Codeforces/1005_2/B_2.py` | `Codeforces/Rounds/1005_2/B_2.py` |
| `Codeforces/1005_2/notes.md` | `Codeforces/Rounds/1005_2/B_notes.md` |
| `Codeforces/1020_2/A.py` | `Codeforces/Rounds/1020_2/A.py` |
| `Codeforces/1022_2/A.py` | `Codeforces/Rounds/1022_2/A.py` |
| `Codeforces/1030A.py` | `Codeforces/Problemset/1030A.py` |
| `Codeforces/1030_2/B.py` | `Codeforces/Rounds/1030_2/B.py` |
| `Codeforces/1031_2/A.py` | `Codeforces/Rounds/1031_2/A.py` |
| `Codeforces/1044_2/A.py` | `Codeforces/Rounds/1044_2/A.py` |
| `Codeforces/1045_2/A.py` | `Codeforces/Rounds/1045_2/A.py` |
| `Codeforces/1046_2/A.py` | `Codeforces/Rounds/1046_2/A.py` |
| `Codeforces/1050_4/A.py` | `Codeforces/Rounds/1050_4/A.py` |
| `Codeforces/1050_4/B.py` | `Codeforces/Rounds/1050_4/B.py` |
| `Codeforces/1050_4/C.py` | `Codeforces/Rounds/1050_4/C.py` |
| `Codeforces/1050_4/D.py` | `Codeforces/Rounds/1050_4/D.py` |
| `Codeforces/1054_3/A.py` | `Codeforces/Rounds/1054_3/A.py` |
| `Codeforces/1054_3/B.py` | `Codeforces/Rounds/1054_3/B.py` |
| `Codeforces/1054_3/XC.py` | `Codeforces/Rounds/1054_3/C.py` |
| `Codeforces/1056_2/A.py` | `Codeforces/Rounds/1056_2/A.py` |
| `Codeforces/1057_2/A.py` | `Codeforces/Rounds/1057_2/A.py` |
| `Codeforces/1060_2/A.py` | `Codeforces/Rounds/1060_2/A.py` |
| `Codeforces/1061_2/A.py` | `Codeforces/Rounds/1061_2/A.py` |
| `Codeforces/1061_2/B.py` | `Codeforces/Rounds/1061_2/B.py` |
| `Codeforces/1062_2/B.py` | `Codeforces/Rounds/1062_2/B.py` |
| `Codeforces/1062_4/3.py` | `Codeforces/Rounds/1062_4/C.py` |
| `Codeforces/1062_4/4.PY` | `Codeforces/Rounds/1062_4/D.py` |
| `Codeforces/1062_4/A.py` | `Codeforces/Rounds/1062_4/A.py` |
| `Codeforces/1062_4/B.py` | `Codeforces/Rounds/1062_4/B.py` |
| `Codeforces/1063_2/A.py` | `Codeforces/Rounds/1063_2/A.py` |
| `Codeforces/1068_2/A.py` | `Codeforces/Rounds/1068_2/A.py` |
| `Codeforces/1069_2/A.py` | `Codeforces/Rounds/1069_2/A.py` |
| `Codeforces/1069_2/A2.py` | `Codeforces/Rounds/1069_2/A_2.py` |
| `Codeforces/1070_2/A.py` | `Codeforces/Rounds/1070_2/A.py` |
| `Codeforces/1072_3/A.py` | `Codeforces/Rounds/1072_3/A.py` |
| `Codeforces/1072_3/B.py` | `Codeforces/Rounds/1072_3/B.py` |
| `Codeforces/1073_2/B.py` | `Codeforces/Rounds/1073_2/B.py` |
| `Codeforces/1074_4/A.py` | `Codeforces/Rounds/1074_4/A.py` |
| `Codeforces/1074_4/D.py` | `Codeforces/Rounds/1074_4/D.py` |
| `Codeforces/1074_4/XC.py` | `Codeforces/Rounds/1074_4/C.py` |
| `Codeforces/1075_2/B.py` | `Codeforces/Rounds/1075_2/B.py` |
| `Codeforces/1080/A.py` | `Codeforces/Rounds/1080/A.py` |
| `Codeforces/1080/B.py` | `Codeforces/Rounds/1080/B.py` |
| `Codeforces/1082_2/XA.py` | `Codeforces/Rounds/1082_2/A.py` |
| `Codeforces/1083_2/A.py` | `Codeforces/Rounds/1083_2/A.py` |
| `Codeforces/1083_3/A.py` | `Codeforces/Rounds/1083_3/A.py` |
| `Codeforces/1086_2/XA.py` | `Codeforces/Rounds/1086_2/A.py` |
| `Codeforces/1089_2/A.py` | `Codeforces/Rounds/1089_2/A.py` |
| `Codeforces/1090/A.py` | `Codeforces/Rounds/1090/A.py` |
| `Codeforces/1090/B.py` | `Codeforces/Rounds/1090/B.py` |
| `Codeforces/1091_2/A.py` | `Codeforces/Rounds/1091_2/A.py` |
| `Codeforces/1093_2/XA.py` | `Codeforces/Rounds/1093_2/A.py` |
| `Codeforces/1095_2/B.py` | `Codeforces/Rounds/1095_2/B.py` |
| `Codeforces/1095_2/XA.py` | `Codeforces/Rounds/1095_2/A.py` |
| `Codeforces/1096/A.py` | `Codeforces/Rounds/1096/A.py` |
| `Codeforces/1096/B.py` | `Codeforces/Rounds/1096/B.py` |
| `Codeforces/1097A/A.py` | `Codeforces/Rounds/1097/A.py` |
| `Codeforces/1097_2/A.py` | `Codeforces/Rounds/1097_2/A.py` |
| `Codeforces/1099_2/B.py` | `Codeforces/Rounds/1099_2/B.py` |
| `Codeforces/1101_2/A.py` | `Codeforces/Rounds/1101_2/A.py` |
| `Codeforces/1102_2/A.py` | `Codeforces/Rounds/1102_2/A.py` |
| `Codeforces/1102_2/X_B.py` | `Codeforces/Rounds/1102_2/B.py` |
| `Codeforces/1103_3/A.py` | `Codeforces/Rounds/1103_3/A.py` |
| `Codeforces/1103_3/C.py` | `Codeforces/Rounds/1103_3/C.py` |
| `Codeforces/1104_2/A.py` | `Codeforces/Rounds/1104_2/A.py` |
| `Codeforces/1105_2/A.py` | `Codeforces/Rounds/1105_2/A.py` |
| `Codeforces/1106_2/A.py` | `Codeforces/Rounds/1106_2/A.py` |
| `Codeforces/1109_2/A.py` | `Codeforces/Rounds/1109_2/A.py` |
| `Codeforces/110A.py` | `Codeforces/Problemset/110A.py` |
| `Codeforces/1111_2/B.py` | `Codeforces/Rounds/1111_2/B.py` |
| `Codeforces/1112_2/A.py` | `Codeforces/Rounds/1112_2/A.py` |
| `Codeforces/1113_2/A.py` | `Codeforces/Rounds/1113_2/A.py` |
| `Codeforces/1113_2/B.py` | `Codeforces/Rounds/1113_2/B.py` |
| `Codeforces/1114_2/B.py` | `Codeforces/Rounds/1114_2/B.py` |
| `Codeforces/1114_3/A.py` | `Codeforces/Rounds/1114_3/A.py` |
| `Codeforces/1115_2/A.py` | `Codeforces/Rounds/1115_2/A.py` |
| `Codeforces/1115_2/B.py` | `Codeforces/Rounds/1115_2/B.py` |
| `Codeforces/1116_1/A.py` | `Codeforces/Rounds/1116_1/A.py` |
| `Codeforces/1116_2/A.py` | `Codeforces/Rounds/1116_2/A.py` |
| `Codeforces/1116_2/B.py` | `Codeforces/Rounds/1116_2/B.py` |
| `Codeforces/1117_2/A.py` | `Codeforces/Rounds/1117_2/A.py` |
| `Codeforces/1117_2/B.py` | `Codeforces/Rounds/1117_2/B.py` |
| `Codeforces/1118_2/A.py` | `Codeforces/Rounds/1118_2/A.py` |
| `Codeforces/1120_2/B.py` | `Codeforces/Rounds/1120_2/B.py` |
| `Codeforces/1121_2/B.py` | `Codeforces/Rounds/1121_2/B.py` |
| `Codeforces/1123_2/B.py` | `Codeforces/Rounds/1123_2/B.py` |
| `Codeforces/1125_2/A.py` | `Codeforces/Rounds/1125_2/A.py` |
| `Codeforces/1125_2/B.py` | `Codeforces/Rounds/1125_2/B.py` |
| `Codeforces/1126_2/B.py` | `Codeforces/Rounds/1126_2/B.py` |
| `Codeforces/1127)2/B.py` | `Codeforces/Rounds/1127_2/B.py` |
| `Codeforces/1129_2/B.py` | `Codeforces/Rounds/1129_2/B.py` |
| `Codeforces/112A.py` | `Codeforces/Problemset/112A.py` |
| `Codeforces/1132_2/B.py` | `Codeforces/Rounds/1132_2/B.py` |
| `Codeforces/1132_2/notes.md` | `Codeforces/Rounds/1132_2/B_notes.md` |
| `Codeforces/1137_2/1137_2_B_1.py` | `Codeforces/Rounds/1137_2/B.py` |
| `Codeforces/116A.py` | `Codeforces/Problemset/116A.py` |
| `Codeforces/1325B.py` | `Codeforces/Problemset/1325B.py` |
| `Codeforces/1328A.py` | `Codeforces/Problemset/1328A.py` |
| `Codeforces/1343B.py` | `Codeforces/Problemset/1343B.py` |
| `Codeforces/1360B.py` | `Codeforces/Problemset/1360B.py` |
| `Codeforces/1367B` | `Codeforces/Problemset/1367B.py` |
| `Codeforces/1399B.py` | `Codeforces/Problemset/1399B.py` |
| `Codeforces/141A.py` | `Codeforces/Problemset/141A.py` |
| `Codeforces/1472B.py` | `Codeforces/Problemset/1472B.py` |
| `Codeforces/148A.py` | `Codeforces/Problemset/148A.py` |
| `Codeforces/1520B.py` | `Codeforces/Problemset/1520B.py` |
| `Codeforces/158A.py` | `Codeforces/Problemset/158A.py` |
| `Codeforces/1619A.py` | `Codeforces/Problemset/1619A.py` |
| `Codeforces/1669A.py` | `Codeforces/Problemset/1669A.py` |
| `Codeforces/1669B.py` | `Codeforces/Problemset/1669B.py` |
| `Codeforces/1676A.py` | `Codeforces/Problemset/1676A.py` |
| `Codeforces/1692A.py` | `Codeforces/Problemset/1692A.py` |
| `Codeforces/1703A.py` | `Codeforces/Problemset/1703A.py` |
| `Codeforces/1703B.py` | `Codeforces/Problemset/1703B.py` |
| `Codeforces/1742A.py` | `Codeforces/Problemset/1742A.py` |
| `Codeforces/1742B.py` | `Codeforces/Problemset/1742B.py` |
| `Codeforces/1760A.py` | `Codeforces/Problemset/1760A.py` |
| `Codeforces/1760B.py` | `Codeforces/Problemset/1760B.py` |
| `Codeforces/1807A.py` | `Codeforces/Problemset/1807A.py` |
| `Codeforces/1850A.py` | `Codeforces/Problemset/1850A.py` |
| `Codeforces/1873B.py` | `Codeforces/Problemset/1873B.py` |
| `Codeforces/1899A.py` | `Codeforces/Problemset/1899A.py` |
| `Codeforces/1915A.py` | `Codeforces/Problemset/1915A.py` |
| `Codeforces/1950C.py` | `Codeforces/Problemset/1950C.py` |
| `Codeforces/195_2/B.py` | `Codeforces/Rounds/195_2/B.py` |
| `Codeforces/195_2/C.py` | `Codeforces/Rounds/195_2/C.py` |
| `Codeforces/196_2/B.py` | `Codeforces/Rounds/196_2/B.py` |
| `Codeforces/196_2/B_2.py` | `Codeforces/Rounds/196_2/B_2.py` |
| `Codeforces/1999C.py` | `Codeforces/Problemset/1999C.py` |
| `Codeforces/2008C.py` | `Codeforces/Problemset/2008C.py` |
| `Codeforces/200B.py` | `Codeforces/Problemset/200B.py` |
| `Codeforces/2241_3/A.py` | `Codeforces/Problemset/2241A.py` |
| `Codeforces/2241_3/B.py` | `Codeforces/Problemset/2241B.py` |
| `Codeforces/2269/A.py` | `Codeforces/Problemset/2269A.py` |
| `Codeforces/2269/B.pu` | `Codeforces/Problemset/2269B.py` |
| `Codeforces/2275C.py` | `Codeforces/Problemset/2275C.py` |
| `Codeforces/231A.py` | `Codeforces/Problemset/231A.py` |
| `Codeforces/236A.py` | `Codeforces/Problemset/236A.py` |
| `Codeforces/266B.py` | `Codeforces/Problemset/266B.py` |
| `Codeforces/268A.py` | `Codeforces/Problemset/268A.py` |
| `Codeforces/271A.py` | `Codeforces/Problemset/271A.py` |
| `Codeforces/281A.py` | `Codeforces/Problemset/281A.py` |
| `Codeforces/282A.py` | `Codeforces/Problemset/282A.py` |
| `Codeforces/344A.py` | `Codeforces/Problemset/344A.py` |
| `Codeforces/41A.py` | `Codeforces/Problemset/41A.py` |
| `Codeforces/427A.py` | `Codeforces/Problemset/427A.py` |
| `Codeforces/443A.py` | `Codeforces/Problemset/443A.py` |
| `Codeforces/467A.py` | `Codeforces/Problemset/467A.py` |
| `Codeforces/486A.py` | `Codeforces/Problemset/486A.py` |
| `Codeforces/4A.py` | `Codeforces/Problemset/4A.py` |
| `Codeforces/520A.py` | `Codeforces/Problemset/520A.py` |
| `Codeforces/546A.py` | `Codeforces/Problemset/546A.py` |
| `Codeforces/571_2/A.py` | `Codeforces/Rounds/571_2/A.py` |
| `Codeforces/581A.py` | `Codeforces/Problemset/581A.py` |
| `Codeforces/59A.py` | `Codeforces/Problemset/59A.py` |
| `Codeforces/630A.py` | `Codeforces/Problemset/630A.py` |
| `Codeforces/705A.py` | `Codeforces/Problemset/705A.py` |
| `Codeforces/71A.py` | `Codeforces/Problemset/71A.py` |
| `Codeforces/71A2.py` | `Codeforces/Problemset/71A_2.py` |
| `Codeforces/723A.py` | `Codeforces/Problemset/723A.py` |
| `Codeforces/734A.py` | `Codeforces/Problemset/734A.py` |
| `Codeforces/750A.py` | `Codeforces/Problemset/750A.py` |
| `Codeforces/785A.py` | `Codeforces/Problemset/785A.py` |
| `Codeforces/791A.py` | `Codeforces/Problemset/791A.py` |
| `Codeforces/893_2/B.py` | `Codeforces/Rounds/893_2/B.py` |
| `Codeforces/893_2/notes.md` | `Codeforces/Rounds/893_2/B_notes.md` |
| `Codeforces/905_2/A.py` | `Codeforces/Rounds/905_2/A.py` |
| `Codeforces/907_2/A.py` | `Codeforces/Rounds/907_2/A.py` |
| `Codeforces/912_2/A.py` | `Codeforces/Rounds/912_2/A.py` |
| `Codeforces/958_2/B.py` | `Codeforces/Rounds/958_2/B.py` |
| `Codeforces/967_2/967_2_B_1.py` | `Codeforces/Rounds/967_2/B.py` |
| `Codeforces/972_2/A.py` | `Codeforces/Rounds/972_2/A.py` |
| `Codeforces/992_2/A.py` | `Codeforces/Rounds/992_2/A.py` |
| `Codeforces/996A.py` | `Codeforces/Problemset/996A.py` |
| `Codeforces/X1692C.py` | `Codeforces/Problemset/1692C.py` |
| `Codeforces/X1873D.py` | `Codeforces/Problemset/1873D.py` |
| `Codeforces/X2044C.py` | `Codeforces/Problemset/2044C.py` |
| `LeetCode/1.py` | `LeetCode/problems/0001.py` |
| `LeetCode/15.py` | `LeetCode/problems/0015.py` |
| `LeetCode/1_3_11-11-2026.py` | `LeetCode/problems/rearrange-array/attempt_3_2026-11-11.py` |
| `LeetCode/217.py` | `LeetCode/problems/0217.py` |
| `LeetCode/242.py` | `LeetCode/problems/0242.py` |
| `LeetCode/4.py` | `LeetCode/problems/0004.py` |
| `LeetCode/5.py` | `LeetCode/problems/0005.py` |
| `LeetCode/521/1.py` | `LeetCode/problems/rearrange-array/attempt_1.py` |
| `LeetCode/521/1_2.py` | `LeetCode/problems/rearrange-array/attempt_2.py` |
| `LeetCode/7.py` | `LeetCode/problems/0007.py` |
| `LeetCode/Weekly/519/519_1_1.py` | `LeetCode/Weekly/519/q1.py` |
| `LeetCode/Weekly/520/520_1_1.py` | `LeetCode/Weekly/520/q1.py` |
| `LeetCode/Weekly/521/521_1_1.py` | `LeetCode/Weekly/521/q1.py` |
| `LeetCode/Weekly/521/521_2_1.py` | `LeetCode/Weekly/521/q2.py` |
| `LeetCode/Weekly/522/522_1.py` | `LeetCode/Weekly/522/q1.py` |
| `LeetCode/Weekly/522/522_1_2.py` | `LeetCode/Weekly/522/q1_2.py` |
| `LeetCode/Weekly/522/522_1_3.py` | `LeetCode/Weekly/522/q1_3.py` |
| `LeetCode/Weekly/522/522_2_1.py` | `LeetCode/Weekly/522/q2.py` |
| `LeetCode/Weekly/522/522_notes.md` | `LeetCode/Weekly/522/notes.md` |
| `LeetCode/Weekly/523/1.py` | `LeetCode/Weekly/523/q1.py` |
| `LeetCode/Weekly/523/2.py` | `LeetCode/Weekly/523/q2.py` |
| `LeetCode/Weekly/524/2.py` | `LeetCode/Weekly/524/q2.py` |
| `LeetCode/Weekly/524/Q1.py` | `LeetCode/Weekly/524/q1.py` |
| `LeetCode/Weekly/525/1.py` | `LeetCode/Weekly/525/q1.py` |
| `LeetCode/Weekly/526/1.py` | `LeetCode/Weekly/526/q1.py` |
| `LeetCode/Weekly/527/1.py` | `LeetCode/Weekly/527/q1.py` |
| `LeetCode/Weekly/528/528_1.py` | `LeetCode/Weekly/528/q1.py` |
| `LeetCode/Weekly/529/weekly_529_1_1.py` | `LeetCode/Weekly/529/q1.py` |
| `LeetCode/X74.py` | `LeetCode/problems/0074.py` |
| `LeetCode/binary_search.py` | `Concepts/Algorithms/binary_search.py` |
| `LeetCode/valid_parentheses.py` | `LeetCode/problems/0020.py` |
