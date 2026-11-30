import csv
from pathlib import Path

import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).parent
RESULTS_DIR = BASE_DIR / "results"
RESULTS_FILE = RESULTS_DIR / "benchmark_results.csv"

ALGORITHMS = [
    "Direct Recursion",
    "Hirschberg",
    "Dynamic Programming",
]

COLORS = {
    "Direct Recursion": "tab:red",
    "Hirschberg": "tab:green",
    "Dynamic Programming": "tab:blue",
}


def load_results():
    """Load experimental results from the CSV file."""

    with RESULTS_FILE.open("r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def plot_metric(results, metric, ylabel, title, filename):
    """Generate a performance comparison chart."""

    plt.figure(figsize=(10, 6))

    for algorithm in ALGORITHMS:
        rows = [
            row for row in results
            if row["algorithm"] == algorithm
            and row[metric]
            and float(row[metric]) > 0
        ]

        rows.sort(key=lambda row: int(row["sequence_length"]))

        lengths = [
            int(row["sequence_length"])
            for row in rows
        ]

        values = [
            float(row[metric])
            for row in rows
        ]

        plt.plot(
            lengths,
            values,
            marker="o",
            linewidth=2,
            label=algorithm,
            color=COLORS[algorithm],
        )

    plt.title(title)
    plt.xlabel("Sequence length (characters)")
    plt.ylabel(ylabel)

    plt.xscale("log")
    plt.yscale("log")

    plt.grid(True, which="both", alpha=0.25)
    plt.legend()
    plt.tight_layout()

    output_file = RESULTS_DIR / filename

    plt.savefig(output_file, dpi=300)
    plt.close()

    print(f"Chart saved to: {output_file}")


def main():
    results = load_results()

    plot_metric(
        results,
        "cpu_time_ms",
        "CPU time (ms)",
        "LCS Algorithms - CPU Execution Time",
        "cpu_time.png",
    )

    plot_metric(
        results,
        "peak_memory_kib",
        "Peak memory usage (KiB)",
        "LCS Algorithms - Peak Memory Usage",
        "memory_usage.png",
    )


if __name__ == "__main__":
    main()