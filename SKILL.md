---
name: shotgun-taxonomy-profiling
description: Plan, validate, and interpret shotgun metagenome taxonomic profiling workflows. Use when Codex is asked about nf-core/taxprofiler, MetaPhlAn/StrainPhlAn, Kraken2/Bracken, database sheets, host-read removal, shotgun FASTQ/FASTA sample sheets, taxonomic abundance tables, Krona/MultiQC outputs, or taxonomy-to-function handoff for microbiome projects.
---

# Shotgun Taxonomy Profiling

## Overview

Use this skill to choose and audit shotgun metagenome taxonomic profiling without mixing incompatible abundance definitions or database versions.

## Operating Rules

1. Read `references/workflow.md` before recommending MetaPhlAn, Kraken2/Bracken, or nf-core/taxprofiler.
2. Read `references/inputs_outputs.md` when inspecting sample sheets, database sheets, or abundance outputs.
3. Read `references/interpretation_rules.md` before comparing taxonomic profiles across tools or connecting taxonomy to function.
4. Read `references/safety_permissions.md` before suggesting database downloads, container runs, host reference setup, or large workflows.

## Quick Checks

Use `scripts/validate_taxprofiler_inputs.py` for generic nf-core/taxprofiler-style input checks:

```bash
python .codex/skills/shotgun-taxonomy-profiling/scripts/validate_taxprofiler_inputs.py \
  --samplesheet samplesheet.csv \
  --databases databases.csv
```

It checks sample rows, FASTQ/FASTA fields, database sheet columns, duplicate IDs, and optional local path existence. It does not validate every pipeline parameter.

## Expected Response Shape

1. State data type and read layout.
2. State tool route and why: broad classifier comparison, marker-gene profiling, or abundance re-estimation.
3. Identify required database assets and host-filtering decisions.
4. Validate sample/database sheets before execution.
5. Preserve output boundaries for downstream functional and statistical analysis.

## Examples

See `examples/example_request.md`, `examples/minimal_taxprofiler_samplesheet.csv`, `examples/minimal_databases.csv`, and `examples/expected_behavior.md`.
