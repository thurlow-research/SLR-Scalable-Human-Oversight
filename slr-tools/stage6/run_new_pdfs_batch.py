#!/usr/bin/env python3
"""Drive attach_published_pdf.py over the 10 PDFs Scott dropped in new_pdfs/,
then disconnect each item's old preprint PDF/TXT/Snapshot attachments (notes
are left alone). Dry-run by default; pass --commit to write.
"""
import argparse, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).parent
NEW_PDFS = HERE.parent.parent / "new_pdfs"

# doi-suffix filename -> (item key, new filename base, title label, old attachment keys to disconnect)
ITEMS = {
    "3716848.pdf": ("3Z45M3V3",
        "Fu et al. - 2025 - Security Weaknesses of Copilot-Generated Code in GitHub Projects.pdf",
        "Published PDF (ACM TOSEM 2025)",
        ["DKZIBBS9", "TGVIDTUP", "AQ8KJRT9"]),
    "3786175.3788348.pdf": ("MFSZPSPU",
        "Shi et al. - 2026 - Towards a Human-in-the-Loop Framework for Reliable Patch Evaluation.pdf",
        "Published PDF (ACM workshop 2026)",
        ["P8BEKF6Y", "UVD4W4E5"]),
    "3786335.3813223.pdf": ("T72TU8B5",
        "Shukla et al. - 2026 - Hedwig Dynamic Autonomy for Coding Agents Under Local Oversight.pdf",
        "Published PDF (ACM CAIS 2026)",
        ["LQAUWKM4", "K99BC235"]),
    "3793302.3793349.pdf": ("REZGA5WF",
        "He et al. - 2026 - Speed at the Cost of Quality.pdf",
        "Published PDF (MSR 2026)",
        ["YMJ8BWS2", "7KDRFNTE", "ANQMAJG5"]),
    "3793302.3793563.pdf": ("SHK6KAX6",
        "Ghammam and Almukhtar - 2026 - AI Builds We Analyze.pdf",
        "Published PDF (MSR 2026)",
        ["8TZVVW7G", "GF9STE7C"]),
    "3793302.3793591.pdf": ("E95T8E88",
        "Watanabe et al. - 2026 - What to Cut Predicting Unnecessary Methods in Agentic Code Generation.pdf",
        "Published PDF (MSR 2026)",
        ["MW9C37Z9", "HV4AP3TI"]),
    "3793302.3793609.pdf": ("74GE3TF7",
        "Minh et al. - 2026 - Early-Stage Prediction of Review Effort in AI-Generated Pull Requests.pdf",
        "Published PDF (MSR 2026)",
        ["8CBSY5HI", "X53VARGX", "9EE3786G"]),
    "3793302.3793610.pdf": ("UIXCRBQX",
        "Ferdous et al. - 2026 - Safer Builders Risky Maintainers.pdf",
        "Published PDF (MSR 2026)",
        ["4Y4EK66I", "GMKGXIED"]),
    "3793655.3793722.pdf": ("TJH7QFAX",
        "Borg et al. - 2026 - Code for Machines Not Just Humans.pdf",
        "Published PDF (AIware 2026)",
        ["9HK8TEBR", "M99D6WNN"]),
    "3819802.3820578.pdf": ("5DI9B43K",
        "Sistla et al. - 2026 - Towards Verified Code Reasoning by LLMs.pdf",
        "Published PDF (ACM SIGPLAN PAE 2026)",
        ["U4AJ6FI2", "9CIT2NJX"]),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", action="store_true")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()

    items = {k: v for k, v in ITEMS.items() if not a.only or v[0] in a.only}
    for fname, (key, newname, title, disconnect) in items.items():
        src = NEW_PDFS / fname
        if not src.exists():
            print(f"SKIP {key}: {src} not found")
            continue
        cmd = [sys.executable, str(HERE / "attach_published_pdf.py"),
               "--parent", key, "--pdf-file", str(src), "--filename", newname,
               "--title", title, "--disconnect", *disconnect]
        if a.commit:
            cmd.append("--commit")
        print(f"=== {key} ({fname}) ===")
        r = subprocess.run(cmd)
        if r.returncode != 0:
            print(f"  FAILED on {key}, stopping batch")
            sys.exit(1)


if __name__ == "__main__":
    main()
