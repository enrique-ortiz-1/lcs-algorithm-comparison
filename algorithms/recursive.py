def lcs_recursive(sequence_a: str, sequence_b: str) -> str:
    """Find the longest common subsequence using direct recursion."""

    def solve(i: int, j: int) -> str:
        # Base case
        if i == 0 or j == 0:
            return ""

        # Matching characters
        if sequence_a[i - 1] == sequence_b[j - 1]:
            return solve(i - 1, j - 1) + sequence_a[i - 1]

        # Explore both subproblems
        left = solve(i - 1, j)
        right = solve(i, j - 1)

        return max(left, right, key=len)

    return solve(len(sequence_a), len(sequence_b))