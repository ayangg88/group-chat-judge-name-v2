"""Name the chat where the judge's typing indicator outlasts the verdict."""

from pathlib import Path


def main():
    name = "The Judge Is Typing... (He Has Been Since Tuesday)"
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(name.encode("utf-8"))


if __name__ == "__main__":
    main()
