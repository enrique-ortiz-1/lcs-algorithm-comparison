def lcs_length(sequence_a: str, sequence_b: str) -> list[int]:
    """Calculate LCS lengths using linear memory."""

    previous = [0] * (len(sequence_b) + 1)

    for char_a in sequence_a:
        current = [0] * (len(sequence_b) + 1)

        for j, char_b in enumerate(sequence_b, start=1):
            if char_a == char_b:
                current[j] = previous[j - 1] + 1
            else:
                current[j] = max(previous[j], current[j - 1])

        previous = current

    return previous


def lcs_hirschberg(sequence_a: str, sequence_b: str) -> str:
    """Find the longest common subsequence using Hirschberg's algorithm."""

    # Base cases
    if not sequence_a or not sequence_b:
        return ""

    if len(sequence_a) == 1:
        return sequence_a if sequence_a in sequence_b else ""

    # Divide the first sequence
    middle = len(sequence_a) // 2

    left_a = sequence_a[:middle]
    right_a = sequence_a[middle:]

    # Calculate forward and backward LCS lengths
    forward = lcs_length(left_a, sequence_b)
    backward = lcs_length(right_a[::-1], sequence_b[::-1])

    # Find the optimal split point
    n = len(sequence_b)

    split = max(
        range(n + 1),
        key=lambda j: forward[j] + backward[n - j]
    )

    # Release temporary arrays
    del forward, backward

    # Recursively solve both subproblems
    left = lcs_hirschberg(left_a, sequence_b[:split])
    right = lcs_hirschberg(right_a, sequence_b[split:])

    # Combine the results
    return left + right