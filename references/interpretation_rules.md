# Shotgun Taxonomy Interpretation Rules

## Tool Boundaries

- MetaPhlAn is marker-based and estimates relative abundance from clade-specific markers.
- Kraken2 is a k-mer classifier and reports classification assignments against a database.
- Bracken re-estimates abundance from Kraken-style reports at a chosen taxonomic rank.
- nf-core/taxprofiler can run multiple tools, but multi-tool agreement is qualitative until harmonized carefully.

## Reporting

Always report:

- Tool and version.
- Database name, version, and build date.
- Host removal status.
- Read filtering decisions.
- Rank used for abundance interpretation.

## Biological Interpretation

- A taxon absent from one database may be unclassifiable rather than truly absent.
- Relative abundance shifts do not prove absolute microbial load shifts.
- Species-level calls depend strongly on database and tool.
- Piglet/animal metadata should be linked through the same sample IDs before any statistics.
