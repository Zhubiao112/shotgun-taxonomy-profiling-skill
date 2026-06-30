# Shotgun Taxonomy Inputs And Outputs

## nf-core/taxprofiler-Style Inputs

The README example uses a sample sheet with:

- `sample`
- `run_accession`
- `instrument_platform`
- `fastq_1`
- `fastq_2`
- `fasta`

Rows can represent single-end FASTQ, paired-end FASTQ, or FASTA input. Verify current official docs before execution.

The database sheet example uses:

- `tool`
- `db_name`
- `db_params`
- `db_path`

## Common Outputs

- QC: FastQC/Falco and MultiQC.
- Preprocessing: fastp/AdapterRemoval/Filtlong, host removal stats.
- Taxonomy: profiler- or classifier-specific tables.
- Bracken: fixed-rank abundance estimates derived from Kraken reports.
- Visualization: Krona or other summary plots.
- Standardized tables: outputs suitable for comparison after careful normalization.

## Red Flags

- Database path exists but database version is undocumented.
- Kraken2 report is in MPA-style format when Bracken expects default Kraken report format.
- Host-filtered and non-host-filtered outputs are compared directly.
- Long-read and short-read settings are mixed without documenting read type.
- Sample IDs differ from HUMAnN or metadata handoff files.
