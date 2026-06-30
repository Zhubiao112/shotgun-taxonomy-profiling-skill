# shotgun-taxonomy-profiling-skill

面向 shotgun metagenome 物种组成分析的 Codex Skill，适用于宏基因组样本表检查、分类数据库准备、nf-core/taxprofiler、MetaPhlAn、Kraken2/Bracken 等路线选择和结果解释。

## 功能

- 帮助区分 marker-gene profiling、k-mer 分类、Bracken 丰度重估和多工具比较场景。
- 检查 nf-core/taxprofiler 风格 samplesheet 与数据库表是否具备最基本的字段和路径信息。
- 提醒 host-read removal、数据库版本、reads 布局、FASTQ/FASTA 输入类型和 taxonomy-to-function 交接边界。
- 提供 `scripts/validate_taxprofiler_inputs.py`，用于初步检查样本表、数据库表、重复 ID 和可选本地路径存在性。

## 内容结构

- `SKILL.md`: Codex skill 入口说明和触发规则。
- `references/`: 工作流、输入输出、解释规则、安全权限和参考来源。
- `scripts/`: 可运行的本地检查脚本。
- `examples/`: 最小 samplesheet、数据库表、示例请求和预期行为。
- `agents/openai.yaml`: OpenAI/Codex agent 入口配置示例。

## 使用方式

将本仓库目录放入项目级或个人级 skills 目录，例如：

```bash
mkdir -p .codex/skills
cp -R shotgun-taxonomy-profiling-skill .codex/skills/shotgun-taxonomy-profiling
```

然后在 Codex 中提出与 shotgun taxonomy profiling 相关的问题，例如审查 samplesheet、选择 MetaPhlAn 或 Kraken2/Bracken 路线、检查数据库表、解释分类丰度结果等。

## 快速验证

```bash
python scripts/validate_taxprofiler_inputs.py \
  --samplesheet examples/minimal_taxprofiler_samplesheet.csv \
  --databases examples/minimal_databases.csv
```

预期结果应为 `status: ok`。这个脚本只做通用准备度检查，不能替代 nf-core/taxprofiler 或具体分类工具的官方验证。

## 安全权限

本 skill 自带脚本只读取本地 CSV/TSV 表格，不下载数据库、不运行分类器、不启动容器或 Nextflow。涉及 Kraken2、Bracken、MetaPhlAn、host reference 或大型数据库下载时，应先确认路径、版本、磁盘空间和权限。

## 共同完善

这个项目是围绕真实宏基因组物种组成分析需求封装的 Codex Skill。如果你发现流程建议、数据库字段、解释边界或示例文件有问题，欢迎提交 Issue 或 Pull Request。大家可以一起把它改得更稳、更贴近实际项目。

