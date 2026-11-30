import subprocess
import sys
from pathlib import Path


BASE_DIR = Path(__file__).parent


def run_script(script_path):
    """Execute a Python script using the current interpreter."""

    subprocess.run(
        [sys.executable, str(BASE_DIR / script_path)],
        check=True,
        cwd=BASE_DIR,
    )


def main():
    """Execute the complete LCS experimental pipeline."""

    print("LCS Algorithm Comparison", flush=True)

    print("\n[1/4] Running unit tests...", flush=True)

    subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v",
        ],
        check=True,
        cwd=BASE_DIR,
    )

    print("\n[2/4] Generating datasets...", flush=True)
    run_script("datasets/generate_datasets.py")

    print("\n[3/4] Running benchmarks...", flush=True)
    run_script("benchmark.py")

    print("\n[4/4] Generating charts...", flush=True)

    try:
        import matplotlib
    except ImportError:
        print("Matplotlib is not installed. Chart generation skipped.")
        print("To enable charts, run:")
        print("python -m pip install -r requirements.txt")
    else:
        run_script("visualize.py")
        print("\nAll tasks completed successfully.")


if __name__ == "__main__":
    main()