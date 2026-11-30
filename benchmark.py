import csv
import json
import multiprocessing as mp
import statistics
import time
import tracemalloc

from pathlib import Path

from algorithms.recursive import lcs_recursive
from algorithms.hirschberg import lcs_hirschberg
from algorithms.dynamic_programming import lcs_dynamic


BASE_DIR = Path(__file__).parent

DATASET_FILE = BASE_DIR / "datasets" / "sequences.json"
RESULTS_FILE = BASE_DIR / "results" / "benchmark_results.csv"

REPETITIONS = 5
TIMEOUT_SECONDS = 30

ALGORITHMS = {
    "Direct Recursion": lcs_recursive,
    "Hirschberg": lcs_hirschberg,
    "Dynamic Programming": lcs_dynamic,
}


def benchmark_worker(algorithm_name, sequence_a, sequence_b,
                     mode, connection):
    """Measure an algorithm in an isolated process."""

    algorithm = ALGORITHMS[algorithm_name]

    try:
        if mode == "time":
            iterations = 0
            start_time = time.process_time()

            while True:
                result = algorithm(sequence_a, sequence_b)
                iterations += 1

                elapsed = time.process_time() - start_time

                if elapsed >= 0.2:
                    break

            cpu_time = elapsed / iterations

            connection.send(("OK", cpu_time, len(result)))

        elif mode == "memory":
            tracemalloc.start()

            result = algorithm(sequence_a, sequence_b)

            _, peak_memory = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            connection.send(("OK", peak_memory, len(result)))

    except Exception as error:
        connection.send((type(error).__name__, None, None))

    finally:
        if tracemalloc.is_tracing():
            tracemalloc.stop()

        connection.close()
        
def run_measurement(algorithm_name, sequence_a, sequence_b, mode):
    """Run a measurement with a maximum execution time."""

    receiver, sender = mp.Pipe(duplex=False)

    process = mp.Process(
        target=benchmark_worker,
        args=(
            algorithm_name,
            sequence_a,
            sequence_b,
            mode,
            sender,
        ),
    )

    process.start()
    sender.close()

    try:
        if receiver.poll(TIMEOUT_SECONDS):
            try:
                return receiver.recv()
            except EOFError:
                return "PROCESS_ERROR", None, None

        return "TIMEOUT", None, None

    finally:
        receiver.close()

        process.join(timeout=1)

        if process.is_alive():
            process.terminate()
            process.join()

        process.close()


def benchmark_algorithm(algorithm_name, dataset):
    """Benchmark an algorithm over multiple repetitions."""

    sequence_a = dataset["sequence_a"]
    sequence_b = dataset["sequence_b"]

    cpu_times = []
    memory_values = []
    lcs_length = None
    status = "OK"

    for _ in range(REPETITIONS):
        status, cpu_time, length = run_measurement(
            algorithm_name,
            sequence_a,
            sequence_b,
            "time",
        )

        if status != "OK":
            break

        cpu_times.append(cpu_time)
        lcs_length = length

    if status == "OK":
        for _ in range(REPETITIONS):
            status, peak_memory, length = run_measurement(
                algorithm_name,
                sequence_a,
                sequence_b,
                "memory",
            )

            if status != "OK":
                break

            memory_values.append(peak_memory)

    return {
        "algorithm": algorithm_name,
        "sequence_length": dataset["length"],
        "lcs_length": lcs_length,
        "cpu_time_ms": (
            statistics.median(cpu_times) * 1000
            if len(cpu_times) == REPETITIONS else None
        ),
        "peak_memory_kib": (
            statistics.median(memory_values) / 1024
            if len(memory_values) == REPETITIONS else None
        ),
        "time_repetitions": len(cpu_times),
        "memory_repetitions": len(memory_values),
        "status": status,
    }


def run_benchmarks():
    """Execute all experiments and export the results."""

    with DATASET_FILE.open("r", encoding="utf-8") as file:
        datasets = json.load(file)

    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "algorithm",
        "sequence_length",
        "lcs_length",
        "cpu_time_ms",
        "peak_memory_kib",
        "time_repetitions",
        "memory_repetitions",
        "status",
    ]

    with RESULTS_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for dataset in datasets:
            length = dataset["length"]

            print(f"\nSequence length: {length}")

            for algorithm_name in ALGORITHMS:
                print(f"Running {algorithm_name}...", flush=True)

                result = benchmark_algorithm(
                    algorithm_name,
                    dataset,
                )

                writer.writerow(result)
                file.flush()

                print(f"Status: {result['status']}")
                print(f"CPU time (ms): {result['cpu_time_ms']}")
                print(f"Peak memory (KiB): {result['peak_memory_kib']}")

    print(f"\nResults saved to: {RESULTS_FILE}")


if __name__ == "__main__":
    mp.freeze_support()
    run_benchmarks()