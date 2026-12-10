#!/usr/bin/env python3
"""
Validate that LLM-returned item_keys exist in the input batch.

LLMs (notably Gemini Flash) sometimes hallucinate item_keys instead of
copying them verbatim. This check catches that per-batch so the bad batch
can be re-prompted before consolidation joins on garbage keys.

Usage:
    validate_batch_keys.py --input batch_001.csv --output batch_001_out.csv
    validate_batch_keys.py --input batch_001.csv --output batch_001_out.csv \\
                          --threshold 0.05  # max 5% hallucinated, else exit 1

Exit codes:
    0  All keys valid (or below threshold)
    1  Hallucination rate above threshold (--threshold), or no valid rows
    2  File missing / unreadable
"""
import argparse
import csv
import sys


def validate(input_csv: str, output_csv: str) -> dict:
    """Return validation results dict."""
    try:
        with open(input_csv, encoding="utf-8-sig") as f:
            input_keys = {r["item_key"].strip() for r in csv.DictReader(f)
                          if r.get("item_key", "").strip()}
    except FileNotFoundError:
        print(f"ERROR: input file not found: {input_csv}", file=sys.stderr)
        sys.exit(2)

    try:
        with open(output_csv, encoding="utf-8-sig") as f:
            output_rows = list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"ERROR: output file not found: {output_csv}", file=sys.stderr)
        sys.exit(2)

    output_keys      = [r.get("item_key", "").strip() for r in output_rows]
    hallucinated     = [k for k in output_keys if k and k not in input_keys]
    valid            = [k for k in output_keys if k and k in input_keys]
    empty            = sum(1 for k in output_keys if not k)
    dropped          = input_keys - set(valid)

    return {
        "input_count":          len(input_keys),
        "output_count":         len(output_rows),
        "valid_count":          len(valid),
        "hallucinated_count":   len(hallucinated),
        "hallucinated_keys":    hallucinated,
        "empty_count":          empty,
        "dropped_count":        len(dropped),
        "dropped_keys":         sorted(dropped),
        "hallucination_rate":   (len(hallucinated) / len(output_rows)
                                 if output_rows else 0.0),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input",  required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--threshold", type=float, default=None,
                        help="Max acceptable hallucination rate (0.0-1.0). "
                             "If exceeded, exit 1.")
    parser.add_argument("--quiet", action="store_true",
                        help="Only print on failure")
    args = parser.parse_args()

    r = validate(args.input, args.output)

    failed = False
    if r["output_count"] == 0:
        print(f"FAIL {args.output}: no output rows", file=sys.stderr)
        failed = True
    elif args.threshold is not None and r["hallucination_rate"] > args.threshold:
        print(f"FAIL {args.output}: hallucination rate "
              f"{r['hallucination_rate']:.1%} > threshold "
              f"{args.threshold:.1%}", file=sys.stderr)
        failed = True

    if not args.quiet or failed:
        print(f"Input:         {r['input_count']} keys")
        print(f"Output:        {r['output_count']} rows")
        print(f"Valid:         {r['valid_count']}")
        print(f"Hallucinated:  {r['hallucinated_count']} "
              f"({r['hallucination_rate']:.1%})")
        print(f"Empty keys:    {r['empty_count']}")
        print(f"Dropped:       {r['dropped_count']}")
        if r["hallucinated_keys"]:
            sample = r["hallucinated_keys"][:5]
            print(f"  Sample hallucinated keys: {sample}")
        if r["dropped_keys"]:
            sample = r["dropped_keys"][:5]
            print(f"  Sample dropped keys:      {sample}")

    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
