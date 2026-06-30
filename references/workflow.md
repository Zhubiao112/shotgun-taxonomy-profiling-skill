# Shotgun Taxonomy Workflow Reference

## Source Anchors

- nf-core/taxprofiler: https://github.com/nf-core/taxprofiler
- MetaPhlAn: https://github.com/biobakery/MetaPhlAn
- Kraken2: https://github.com/DerrickWood/kraken2
- Bracken: https://github.com/jenniferlu717/Bracken

## Decision Route

Prefer `nf-core/taxprofiler` when the user wants a reproducible pipeline that can run QC, preprocessing, host-read removal, multiple taxonomic profilers/classifiers, standard output tables, MultiQC, and visual summaries.

Prefer MetaPhlAn when the focus is species-level marker-based profiling, compatibility with HUMAnN prescreening, or strain-level follow-up with StrainPhlAn.

Prefer Kraken2 plus Bracken when the project has a curated Kraken database and wants fast k-mer classification plus abundance re-estimation at a fixed rank.

Do not combine outputs from multiple tools as if they used the same denominator, reference database, or abundance model.

## Required Human-Confirmed Inputs

- Shotgun DNA vs metatranscriptome RNA.
- Single-end, paired-end, merged reads, long reads, or assembled contigs.
- Host depletion requirement and host reference version.
- Database name, version, build date, and source.
- Whether output must be compatible with HUMAnN or only taxonomy plots/statistics.

## Minimal Execution Pattern

Start with an official test profile before full analysis:

```bash
nextflow run nf-core/taxprofiler \
  -profile test,<docker|singularity|conda> \
  --outdir results/taxprofiler_test
```

For real data, prefer `--input`, `--databases`, `--outdir`, and a parameter file. Keep `work/` and `results/` separate from raw FASTQ storage.
