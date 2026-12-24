#!/usr/bin/env python3
"""Generate the chip service kit teaching schematics (schematic only; no data).

The drawings follow the repository files: src/gtbs_kit/cli.py, src/gtbs_kit/load_profile.py,
src/gtbs_kit/spi.py, profiles/profile.schema.json, tests/test_profile_schema.py,
templates/, profiles/examples/grapevine_167k/, docs/steps/ and steps/.

Writes PNG files next to this script's parent folder. Existing files are never overwritten.
Usage: python3 generate_figures.py [output_dir]
"""
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_helpers import Canvas, PAL, INK, MUTED, LINE, font  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
TAG = "Schematic / \u6559\u5b66\u793a\u610f\u56fe - drawn from the repository files, not experimental data"


def out(name):
    return os.path.join(OUT, name)


def mono_lines(c, x, y, lines, size=23, lh=1.45, fill=INK):
    for i, ln in enumerate(lines):
        c.text(x, y + i * int(size * lh), ln, size, False, fill, mono=True)


# ---------------------------------------------------------------- fig 1
def fig1():
    c = Canvas(2000, 1180, "Registering a new chip profile",
               "From the blank templates/ folder to a profile that list-examples and the tests accept", TAG)
    steps = [
        ("1. Start from templates/", "blue",
         ["templates/", "  profile.yaml", "  CLAIMS.md", "  MANIFEST.md", "  README.md"],
         "The blank profile.yaml has", "profile_id: your_chip_slug", "panel_n_sites: 0"),
        ("2. Copy it", "teal",
         ["cp -R templates \\", "  profiles/examples/\\", "  my_chip"],
         "list-examples and the tests", "only look under", "profiles/examples/"),
        ("3. Fill profile.yaml", "orange",
         ["profile_id: my_chip", "label: ...", "panel_n_sites: 12345", "coordinate_system: ..."],
         "profile_id must equal the", "folder name (my_chip);", "panel_n_sites must be >= 1"),
        ("4. Fill CLAIMS.md", "purple",
         ["- Decision-grade:", "  (list)", "- Exploratory:", "  (list)"],
         "The template leaves both", "lists empty; the example", "CLAIMS.md is filled in"),
        ("5. Check", "green",
         ["gtbs-kit", "  list-examples", "gtbs-kit", "  validate-profile \\",
          "  profiles/examples/\\", "  my_chip/profile.yaml", "python -m pytest \\", "  -q tests"],
         "list-examples prints every", "folder there that contains", "profile.yaml"),
    ]
    w, gap, x0, y0, h = 350, 32, 70, 190, 760
    for i, (title, col, code, n1, n2, n3) in enumerate(steps):
        x = x0 + i * (w + gap)
        c.box(x, y0, w, h, col)
        _, o = PAL[col]
        c.text(x + 22, y0 + 20, title, 30, True, o)
        c.d.rounded_rectangle((x + 18, y0 + 80, x + w - 18, y0 + 80 + 300), radius=12,
                              fill="#FFFFFF", outline=o, width=2)
        mono_lines(c, x + 34, y0 + 98, code, 20)
        for ln in code:
            assert c.d.textlength(ln, font=font(20, mono=True)) <= w - 18 - 34 - 12, ("overflow", ln)
        c.block(x + 22, y0 + 420, "\n".join([n1, n2, n3]), w - 44, 25)
        if i < len(steps) - 1:
            c.arrow((x + w + 2, y0 + h / 2), (x + w + gap - 2, y0 + h / 2))
    c.text(70, 990, "Keep genomes, FASTQ, VCFs and dosage matrices on your own machine; do not commit them.",
           26, False, MUTED)
    c.save(out("fig01_profile_registration_lifecycle.png"))


