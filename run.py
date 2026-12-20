"""Install the lab in a local virtual environment and open it in Jupyter."""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENV = ROOT / ".venv"
PYTHON = ENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
BASICS = "notebooks/01_ml_basics.ipynb"
REFERENCE = "notebooks/student_performance_ml.ipynb"


def supported(executable):
    version = subprocess.check_output([str(executable), "--version"], text=True).split()[1]
    # The pinned NetworkX release excludes Python 3.14.1.
    return version.rsplit(".", 1)[0] in {"3.12", "3.13", "3.14"} and version != "3.14.1"


def prepare_environment():
    if PYTHON.is_file() and (ENV / "pyvenv.cfg").is_file():
        if not supported(PYTHON):
            sys.exit("Rename .venv and retry with a current Python 3.12, 3.13 or 3.14 release.")
        return
    if ENV.exists() and (not ENV.is_dir() or any(ENV.iterdir())):
        sys.exit("Incomplete .venv found. Rename it before retrying so its files are preserved.")

    for name in (sys.executable, "python3.14", "python3.13", "python3.12"):
        base = shutil.which(name)
        if base and supported(base):
            print(f"Creating .venv with {base}", flush=True)
            subprocess.run([base, "-m", "venv", str(ENV)], check=True)
            return
    sys.exit("Install a current patch release of Python 3.12, 3.13 or 3.14 and try again.")


def run(*args):
    subprocess.run([str(PYTHON), *args], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--setup-only", action="store_true", help="Install and check dependencies, then exit."
    )
    mode.add_argument("--rebuild", action="store_true", help="Execute, export and verify the notebook.")
    mode.add_argument("--reference", action="store_true", help="Open the full Units I and II notebook.")
    args = parser.parse_args()

    os.chdir(ROOT)
    first_install = not PYTHON.is_file()
    prepare_environment()
    os.environ["PATH"] = str(PYTHON.parent) + os.pathsep + os.environ.get("PATH", "")
    os.environ["VIRTUAL_ENV"] = str(ENV)
    os.environ["PIP_REQUIRE_VIRTUALENV"] = "1"
    os.environ["PIP_DISABLE_PIP_VERSION_CHECK"] = "1"

    pip = subprocess.run([str(PYTHON), "-m", "pip", "--version"], check=False, capture_output=True)
    if pip.returncode:
        run("-m", "ensurepip", "--upgrade")
    print("Installing any missing requirements. The first run can take several minutes.", flush=True)
    verbosity = [] if first_install else ["--quiet"]
    run("-m", "pip", "install", *verbosity, "-r", "requirements.txt")
    if args.setup_only:
        run("-m", "pip", "check")
        print(f"Ready to use {PYTHON}")
    elif args.rebuild:
        for notebook in (BASICS, REFERENCE):
            run(
                "-m",
                "nbconvert",
                "--to",
                "notebook",
                "--execute",
                "--inplace",
                "--ExecutePreprocessor.timeout=180",
                notebook,
            )
        run("scripts/export_html.py")
        run("scripts/verify_project.py")
    else:
        run("-m", "notebook", REFERENCE if args.reference else BASICS)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
    except KeyboardInterrupt:
        sys.exit(130)
