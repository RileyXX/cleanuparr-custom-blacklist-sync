#!/usr/bin/env python3
"""Build a custom Cleanuparr blacklist by subtracting exact whitelist entries."""

from pathlib import Path
from urllib.request import Request, urlopen

UPSTREAM_URL = (
    "https://raw.githubusercontent.com/Cleanuparr/Cleanuparr/main/blacklist"
)
ROOT = Path(__file__).resolve().parent
WHITELIST_PATH = ROOT / "whitelist"
OUTPUT_PATH = ROOT / "blacklist"

# Keep executable/script protections in place as a safety check.
REQUIRED_BLOCKS = {"*.exe", "*.bat", "*.cmd", "*.ps1", "*.scr", "*.lnk"}


def read_patterns(path: Path) -> list[str]:
    return [
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def main() -> None:
    whitelist = read_patterns(WHITELIST_PATH)
    if not whitelist:
        raise SystemExit("ERROR: whitelist is empty; refusing to generate blacklist.")

    request = Request(
        UPSTREAM_URL,
        headers={"User-Agent": "RileyXX-Cleanuparr-Custom-Blacklist/1.0"},
    )
    with urlopen(request, timeout=30) as response:
        upstream_text = response.read().decode("utf-8")

    upstream_lines = upstream_text.splitlines()
    upstream_patterns = {line.strip().casefold() for line in upstream_lines if line.strip()}
    if len(upstream_patterns) < 100:
        raise SystemExit(
            f"ERROR: upstream blacklist looks unexpectedly small "
            f"({len(upstream_patterns)} patterns); refusing to publish."
        )

    whitelist_set = {item.casefold() for item in whitelist}
    matched = whitelist_set & upstream_patterns
    stale = sorted(whitelist_set - upstream_patterns)

    # Preserve upstream order and spelling; subtract exact entries only.
    filtered_lines = [
        line for line in upstream_lines
        if line.strip().casefold() not in whitelist_set
    ]
    output_patterns = {line.strip().casefold() for line in filtered_lines if line.strip()}

    missing_safety_blocks = sorted(REQUIRED_BLOCKS - output_patterns)
    if missing_safety_blocks:
        raise SystemExit(
            "ERROR: expected safety patterns missing from generated blacklist: "
            + ", ".join(missing_safety_blocks)
        )

    if matched == set():
        raise SystemExit(
            "ERROR: none of the whitelist entries matched upstream; "
            "check the whitelist before publishing."
        )

    OUTPUT_PATH.write_text("\n".join(filtered_lines).rstrip() + "\n", encoding="utf-8")

    print(f"Fetched {len(upstream_patterns)} unique upstream patterns.")
    print(f"Removed {len(matched)} exact whitelist entries:")
    for item in sorted(matched):
        print(f"  - {item}")
    if stale:
        print("Whitelist entries not currently present upstream (no action taken):")
        for item in stale:
            print(f"  - {item}")
    print(f"Wrote {len(output_patterns)} unique patterns to {OUTPUT_PATH.name}.")
    print("Safety check passed: executable/script block patterns remain.")


if __name__ == "__main__":
    main()
