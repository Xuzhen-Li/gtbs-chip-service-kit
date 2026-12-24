# 芯片服务工具包图解指南

[English](VISUAL_GUIDE.md)

本指南用五张图带你看一遍这个仓库。五张图都是**教学示意图**，由 [`scripts/`](scripts/) 里的 Python 脚本画出，只用示例值，**不是实验数据**。署名和校验和见 [`FIGURE_ATTRIBUTION_20261224.md`](../../FIGURE_ATTRIBUTION_20261224.md)。

## 1. 这个仓库是做什么的？

这个工具包用一个简短的 `profile.yaml` 文件描述一块基因分型芯片（捕获 panel），并检查这个文件。它本身不对样本做基因分型。仓库里有：

- profile 格式定义 `profiles/profile.schema.json`；
- 一个示例 profile：`profiles/examples/grapevine_167k/`；
- 供复制的空白 profile：`templates/`；
- 一个小的 Python 包 `src/gtbs_kit/`，命令名为 `gtbs-kit`；
- [`steps/`](../../steps/) 里写好的分析顺序（`00a` 到 `14b`）。这些页面调用的脚本不在本仓库中。

下面用到的词：

- **Profile**：描述一块芯片的 `profile.yaml` 文件。
- **profile_id**：芯片的短名称，必须和所在文件夹名相同。
- **panel_n_sites**：芯片上的位点数。
- **Schema**：`profiles/profile.schema.json`，列出必填键、类型和最小值。

## 2. 登记一个新的芯片 profile

![登记新的芯片 profile](fig01_profile_registration_lifecycle.png)

**图 1.** 从空白模板到检查通过的 profile，共五步。

1. 从 [`templates/`](../../templates/) 开始。其中 `profile.yaml` 写着 `profile_id: your_chip_slug` 和 `panel_n_sites: 0`。
2. 复制文件夹：`cp -R templates profiles/examples/my_chip`。`list-examples` 和测试只查看 `profiles/examples/` 下面的内容。
3. 填写 `profile.yaml`：`profile_id`（与文件夹名相同）、`label`、`panel_n_sites`（至少为 1 的整数）和 `coordinate_system`。
4. 填写 `CLAIMS.md`，列出可用于决策的结论和探索性结论。
5. 用 `gtbs-kit list-examples`、`gtbs-kit validate-profile` 和 `python -m pytest -q tests` 检查。

## 3. 两道校验关卡

![两道校验关卡](fig02_validation_gates.png)

**图 2.** 命令行检查和测试套件读的是同一个文件，但检查的规则不同。

**关卡 A：`gtbs-kit validate-profile <file>`。** 它调用 [`src/gtbs_kit/load_profile.py`](../../src/gtbs_kit/load_profile.py) 里的 `load_profile()`。这个函数检查 YAML 是否为映射（mapping），以及是否有 `profile_id` 和 `panel_n_sites`。成功时把文件按排序、缩进的 JSON 打印出来；失败时抛出 `ValueError`。它不读取 schema 文件，也不检查 BED 或 VCF 路径是否存在。可选的浏览器页面 `streamlit run app.py` 调用的也是同一个 `load_profile()`。

**关卡 B：`python -m pytest -q tests`。** [`tests/test_profile_schema.py`](../../tests/test_profile_schema.py) 检查每一个 `profiles/examples/*/profile.yaml`：

- 必填键：`profile_id`、`label`、`panel_n_sites`；
- 类型，且 `panel_n_sites` 至少为 1；
- `profile_id` 不能为空；
- `profile_id` 必须等于文件夹名。

复制过来的模板在填写之前无法通过关卡 B。

## 4. 芯片位点和捕获质控

![哪些环节检查芯片位点](fig03_profile_checks_and_site_qc.png)

**图 3.** 本工具包只检查 profile 文件。对位点和捕获质量的检查写在分析步骤里。

- 在本工具包中，`validate-profile` 和测试检查的是 profile 的键，不检查 `sites_bed`、`panel_info`、`dosage_cache`，也不检查位点本身。
- [步骤 00a](../../steps/00a-panel-sites-and-metadata.md) 处理 panel 位点和样本信息，在任何新样本之前与 `00b` 到 `00e` 一起完成。
- [步骤 02a](../../steps/02a-capture-qc-metrics.md) 处理单个样本的捕获质控。它读取去重后的 BAM、位点 BED 和可选的样本 VCF，写出 `results/{sample}.qc.tsv`，内容包括中靶比例、富集倍数、1x、5x、10x 覆盖广度和测序深度。该步骤说明没有记录统一的通过或不通过阈值。

这些步骤文件里提到的脚本不属于本仓库。

## 5. Profile 文件夹和留在本地的文件

![Profile 文件夹](fig04_profile_directory_layout.png)

**图 4.** 文件夹结构、命名规则、只放在本地的文件和软件包版本。

- 每块芯片在 `profiles/examples/` 下有一个文件夹，文件夹名等于 `profile_id`。
- `sites_bed`、`panel_info` 和 `dosage_cache` 指向保存在你自己机器上的文件。示例 profile 里它们是注释。`.gitignore` 排除了 `data/**` 和 `results/**`，只保留占位文件。
- 软件包版本是 `0.1.0`。`profile.yaml` 没有版本字段，schema 允许额外的键（`"additionalProperties": true`）。

## 6. 从头到尾的使用流程

![使用流程](fig05_end_to_end_cli_flow.png)

**图 5.** [`docs/steps.md`](../../docs/steps.md) 中的七个步骤，以及 profile 中写明的输出。

1. 安装：`pip install -e ".[dev]"`。`gtbs-kit --help` 列出两个命令：`validate-profile` 和 `list-examples`。
2. 阅读示例 profile。
3. 为你的芯片复制一个 profile。
4. 填写 profile。
5. 用 `validate-profile`、`list-examples` 和 `pytest` 校验。
6. 把 BED、样本表和剂量文件放到你的机器上，并让 profile 中的键指向它们。
7. 按 `steps/` 运行分析流程。单靠本仓库无法生成报告。

profile 在 `handin` 下写了两个输出：`suite` 是 `*.sample-first-v2.report.html`（在步骤 13b 写出），`cloud` 是 `chip.json`（可选步骤 14a 和 14b）。[`src/gtbs_kit/spi.py`](../../src/gtbs_kit/spi.py) 定义了四个接口：`Profile`、`Caller`、`ReportSink` 和 `CloudDoor`，它们的实现是私有插件。

命令：

```bash
gtbs-kit list-examples
gtbs-kit validate-profile profiles/examples/grapevine_167k/profile.yaml
python -m pytest -q tests
streamlit run app.py
```

## 重新绘制图片

```bash
cd figures/verified_20261224
python3 scripts/generate_figures.py /path/to/empty/folder
```

脚本不会覆盖已有文件，所以请给它一个空文件夹，再比较校验和。
