"""Classify three maximization problems in two nonnegative variables."""
from scipy.optimize import linprog

# Each tuple holds profits, upper-bound coefficients and right-hand sides.
CASES = {
    "Incompatible minima": ([6, 4], [[1, 1], [-1, 0], [0, -1]], [3, -2, -5]),
    "Parallel objective": ([4, 2], [[2, 1], [1, 0], [0, 1]], [13, 4, 7]),
    "Missing cap": ([7, 6], [[1, 0], [0, -1], [-2, -1]], [5, -1, -7])
}


def solve(profits, matrix, limits):
    """Negate profits because HiGHS minimizes by default."""
    return linprog([-p for p in profits], A_ub=matrix, b_ub=limits, method="highs")


if __name__ == "__main__":
    for name, problem in CASES.items():
        result = solve(*problem)
        print(name, result.message)
        if result.success:
            print("One optimum", result.x, "Profit", -result.fun)
