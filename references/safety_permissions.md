# Shotgun Taxonomy Safety And Permission Rules

## Low-Risk Actions

- Inspect sample sheets, database sheets, logs, and small abundance tables.
- Run `validate_taxprofiler_inputs.py`.
- Draft a parameter file without executing Nextflow.

## Confirm First

- Download or build Kraken2/Bracken/MetaPhlAn databases.
- Run Nextflow, Docker, Singularity, Conda environment creation, or large host-reference indexing.
- Delete or overwrite `work/` and `results/` directories.
- Copy large FASTQ files.

## Reproducibility Guardrails

- Store database manifests next to results.
- Record exact command, profile, parameter file, and pipeline revision.
- Keep per-tool outputs separate before any merged interpretation.
