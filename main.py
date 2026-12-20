# grader entrypoint
import os

TEXT = "Broccoli is just baby furniture for my tummy and I do not want to rent it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = TEXT + "\n"
    if not (1 <= len(content) <= 120 and content.strip()):
        raise ValueError("Invalid content length or empty")
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}{os.sep}entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
    except Exception:
        pass
    print(f"{out_path} {len(content)}")


if __name__ == "__main__":
    main()
