from pathlib import Path

DIRS = [
    "src",
    "experiments",
    "results",
]

FILES = [
    "src/__init__.py",
    "src/env.py",
    "src/agents.py",
    "src/train.py",
    "experiments/run_experiments.py",
    "results/.gitkeep",
    "requirements.txt",
    ".gitignore",
]


def main():
    for d in DIRS:
        path = Path(d)
        path.mkdir(parents=True, exist_ok=True)
        print(f"utworzono katalog: {path}/")

    for f in FILES:
        path = Path(f)
        if not path.exists():
            path.touch()
            print(f"utworzono plik: {path}")
        else:
            print(f"plik już istnieje: {path}")


if __name__ == "__main__":
    main()