#!/usr/bin/env python3
"""Generic checks for nf-core/taxprofiler-style samplesheet and database sheet."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


SAMPLE_REQUIRED = ["sample", "run_accession", "instrument_platform", "fastq_1", "fastq_2", "fasta"]
DATABASE_REQUIRED = ["tool", "db_name", "db_params", "db_path"]


def sniff_delimiter(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")[:4096]
    try:
        return csv.Sniffer().sniff(text, delimiters=",\t;").delimiter
    except csv.Error:
        return "\t" if path.suffix.lower() in {".tsv", ".txt"} else ","


def read_table(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle, delimiter=sniff_delimiter(path))
        return list(reader.fieldnames or []), [dict(row) for row in reader]


def missing_columns(headers: list[str], required: list[str]) -> list[str]:
    existing = {h.strip() for h in headers}
    return [col for col in required if col not in existing]


def duplicates(values: list[str]) -> list[str]:
    seen: set[str] = set()
    out: set[str] = set()
    for value in values:
        if value in seen:
            out.add(value)
        seen.add(value)
    return sorted(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samplesheet", required=True, type=Path)
    parser.add_argument("--databases", required=True, type=Path)
    parser.add_argument("--check-paths", action="store_true")
    args = parser.parse_args()

    report: dict[str, object] = {"status": "ok", "errors": [], "warnings": [], "summary": {}}
    errors: list[str] = report["errors"]  # type: ignore[assignment]
    warnings: list[str] = report["warnings"]  # type: ignore[assignment]

    sample_headers, sample_rows = read_table(args.samplesheet)
    db_headers, db_rows = read_table(args.databases)

    miss = missing_columns(sample_headers, SAMPLE_REQUIRED)
    if miss:
        errors.append(f"Samplesheet missing nf-core/taxprofiler README columns: {', '.join(miss)}")
    db_miss = missing_columns(db_headers, DATABASE_REQUIRED)
    if db_miss:
        errors.append(f"Database sheet missing columns: {', '.join(db_miss)}")

    if not sample_rows:
        errors.append("Samplesheet has no data rows.")
    if not db_rows:
        errors.append("Database sheet has no data rows.")

    sample_ids = [row.get("sample", "").strip() for row in sample_rows]
    run_ids = [row.get("run_accession", "").strip() for row in sample_rows]
    dup_runs = duplicates([f"{s}|{r}" for s, r in zip(sample_ids, run_ids) if s or r])
    if dup_runs:
        errors.append(f"Duplicate sample/run_accession pairs: {', '.join(dup_runs[:20])}")

    for idx, row in enumerate(sample_rows, start=2):
        fastq_1 = row.get("fastq_1", "").strip()
        fastq_2 = row.get("fastq_2", "").strip()
        fasta = row.get("fasta", "").strip()
        if not any([fastq_1, fastq_2, fasta]):
            errors.append(f"Line {idx}: no FASTQ or FASTA input path.")
        if fastq_2 and not fastq_1:
            errors.append(f"Line {idx}: fastq_2 present but fastq_1 missing.")
        if fasta and (fastq_1 or fastq_2):
            warnings.append(f"Line {idx}: FASTA and FASTQ inputs both present; verify intended mode.")
        if args.check_paths:
            for col in ["fastq_1", "fastq_2", "fasta"]:
                value = row.get(col, "").strip()
                if value and not Path(value).expanduser().exists():
                    warnings.append(f"Line {idx}: {col} path does not exist: {value}")

    db_names = [f"{row.get('tool', '').strip()}|{row.get('db_name', '').strip()}" for row in db_rows]
    db_dupes = duplicates([d for d in db_names if d != "|"])
    if db_dupes:
        warnings.append(f"Repeated tool/db_name entries: {', '.join(db_dupes[:20])}")
    for idx, row in enumerate(db_rows, start=2):
        db_path = row.get("db_path", "").strip()
        if not row.get("tool", "").strip():
            errors.append(f"Database line {idx}: missing tool.")
        if not db_path:
            errors.append(f"Database line {idx}: missing db_path.")
        elif args.check_paths and not Path(db_path).expanduser().exists():
            warnings.append(f"Database line {idx}: db_path does not exist: {db_path}")

    report["summary"] = {
        "samplesheet": str(args.samplesheet),
        "sample_rows": len(sample_rows),
        "database_sheet": str(args.databases),
        "database_rows": len(db_rows),
        "tools": sorted({row.get("tool", "").strip() for row in db_rows if row.get("tool", "").strip()}),
    }
    if errors:
        report["status"] = "error"
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
