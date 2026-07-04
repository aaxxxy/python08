import sys
from importlib.metadata import version
from typing import Any


def check_dependencies() -> tuple[dict[str, str], list[str]]:
    packages = ["pandas", "numpy", "matplotlib"]
    installed: dict[str, str] = {}
    missing: list[str] = []

    for package in packages:
        try:
            module = __import__(package)
            try:
                ver = version(package)
            except Exception:
                ver = getattr(module, "__version__", "unknown")

            installed[package] = ver
            print(f"[OK] {package} ({ver})")
        except ImportError:
            missing.append(package)
            print(f"[KO] {package} is missing")

    return installed, missing


def show_install_instructions(missing: list[str]) -> None:
    if not missing:
        return

    print("\nMissing dependencies:", ", ".join(missing))
    print("Install with pip:")
    print("  pip install -r requirements.txt")
    print("Install with Poetry:")
    print("  poetry install")
    print("  poetry run python3 loading.py")


def generate_matrix_data() -> Any:
    import numpy as np
    import pandas as pd

    rng = np.random.default_rng()
    values = rng.standard_normal(1000)
    df = pd.DataFrame(values, columns=["signal"])
    return df


def analyze_data(df: Any) -> Any:
    print("\nAnalyzing Matrix data...")
    print(df["signal"].describe())

    return df


def create_visualization(df: Any) -> None:
    import matplotlib.pyplot as plt

    print("\nGenerating visualization...")
    plt.figure(figsize=(8, 4))
    plt.hist(df["signal"], bins=30, color="green", alpha=0.7)
    plt.title("Matrix Data Distribution")
    plt.xlabel("Signal")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("matrix_analysis.png")
    plt.close()


def main() -> None:

    print("Checking whether all the dependencies are available...")
    installed, missing = check_dependencies()

    if missing:
        show_install_instructions(missing)
        sys.exit(1)

    print("\nAll dependencies are available.")
    for name, ver in installed.items():
        print(f"{name}: {ver}")

    matrix = generate_matrix_data()
    df = analyze_data(matrix)
    create_visualization(df)


if __name__ == "__main__":
    main()
