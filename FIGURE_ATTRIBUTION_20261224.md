# Figure attribution (2026-12-24)

New teaching figures for this repository. All five are **schematics / teaching diagrams** drawn by the Python scripts in `figures/verified_20261224/scripts/`. They are not experimental data and use no external images.

Guides: [English](figures/verified_20261224/VISUAL_GUIDE.md) | [中文](figures/verified_20261224/VISUAL_GUIDE.zh.md)

| Figure | Size (px) | Licence | Source / generating script | SHA-256 |
| --- | --- | --- | --- | --- |
| [fig01_profile_registration_lifecycle.png](figures/verified_20261224/fig01_profile_registration_lifecycle.png)<br>Registering a new chip profile, from templates/ to the checks | 2000 x 1180, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `52235f008bdf95ae8181e57928d0676dd54a91aee4c97f3ad0027278f5dc5c4b` |
| [fig02_validation_gates.png](figures/verified_20261224/fig02_validation_gates.png)<br>Two validation gates: validate-profile and the test suite | 2000 x 1300, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `a1494e36ecef54c6a7b03605009c11f4033c02d02ac5edc25da5d684f5a032f6` |
| [fig03_profile_checks_and_site_qc.png](figures/verified_20261224/fig03_profile_checks_and_site_qc.png)<br>Profile checks in this kit, panel sites (step 00a) and capture QC (step 02a) | 2000 x 1300, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `b0a1efefdc48492a3d9617e7b7dcb02e2fa58b4838bb18346a361bd5481c910b` |
| [fig04_profile_directory_layout.png](figures/verified_20261224/fig04_profile_directory_layout.png)<br>Profile folders, the folder-name rule, local-only files and the package version | 2000 x 1300, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `a8180c9dd38765829fdebdbe62787fea79248f079c180fdfa130fc2349310e0a` |
| [fig05_end_to_end_cli_flow.png](figures/verified_20261224/fig05_end_to_end_cli_flow.png)<br>End-to-end use: the seven steps in docs/steps.md and the named outputs | 2000 x 1360, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `cd735919ac2307be59cfe84441df1248fe45686f1e60cb9d926a9b86b678eb59` |

## Licence

The figures and the two drawing scripts in `figures/verified_20261224/` are released under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). Repository licence: MIT. No third-party images are included. Fonts used at render time (Noto Sans CJK, DejaVu Sans Mono) are not redistributed.

## Reproduce

```bash
cd figures/verified_20261224
python3 scripts/generate_figures.py /path/to/empty/folder
sha256sum /path/to/empty/folder/*.png
```

Needs Python 3 and Pillow. The script refuses to overwrite existing files; pass another output folder as the first argument to render elsewhere, then compare checksums.

## 中文说明

本仓库新增的 5 张图都是教学示意图，由 `figures/verified_20261224/scripts/` 中的 Python 脚本绘制，不是实验数据，也没有使用外部图片。图和绘图脚本以 CC0 1.0 发布。上表列出每张图的尺寸、许可、生成脚本和 SHA-256。
