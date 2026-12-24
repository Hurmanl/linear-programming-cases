# Linear programming cases

Diagnose infeasibility, alternate optima and unbounded profit in three two-variable production models.

## Before accepting a solver result

Both decision variables are nonnegative. The code reverses the sign of profits for SciPy minimization and converts lower bounds to upper bounds.

| Maximize | Constraints | Diagnosis |
|---|---|---|
| 6x + 4y | x + y ≤ 3, x ≥ 2, y ≥ 5 | Minimum total 7 exceeds capacity 3 |
| 4x + 2y | 2x + y ≤ 13, x ≤ 4, y ≤ 7 | Every point from (3,7) to (4,5) earns 26 |
| 7x + 6y | x ≤ 5, y ≥ 1, 2x + y ≥ 7 | At x = 5 the feasible y has no upper limit |

These are translations of coursework models into executable cases. HiGHS returns one optimum for the second case. The test checks both endpoints and verifies that adding a hypothetical y ≤ 7 cap to the third case yields profit 77. In practice, confirm any missing bound with the process owner.

## Reproduce

Run from the project root with Python 3.12. Use a fresh virtual environment. Tests use small local fixtures.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python cases.py
```

## Author

[Beytullah Hurmanlı](https://github.com/Hurmanl) · Management Information Systems · Dokuz Eylül University