# ---------------------------------------------------------------- fig 2
def fig2():
    c = Canvas(2000, 1300, "Two validation gates for profile.yaml",
               "The command-line check and the test suite read the same file but check different rules", TAG)
    # input
    c.lines_card(70, 200, 520, 420, "profile.yaml", [
        "profile_id: grapevine_167k",
        "label: Grapevine 167K ...",
        "panel_n_sites: 167433",
        "coordinate_system: VS-1",
        "handin:",
        "  cloud: chip.json",
        "  suite: \"*.sample-first-...\"",
        "claims_doc: CLAIMS.md",
    ], "gray", mono=True, bsize=21)
    c.text(70, 640, "Shown: profiles/examples/grapevine_167k/", 22, False, MUTED, mono=True)

    # gate A
    c.lines_card(700, 200, 600, 470, "Gate A: validate-profile", [
        "gtbs-kit validate-profile <file>",
        "streamlit run app.py (same load)",
        "",
        "load_profile() checks:",
        "  - YAML is a mapping",
        "  - profile_id is present",
        "  - panel_n_sites is present",
        "",
        "Does not read the schema file.",
    ], "blue", bsize=23)
    # gate B
    c.lines_card(1360, 200, 580, 470, "Gate B: the test suite", [
        "python -m pytest -q tests",
        "",
        "For every profiles/examples/*/",
        "profile.yaml, checks:",
        "  - required: profile_id, label,",
        "    panel_n_sites",
        "  - types; panel_n_sites >= 1",
        "  - profile_id not empty",
        "  - profile_id == folder name",
    ], "purple", bsize=23)
    # profile -> Gate A, Gate A -> Gate B (no arrow crosses a card)
    c.arrow((592, 435), (698, 435))
    c.arrow((1302, 435), (1358, 435))

    # outcomes
    c.lines_card(700, 760, 600, 400, "Gate A result", [
        "Pass: prints the YAML as",
        "sorted, indented JSON.",
        "",
        "Fail: ValueError when the",
        "file is not a mapping or a",
        "required key is missing.",
        "",
        "Does not check BED/VCF paths.",
    ], "green", bsize=23)
    c.lines_card(1360, 760, 580, 400, "Gate B result", [
        "Pass: problems list is empty.",
        "",
        "Fail: for example the copied",
        "template gives",
        "\"panel_n_sites must be at",
        "least 1\" until it is filled in.",
    ], "green", bsize=23)
    c.arrow((1000, 672), (1000, 758))
    c.arrow((1650, 672), (1650, 758))
    c.lines_card(70, 760, 520, 400, "Why both?", [
        "Gate A is a quick load:",
        "it prints what was read.",
        "",
        "Gate B is the full check",
        "of profiles/profile.schema.json",
        "and the folder-name rule.",
        "",
        "Run Gate B after editing.",
    ], "yellow", bsize=23)
    c.save(out("fig02_validation_gates.png"))


# ---------------------------------------------------------------- fig 3
def fig3():
    c = Canvas(2000, 1300, "What checks the panel sites, and where it runs",
               "This kit only checks the profile file; site and capture QC belong to the analysis steps", TAG)
    cols = [
        (70, "In this kit: profile checks", "blue", [
            ("validate-profile", "keys profile_id and\npanel_n_sites present"),
            ("pytest tests", "schema keys, types,\npanel_n_sites >= 1,\nfolder name = profile_id"),
            ("Not checked here", "sites_bed, panel_info,\ndosage_cache paths and\nthe sites themselves"),
        ]),
        (720, "Step 00a: panel sites", "teal", [
            ("Input", "panel sites and\nsample metadata"),
            ("Files", "sites BED, e.g.\ndata/panel/panel167k.sites.bed\n(staged locally)"),
            ("Runs", "before any new sample,\nwith 00b to 00e"),
        ]),
        (1370, "Step 02a: capture QC", "orange", [
            ("Input", "markdup BAM, sites BED,\noptional query VCF"),
            ("Output", "results/{sample}.qc.tsv:\non-target %, fold enrichment,\nbreadth 1x/5x/10x, depth"),
            ("Thresholds", "no universal pass or fail\nthreshold is recorded"),
        ]),
    ]
    for x, title, col, rows in cols:
        c.box(x, 190, 560, 860, col)
        _, o = PAL[col]
        c.text(x + 24, 208, title, 30, True, o)
        yy = 280
        for h, body in rows:
            c.d.rounded_rectangle((x + 20, yy, x + 540, yy + 235), radius=12, fill="#FFFFFF", outline=o, width=2)
            c.text(x + 40, yy + 14, h, 26, True, o)
            c.block(x + 40, yy + 58, body, 480, 23)
            yy += 255
    c.arrow((632, 620), (716, 620), dashed=True)
    c.arrow((1282, 620), (1366, 620), dashed=True)
    c.text(70, 1085, "Dashed arrows: order of work, not a data flow inside this package.", 25, False, MUTED)
    c.text(70, 1130, "The step files in steps/ describe the analysis; the scripts they call are not in this repository.",
           25, False, MUTED)
    c.save(out("fig03_profile_checks_and_site_qc.png"))


