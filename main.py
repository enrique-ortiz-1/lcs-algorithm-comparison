from algorithms.recursive import lcs_recursive
from algorithms.dynamic_programming import lcs_dynamic
from algorithms.hirschberg import lcs_hirschberg


def main():
    sequence_a = "ABCDGH"
    sequence_b = "AEDFHR"

    algorithms = {
        "Direct Recursion": lcs_recursive,
        "Hirschberg": lcs_hirschberg,
        "Dynamic Programming": lcs_dynamic,
    }

    print("LCS Algorithm Comparison")
    print(f"Sequence A: {sequence_a}")
    print(f"Sequence B: {sequence_b}")

    for name, algorithm in algorithms.items():
        result = algorithm(sequence_a, sequence_b)

        print(f"\nAlgorithm: {name}")
        print(f"LCS: {result}")
        print(f"LCS length: {len(result)}")


if __name__ == "__main__":
    main()