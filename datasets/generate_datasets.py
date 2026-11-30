import json
import random
from pathlib import Path


SEED = 42
ALPHABET = "ACGT"
SEQUENCE_LENGTHS = [5, 10, 15, 20, 50, 100, 250, 500, 1000]

OUTPUT_FILE = Path(__file__).parent / "sequences.json"


def generate_sequence(length: int) -> str:
    """Generate a random sequence of the specified length."""

    return "".join(random.choices(ALPHABET, k=length))


def generate_datasets():
    """Generate reproducible datasets for LCS benchmarking."""

    random.seed(SEED)
    datasets = []

    for length in SEQUENCE_LENGTHS:
        datasets.append({
            "length": length,
            "sequence_a": generate_sequence(length),
            "sequence_b": generate_sequence(length),
        })

    return datasets


def main():
    datasets = generate_datasets()

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(datasets, file, indent=4)

    print("Dataset Generation")
    print(f"Random seed: {SEED}")
    print(f"Alphabet: {ALPHABET}")
    print(f"Datasets generated: {len(datasets)}")

    for dataset in datasets:
        print(f"Sequence length: {dataset['length']}")

    print(f"\nDatasets saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()