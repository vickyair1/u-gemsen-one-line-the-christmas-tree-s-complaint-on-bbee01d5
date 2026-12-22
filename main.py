import os

ENTRY = (
    "Christmas morning: my penthouse star, 47 rent-free ornaments and "
    "200 lights up all night have had three weeks. "
    "Consider this your eviction notice."
)


def main():
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
