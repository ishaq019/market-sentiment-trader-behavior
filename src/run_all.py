from pathlib import Path
import subprocess
import sys

def detect_notebook_dir() -> Path:
    root = Path(".")
    for name in ["notebooks", "notebook"]:
        p = root / name
        if p.exists() and p.is_dir():
            return p
    raise FileNotFoundError("Neither 'notebooks/' nor 'notebook/' directory found.")

def run_notebook(nb_path: Path):
    if not nb_path.exists():
        raise FileNotFoundError(f"Missing notebook: {nb_path}")

    cmd = [
        sys.executable, "-m", "jupyter", "nbconvert",
        "--to", "notebook",
        "--execute",
        "--inplace",
        "--ExecutePreprocessor.timeout=900",
        str(nb_path),
    ]
    print("Running:", " ".join(cmd))
    subprocess.check_call(cmd)

def main():
    nb_dir = detect_notebook_dir()

    notebook_list = [
        nb_dir / "01_data_prep.ipynb",
        nb_dir / "02_analysis_fear_vs_greed.ipynb",
        nb_dir / "03_segmentation_insights.ipynb",
    ]

    missing = [p for p in notebook_list if not p.exists()]
    if missing:
        print("Missing notebooks:")
        for m in missing:
            print(" -", m)
        print("\nAvailable notebooks:")
        for p in sorted(nb_dir.glob("*.ipynb")):
            print(" -", p.name)
        raise FileNotFoundError("Fix notebook filenames or update notebook_list.")

    for nb in notebook_list:
        run_notebook(nb)

    print("All notebooks executed successfully.")

if __name__ == "__main__":
    main()
