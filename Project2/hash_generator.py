import hashlib
from pathlib import Path


def hash_file(path: Path, algo: str = 'sha256') -> str:
    h = hashlib.new(algo)
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()


def interactive_hash_file():
    p = input("Enter path to file: ").strip()
    path = Path(p)

    if not path.exists() or not path.is_file():
        print("File not found.")
        return

    print("\nCalculating file hashes...\n")

    for algo in ('md5', 'sha1', 'sha256'):
        try:
            print(f"{algo.upper()}: {hash_file(path, algo)}")
        except Exception as e:
            print(f"Error hashing with {algo}: {e}")

    print("\nDone!\n")
