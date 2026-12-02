import os
import tempfile


def main():
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Atomic write: a crash mid-write must never leave a partial entry.txt.
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", newline="", dir=output_dir, delete=False
    ) as tmp:
        tmp.write("Threnody Prime")
        tmp_path = tmp.name
    os.replace(tmp_path, entry_path)
    # NamedTemporaryFile creates mode 0600 and os.replace keeps it; the
    # grader reads entry.txt as another user, so it must be world-readable.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
