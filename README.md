# WSJ style-guide data

The readings, measurements and scripts behind the ggthemes article "The Wall Street Journal chart style, 2010 to
2014" (`vignettes/articles/wsj-styleguide.Rmd` in ggthemes). The article reads only the files `export.py` writes to
its `vignettes/articles/wsj-2010-2014/` folder. Each script's docstring gives its inputs; `export.py` lists every file
in this directory and the script that made it.

The chart images are not here. They are in the WSJ graphics corpus (`wsj-graphics-corpus/` in jrnold-projects), whose
`data/manifest.tsv` and `images/native-size/` the commands below take as arguments.

```bash
CORPUS=~/jrnold-projects.wsj-graphics-corpus/wsj-graphics-corpus
GGTHEMES=~/code/ggthemes
python3 sample_us.py kept_sorted.txt us_sample.txt   # the 405 US-desk charts that were read (seed 2026)
python3 export.py "$CORPUS/data/manifest.tsv" "$GGTHEMES/vignettes/articles/wsj-2010-2014"
```

`label_colors.py` writes `label_colors.csv`, which the article reads as `wsj-2010-2014/label-colors.csv`; copy it
there after a rerun.

`rule_ink.py` measures the gray of the solid rules that `theme_wsj(rules = "solid")` draws, on the page-one "Vitals"
charts listed in `vitals_solid.txt` (those read as having solid rules):

```bash
uv run --with numpy --with pillow python rule_ink.py "$CORPUS/images/native-size" vitals_solid.txt
```
