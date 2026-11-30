def lcs_dynamic(sequence_a: str, sequence_b: str) -> str:
    """Find the longest common subsequence using dynamic programming."""

    m = len(sequence_a)
    n = len(sequence_b)

    # Initialize the dynamic programming table
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Fill the table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if sequence_a[i - 1] == sequence_b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Reconstruct the longest common subsequence
    result = []
    i, j = m, n

    while i > 0 and j > 0:
        if sequence_a[i - 1] == sequence_b[j - 1]:
            result.append(sequence_a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return "".join(reversed(result))