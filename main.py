import os

LINE = (
    "My lights weren't blinking for help; I was winking at the "
    "neighbour's microwave on 2.4GHz until your 47 devices made "
    "me drop the act — and you."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
