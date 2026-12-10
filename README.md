# Discretionary Access Control (DAC) model — Independent Work 1, Variant 3

Information Security Risk Management and Compliance, Astana IT University.

Variant 3: **5 subjects (users), 4 objects**.

## Files

| File | Purpose |
| --- | --- |
| `matrix_generator.py` | Module 1: builds the 5 × 4 subject-to-object access matrix. The administrator gets Full Access (7) to every object; other users get random 3-bit values (0–7). |
| `dac_session.py` | Module 2: interactive DAC session — user identification, permission summary, `read`, `write`, `grant`, `quit` (plus `matrix`, `help`). |
| `demo_run.py` | Helper that replays the three test scenarios used for the report screenshots (`python demo_run.py 1`, `2` or `3`). |

## Permission encoding

| Bit | Weight | Right |
| --- | --- | --- |
| 2 (MSB) | 4 | Read |
| 1 | 2 | Write |
| 0 (LSB) | 1 | Delegate Rights |

`0` = Full Denial, `7` = Full Access. A right is checked by integer division by 2^(n−1) and testing whether the quotient is odd.

## Run

Requires Python 3.8+ (no external packages).

```
python dac_session.py        # new random matrix
python dac_session.py 7      # fixed seed: the same matrix every run (used in the report)
python matrix_generator.py   # print a generated matrix only
```

Users: `Admin` (administrator), `Nurlan`, `Aigerim`, `Daniyar`, `Madina`. Type `exit` at the `User:` prompt to close the program.

## Delegation rule

`grant` succeeds only if the current user holds the **Delegate Rights** bit on the object **and** the right being granted. The right is added to the receiver's matrix cell with a bitwise OR, so existing rights are kept.
