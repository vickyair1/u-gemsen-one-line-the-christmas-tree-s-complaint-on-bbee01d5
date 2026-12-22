import os
from pathlib import Path

_ENTRY_PARTS = (
    "Christmas morning: my penthouse star, 47 rent-free ornaments and",
    "200 lights up all night have had three weeks.",
    "Consider this your eviction notice.",
)
ENTRY = " ".join(_ENTRY_PARTS)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
