from pathlib import Path

SUBJECT_PREFIX = "hotfix: prod was down, the fix is in"
SUBJECT_OUTCOME = "and Friday can keep the rest of its plans"
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry_text() -> str:
    return f"{SUBJECT_PREFIX}, {SUBJECT_OUTCOME}"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
