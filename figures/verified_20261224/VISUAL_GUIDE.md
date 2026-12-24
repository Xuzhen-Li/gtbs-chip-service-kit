# Visual guide to the chip service kit

[中文](VISUAL_GUIDE.zh.md)

This guide walks through the repository with five pictures. All five are **schematics / teaching diagrams** drawn by the Python scripts in [`scripts/`](scripts/). They use example values only and are **not experimental data**. Credits and checksums are in [`FIGURE_ATTRIBUTION_20261224.md`](../../FIGURE_ATTRIBUTION_20261224.md).

## 1. What is this repository?

The kit describes a genotyping chip (a capture panel) in a short `profile.yaml` file and checks that file. It does not genotype samples. It holds:

- the profile format, `profiles/profile.schema.json`;
- one example profile, `profiles/examples/grapevine_167k/`;
- a blank profile to copy, `templates/`;
- a small Python package, `src/gtbs_kit/`, with the command `gtbs-kit`;
- a written analysis order in [`steps/`](../../steps/) (`00a` to `14b`). The scripts those pages call are not in this repository.

Terms used below:

- **Profile**: the `profile.yaml` file that names one chip.
- **profile_id**: the short name of the chip. It must be the same as the folder name.
- **panel_n_sites**: how many sites are on the chip.
- **Schema**: the file `profiles/profile.schema.json` that lists required keys, types and minimums.

## 2. Registering a new chip profile

![Registering a new chip profile](fig01_profile_registration_lifecycle.png)

**Figure 1.** Five steps from the blank template to a checked profile.

1. Start from [`templates/`](../../templates/). Its `profile.yaml` has `profile_id: your_chip_slug` and `panel_n_sites: 0`.
2. Copy the folder: `cp -R templates profiles/examples/my_chip`. `list-examples` and the tests only look under `profiles/examples/`.
3. Fill in `profile.yaml`: `profile_id` (equal to the folder name), `label`, `panel_n_sites` (an integer of at least 1) and `coordinate_system`.
4. Fill in `CLAIMS.md`, which lists decision-grade and exploratory claims.
5. Check with `gtbs-kit list-examples`, `gtbs-kit validate-profile` and `python -m pytest -q tests`.

## 3. Two validation gates

![Two validation gates](fig02_validation_gates.png)

**Figure 2.** The command-line check and the test suite read the same file but check different rules.

**Gate A, `gtbs-kit validate-profile <file>`.** It calls `load_profile()` in [`src/gtbs_kit/load_profile.py`](../../src/gtbs_kit/load_profile.py). That function checks that the YAML is a mapping and that `profile_id` and `panel_n_sites` are present. On success it prints the file as sorted, indented JSON. On failure it raises `ValueError`. It does not read the schema file, and it does not check whether BED or VCF paths exist. The optional browser page `streamlit run app.py` calls the same `load_profile()`.

**Gate B, `python -m pytest -q tests`.** [`tests/test_profile_schema.py`](../../tests/test_profile_schema.py) checks every `profiles/examples/*/profile.yaml`:

- required keys: `profile_id`, `label`, `panel_n_sites`;
- types, and `panel_n_sites` must be at least 1;
- `profile_id` must not be empty;
- `profile_id` must equal the folder name.

The copied template fails Gate B until it is filled in.

## 4. Panel sites and capture QC

![What checks the panel sites](fig03_profile_checks_and_site_qc.png)

**Figure 3.** This kit checks only the profile file. Checks on the sites and on capture quality are described in the analysis steps.

- In this kit, `validate-profile` and the tests check the profile keys. They do not check `sites_bed`, `panel_info`, `dosage_cache` or the sites themselves.
- [Step 00a](../../steps/00a-panel-sites-and-metadata.md) covers the panel sites and sample metadata. It runs before any new sample, together with `00b` to `00e`.
- [Step 02a](../../steps/02a-capture-qc-metrics.md) covers capture QC for one sample. It reads the markdup BAM, the sites BED and an optional query VCF, and writes `results/{sample}.qc.tsv` with on-target percent, fold enrichment, breadth at 1x, 5x and 10x, and depth. The step notes that no universal pass or fail threshold is recorded.

The scripts named in those step files are not part of this repository.

## 5. Profile folders and what stays local

![Profile folders](fig04_profile_directory_layout.png)

**Figure 4.** Folder layout, the naming rule, local-only files and the package version.

- Each chip has one folder under `profiles/examples/`, and the folder name equals `profile_id`.
- `sites_bed`, `panel_info` and `dosage_cache` point at files kept on your own machine. In the example profile they are comments. `.gitignore` excludes `data/**` and `results/**` except the placeholder files.
- The package version is `0.1.0`. `profile.yaml` has no version field, and the schema allows extra keys (`"additionalProperties": true`).

## 6. End-to-end use

![End-to-end use](fig05_end_to_end_cli_flow.png)

**Figure 5.** The seven steps in [`docs/steps.md`](../../docs/steps.md), and the outputs named in the profile.

1. Install: `pip install -e ".[dev]"`. `gtbs-kit --help` lists two commands, `validate-profile` and `list-examples`.
2. Read the example profile.
3. Copy a profile for your chip.
4. Fill in the profile.
5. Validate with `validate-profile`, `list-examples` and `pytest`.
6. Stage the BED, sample table and dosage file on your machine, and point the profile keys at them.
7. Run the analysis suite following `steps/`. This repository alone cannot run the report.

The profile names two outputs under `handin`: `suite` is `*.sample-first-v2.report.html` (written at step 13b), and `cloud` is `chip.json` (optional steps 14a and 14b). [`src/gtbs_kit/spi.py`](../../src/gtbs_kit/spi.py) defines four interfaces: `Profile`, `Caller`, `ReportSink` and `CloudDoor`. Their implementations are private plugins.

Commands:

```bash
gtbs-kit list-examples
gtbs-kit validate-profile profiles/examples/grapevine_167k/profile.yaml
python -m pytest -q tests
streamlit run app.py
```

## Redraw the figures

```bash
cd figures/verified_20261224
python3 scripts/generate_figures.py /path/to/empty/folder
```

The script refuses to overwrite existing files, so give it an empty folder and compare checksums.
