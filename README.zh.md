# 靶向测序分型芯片服务套件

[English](README.md) | 中文

这套工具用来帮你把一块靶向测序基因分型芯片（捕获 panel）的基本信息写进一份简洁的 `profile.yaml` 配置文件里，并检查这份文件写得对不对。它的 Python 包名是 `gtbs_kit`，在命令行里运行的工具名是 `gtbs-kit`。

需要注意，本仓库本身不负责给样本做分型。它提供的是配置文件的标准格式、一份葡萄 167K panel 的现成示例、一份用来新建芯片的空白模板，以及整理在 [steps/](steps/) 里的分析步骤顺序；这些步骤中提到的具体脚本并不在这个仓库里。如果你想看一套能完整跑通的葡萄分析示例，可以参考 [grapeancestry](https://github.com/Xuzhen-Li/grapeancestry)（演示报告：[ramos2019_np.batch.report.html](https://xuzhen-li.github.io/grapeancestry/demo/results/ramos2019_np.batch.report.html)）；想了解葡萄位点是怎么筛选出来的，可以看 [grapevine-chip](https://github.com/Xuzhen-Li/grapevine-chip)。

## 安装

请先确认电脑上安装了 Python 3.11 或更新版本，然后打开终端依次运行下面的命令来下载并安装：

```bash
git clone https://github.com/Xuzhen-Li/gtbs-chip-service-kit.git
cd gtbs-chip-service-kit
python3 -m venv .venv
. .venv/bin/activate
pip install -e ".[dev]"
```

## 试一下

装好之后，你可以先看看仓库里自带了哪些示例，再试着校验一下葡萄示例配置文件：

```bash
gtbs-kit list-examples
gtbs-kit validate-profile profiles/examples/grapevine_167k/profile.yaml
```

第二条命令会在终端里用 JSON 格式打印出示例配置，其中 `panel_n_sites` 为 167433，`coordinate_system` 为 `VS-1`（2026-11-15 实测，完整输出可以看英文 README）。

## 加入自己的芯片

如果你想登记自己的芯片，先把空白模板文件夹复制一份，按提示修改 `profile.yaml`，再运行校验命令和测试套件即可：

```bash
cp -R templates profiles/examples/my_chip
# 编辑 profiles/examples/my_chip/profile.yaml：profile_id、label、panel_n_sites、coordinate_system
gtbs-kit validate-profile profiles/examples/my_chip/profile.yaml
python -m pytest -q tests
```

这里有个小区别：`validate-profile` 只会检查 `profile_id` 和 `panel_n_sites` 这两个字段有没有写。而测试套件会更严格，它会对照 `profiles/profile.schema.json` 逐一检查 `profiles/examples/` 下的每一份配置，确认所有必填项、顶层数据类型和最小值是否合格（比如 `panel_n_sites` 必须是不小于 1 的整数），还会核对 `profile_id` 是不是和文件夹名字一致。所以刚复制出来的空白模板在填完信息之前，跑测试是不会通过的。详细的分步说明见 [docs/steps.md](docs/steps.md)。

基因组、FASTQ、VCF 和剂量矩阵这类数据文件请留在你自己的电脑里，只需在配置中用 `sites_bed`、`panel_info`、`dosage_cache` 指向它们的本地路径，不要提交到 Git 仓库里。

## 文件

| 路径 | 内容 |
|------|------|
| `src/gtbs_kit/` | 配置加载与 `gtbs-kit` 命令 |
| `profiles/profile.schema.json` | 配置格式 |
| `profiles/examples/grapevine_167k/` | 示例配置 |
| `templates/` | 可复制的空白配置 |
| `steps/` | 分析顺序，`00a` 到 `14b`（不含脚本） |
| `platform/` | 接口说明（`gtbs_kit.spi`） |
| `app.py` | 可选的网页版检查（先运行 `pip install streamlit`，再运行 `streamlit run app.py`） |
| [`docs/REPO_LAYOUT.md`](docs/REPO_LAYOUT.md) | 哪些内容公开，哪些不公开 |

## 许可证

MIT，见 [LICENSE](LICENSE)。Xuzhen Li，[ORCID](https://orcid.org/0000-0003-3670-6657)。