# ---------------------------------------------------------------- fig 4
def fig4():
    c = Canvas(2000, 1300, "Profile folders: what is in git and what stays local",
               "One folder per chip under profiles/examples/, named after its profile_id", TAG)
    tree = [
        ("gtbs-chip-service-kit/", 0, "gray"),
        ("profiles/", 1, "blue"),
        ("profile.schema.json      rules for profile.yaml", 2, "blue"),
        ("examples/", 2, "blue"),
        ("grapevine_167k/      example chip", 3, "green"),
        ("profile.yaml", 4, "green"),
        ("CLAIMS.md", 4, "green"),
        ("README.md", 4, "green"),
        ("my_chip/             your copy", 3, "orange"),
        ("profile.yaml", 4, "orange"),
        ("CLAIMS.md", 4, "orange"),
        ("templates/               blank profile to copy", 1, "purple"),
        ("profile.yaml  CLAIMS.md  MANIFEST.md  README.md", 2, "purple"),
        ("src/gtbs_kit/            load_profile.py, cli.py, spi.py", 1, "gray"),
        ("tests/                   test_profile_schema.py", 1, "gray"),
        ("data/, results/          placeholders only in git", 1, "red"),
    ]
    c.box(70, 190, 1080, 1000, "white")
    y = 220
    for text, lvl, col in tree:
        _, o = PAL[col]
        x = 110 + lvl * 46
        if lvl > 0:
            c.d.line((x - 26, y + 17, x - 8, y + 17), fill="#9AA5B1", width=2)
            c.d.line((x - 26, y - 20, x - 26, y + 17), fill="#9AA5B1", width=2)
        c.text(x, y, text, 25, lvl <= 1, o if lvl <= 3 else INK, mono=True)
        y += 58

    c.lines_card(1200, 190, 740, 300, "Naming rule", [
        "Folder name = profile_id.",
        "",
        "profiles/examples/grapevine_167k/",
        "holds profile_id: grapevine_167k.",
        "",
        "The tests fail if they differ.",
    ], "green", bsize=24)
    c.lines_card(1200, 520, 740, 320, "Local-only files", [
        "sites_bed, panel_info and",
        "dosage_cache point at files",
        "kept on your machine.",
        "",
        "In the example they are comments.",
        ".gitignore excludes data/** and",
        "results/** except placeholders.",
    ], "red", bsize=24)
    c.lines_card(1200, 870, 740, 320, "Version", [
        "Package version: 0.1.0",
        "(pyproject.toml, __init__.py).",
        "",
        "profile.yaml has no version",
        "field; the schema allows extra",
        "keys (additionalProperties: true).",
    ], "gray", bsize=24)
    c.save(out("fig04_profile_directory_layout.png"))


# ---------------------------------------------------------------- fig 5
def fig5():
    c = Canvas(2000, 1360, "End-to-end use of the kit",
               "The seven steps in docs/steps.md, with the outputs the profile names", TAG)
    steps = [
        ("1. Install", "pip install -e \".[dev]\"\ngtbs-kit --help\nlists 2 commands"),
        ("2. Read the example", "profiles/examples/\ngrapevine_167k/\nprofile.yaml"),
        ("3. Copy a profile", "cp -R templates\nprofiles/examples/\nyour_chip"),
        ("4. Fill the profile", "profile_id, label,\npanel_n_sites,\ncoordinate_system"),
        ("5. Validate", "validate-profile,\nlist-examples,\npytest -q tests"),
        ("6. Stage data locally", "sites_bed, panel_info,\ndosage_cache point to\nlocal files"),
        ("7. Run the suite", "steps/ 00a to 14b;\nscripts are not\nin this repo"),
    ]
    w, gap, x0 = 250, 22, 60
    for i, (t, body) in enumerate(steps):
        x = x0 + i * (w + gap)
        col = "blue" if i < 5 else ("orange" if i == 5 else "gray")
        c.card(x, 190, w, 300, t, body, col, tsize=26, bsize=21, pad=18)
        if i < len(steps) - 1:
            c.arrow((x + w + 1, 340), (x + w + gap - 1, 340), head=12)
    c.text(60, 520, "Steps 1 to 5 run with this package. Step 6 uses files on your machine. Step 7 needs the analysis suite.",
           25, False, MUTED)

    # outputs
    c.lines_card(60, 600, 600, 330, "handin.suite", [
        "*.sample-first-v2.report.html",
        "",
        "Written at step 13b after",
        "01a to 13a for each sample.",
    ], "green", bsize=24, mono=False)
    c.lines_card(700, 600, 600, 330, "handin.cloud", [
        "chip.json",
        "",
        "Optional steps 14a and 14b.",
        "Not part of the v1 report.",
    ], "teal", bsize=24)
    c.lines_card(1340, 600, 600, 330, "Interfaces in gtbs_kit.spi", [
        "Profile, Caller,",
        "ReportSink, CloudDoor",
        "",
        "Implementations are private",
        "plugins; platform/ holds notes.",
    ], "purple", bsize=24)
    for x in (360, 1000, 1640):
        c.arrow((x, 560), (x, 598), dashed=True)
    c.lines_card(60, 970, 1880, 280, "Commands to remember", [
        "gtbs-kit list-examples",
        "gtbs-kit validate-profile profiles/examples/grapevine_167k/profile.yaml",
        "python -m pytest -q tests",
        "streamlit run app.py        (optional browser page; needs pip install streamlit)",
    ], "yellow", bsize=24, mono=True)
    c.save(out("fig05_end_to_end_cli_flow.png"))


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
