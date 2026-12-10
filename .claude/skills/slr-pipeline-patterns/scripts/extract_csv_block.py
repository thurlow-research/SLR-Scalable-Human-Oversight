#!/usr/bin/env python3
"""
Extract a CSV block from raw LLM output.

LLMs often wrap their CSV response in preamble ("Here's the CSV:"), markdown
code fences, or trailing explanation. This extractor finds the header line and
takes from there until the first blank line after data.

Usage:
    extract_csv_block.py --input raw_output.txt --output extracted.csv \\
                        [--header-prefix item_key,]

Returns nonzero exit code if no header found, so callers can skip the
checkpoint set.
"""
import argparse
import sys


def extract_csv_block(raw_text: str, header_prefix: str = "item_key,") -> list[str]:
    """Find the CSV block in raw LLM output and return its lines.

    Raises ValueError if no header line found.
    """
    lines = raw_text.strip().split("\n")
    start = None
    for i, line in enumerate(lines):
        # Strip leading whitespace AND markdown fence remnants
        stripped = line.lstrip().lstrip("`").lstrip()
        if stripped.startswith(header_prefix):
            start = i
            break
    if start is None:
        raise ValueError(
            f"no CSV header line starting with {header_prefix!r} found in input"
        )

    # Take from header to first blank line AFTER data, also strip stray fences
    result = []
    for line in lines[start:]:
        # Stop at first blank line after we've collected at least the header
        if result and not line.strip():
            break
        # Stop at a closing markdown fence
        if result and line.strip().startswith("```"):
            break
        if line.strip():
            result.append(line)

    if len(result) < 1:
        raise ValueError("CSV header found but no data lines followed")

    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input",  required=True, help="Raw LLM output file")
    parser.add_argument("--output", required=True, help="Extracted CSV file")
    parser.add_argument("--header-prefix", default="item_key,",
                        help="Header line prefix to anchor on (default: item_key,)")
    args = parser.parse_args()

    try:
        with open(args.input, encoding="utf-8") as f:
            raw = f.read()
    except FileNotFoundError:
        print(f"ERROR: input file not found: {args.input}", file=sys.stderr)
        sys.exit(2)

    try:
        lines = extract_csv_block(raw, args.header_prefix)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # Row count excludes header
    print(f"Extracted {len(lines) - 1} rows")


if __name__ == "__main__":
    main()
