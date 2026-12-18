"""One deadpan reply, 25 words or fewer, that ends any heated
group-chat argument by making further replies cost dessert.
"""

import os

LINE = (
    "Motion carried: we're all wrong, dinner's at seven, and anyone "
    "replying after this owes the group dessert."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # 17 words, inside the 25-word limit


if __name__ == "__main__":
    main()
