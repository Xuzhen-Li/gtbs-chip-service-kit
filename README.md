# Genotyping by Target Sequencing Chip Service Kit

English | [中文](README.zh.md)

This kit helps you describe a genotyping by target sequencing chip (capture panel) in a small `profile.yaml` file and check that the file is filled out properly. The Python package is called `gtbs_kit`, and the command you run in your terminal is `gtbs-kit`.

Please note that this repository does not genotype samples itself. Instead, it gives you the profile format, a working example for the grapevine 167K panel, a blank template for setting up your own chip, and a written analysis order in [steps/](steps/). The actual analysis scripts mentioned in those steps are not included here. If you want to see a full grapevine analysis walkthrough, take a look at [grapeancestry](https://github.com/Xuzhen-Li/grapeancestry) (demo report: [ramos2019_np.batch.report.html](https://xuzhen-li.github.io/grapeancestry/demo/results/ramos2019_np.batch.report.html)). You can also read about how the grapevine sites were chosen in [grapevine-chip](https://github.com/Xuzhen-Li/grapevine-chip).

## Install

You will need Python 3.11 or newer installed on your computer. Open your terminal and run these commands one by one to download the repository and set it up:

```bash
git clone https://github.com/Xuzhen-Li/gtbs-chip-service-kit.git
cd gtbs-chip-service-kit
python3 -m venv .venv
. .venv/bin/activate
pip install -e ".[dev]"
```

## Try it

Once installed, you can list the included examples and check the grapevine example profile:

```bash
gtbs-kit list-examples
gtbs-kit validate-profile profiles/examples/grapevine_167k/profile.yaml
```

Here is what the second command prints (run on 2026-11-15):

```json
{
  "claims_doc": "CLAIMS.md",
  "coordinate_system": "VS-1",
  "handin": {
    "cloud": "chip.json",
    "suite": "*.sample-first-v2.report.html"
  },
  "label": "Grapevine 167K genotyping by target sequencing / liquid-capture panel (example only)",
  "panel_n_sites": 167433,
  "profile_id": "grapevine_167k",
  "walkthrough_url": "https://github.com/Xuzhen-Li/grapeancestry"
}
```

## Add your own chip

To set up your own chip, copy the blank template folder, edit `profile.yaml` with your chip's details, and run the check and test suite:

```bash
cp -R templates profiles/examples/my_chip
# edit profiles/examples/my_chip/profile.yaml: profile_id, label, panel_n_sites, coordinate_system
gtbs-kit validate-profile profiles/examples/my_chip/profile.yaml
python -m pytest -q tests
```

Keep in mind that `validate-profile` only checks whether `profile_id` and `panel_n_sites` are present. The test suite does a stricter check on every profile inside `profiles/examples/`: it verifies all required keys, top-level value types, and minimum values listed in `profiles/profile.schema.json` (for example, `panel_n_sites` must be a whole number of at least 1), and it makes sure `profile_id` matches the folder name. Because of this, a freshly copied template will fail the tests until you fill in your own values. For step-by-step notes, see [docs/steps.md](docs/steps.md).

Keep your large data files, such as genomes, FASTQ files, VCFs, and dosage matrices, stored on your own computer. Point `sites_bed`, `panel_info`, and `dosage_cache` to those local file paths, and do not commit them to Git.

## Files

| Path | What it is |
|------|------------|
| `src/gtbs_kit/` | Profile loader and the `gtbs-kit` command |
| `profiles/profile.schema.json` | Profile format |
| `profiles/examples/grapevine_167k/` | Example profile |
| `templates/` | Blank profile to copy |
| `steps/` | Analysis order, `00a` to `14b` (scripts not included) |
| `platform/` | Interface notes (`gtbs_kit.spi`) |
| `app.py` | Optional browser page for the same check (`pip install streamlit`, then `streamlit run app.py`) |
| [`docs/REPO_LAYOUT.md`](docs/REPO_LAYOUT.md) | What is kept public and what is not |

## License

MIT, see [LICENSE](LICENSE). Xuzhen Li, [ORCID](https://orcid.org/0000-0003-3670-6657).
