def lcs_recursive(sequence_a: str, sequence_b: str) -> str:
    """Find the longest common subsequence using direct recursion."""

    if not sequence_a or not sequence_b:
        return ""

    if sequence_a[-1] == sequence_b[-1]:
        return (
            lcs_recursive(sequence_a[:-1], sequence_b[:-1])
            + sequence_a[-1]
        )

    left = lcs_recursive(sequence_a[:-1], sequence_b)
    right = lcs_recursive(sequence_a, sequence_b[:-1])

    return max(left, right, key=len)