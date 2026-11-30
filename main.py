from algorithms.recursive import lcs_recursive


def main():
    sequence_a = "ABCDGH"
    sequence_b = "AEDFHR"

    result = lcs_recursive(sequence_a, sequence_b)

    print("LCS Algorithm Comparison")
    print("Algorithm: Direct Recursion")
    print(f"Sequence A: {sequence_a}")
    print(f"Sequence B: {sequence_b}")
    print(f"LCS: {result}")
    print(f"LCS length: {len(result)}")


if __name__ == "__main__":
    main()