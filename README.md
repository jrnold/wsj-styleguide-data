# WSJ chart style, 2010 to 2014: data

**Status: stable.** Data complete; corrections welcome.

The readings, measurements and scripts behind the two [ggthemes](https://github.com/jrnold/ggthemes) articles on
the *Wall Street Journal*'s charts of 2010 to 2014: "The Wall Street Journal chart style, 2010 to 2014", which
describes the style, and "The evidence for the WSJ chart style, 2010 to 2014", which gives the counts and methods
behind it.

The corpus is 2,271 "native size" chart graphics from the *Journal*'s web image servers, as the Internet Archive
captured them: 388 from the Asia desks, all of them read, and 1,883 from the U.S. desks, of which a stratified sample
of 405 was read. Every chart was also measured from its pixels.

The chart images are not in this repository: they belong to Dow Jones & Company. `manifest.tsv` names the Wayback
Machine capture of each one, and `fetch_images.py` downloads them and checks each against its SHA-256.

## Files

| File | Contents | Written by |
|:--|:--|:--|
| `manifest.tsv` | Each chart's capture: timestamp, original URL, size, SHA-256 | |
| `kept_sorted.txt` | The 2,271 charts kept | |
| `us_sample.txt` | The 405 U.S.-desk charts that were read | `sample_us.py` |
| `readings-pass1.jsonl` | First reading of each Asia chart by a Claude subagent: text, chart types, labels, colors | |
| `readings-pass2.jsonl` | Second reading of each Asia chart, at twice the size: rules, ticks, typefaces, weights | |
| `readings-callouts.jsonl` | Reading of the number callouts on the 86 Asia charts that have them | |
| `readings-us.jsonl` | One reading at twice the size of each sampled U.S. chart, with the fields of the three readings above, and of 24 Asia charts to compare the readers | |
| `fields.csv`, `inks.csv` | Field color and flat color clusters of each chart | `measure.py` |
| `fieldclass.txt` | Field class of each chart | `classify_fields.py` |
| `bands.csv` | Share of each chart in the band tint of its field | `bandarea.py` |
| `textcolor.csv` | Darkness of the type in the title, subtitle, and source lines | `textcolor.py` |
| `label_colors.csv` | Label color against line color, for directly labeled series | `label_colors.py` |
| `ylabel-check.csv` | Y-label alignment of 48 charts, read by eye at three times the size | |
| `labelled_charts.txt`, `vitals_solid.txt` | The chart lists that `label_colors.py` and `rule_ink.py` take | |

`export.py` combines these into the five CSV files the articles read, in ggthemes'
`vignettes/articles/wsj-2010-2014/`. The evidence article documents their columns.

## Rerunning

```bash
python3 fetch_images.py images
python3 sample_us.py kept_sorted.txt us_sample.txt   # seed 2026
uv run --with numpy --with pillow --with scikit-image python measure.py images kept_sorted.txt .
rm -f fieldclass.txt && python3 classify_fields.py fields.csv fieldclass.txt   # it appends
uv run --with numpy --with pillow --with scikit-image python bandarea.py images fields.csv fieldclass.txt bands.csv
uv run --with numpy --with pillow python textcolor.py images kept_sorted.txt textcolor.csv
uv run --with numpy --with pillow --with scipy --with scikit-image \
  python label_colors.py images labelled_charts.txt label_colors.csv
uv run --with numpy --with pillow python rule_ink.py images vitals_solid.txt   # the gray of the solid rules
python3 export.py path/to/ggthemes/vignettes/articles/wsj-2010-2014
```

The readings came from Claude subagents and are kept as they were recorded; they are not rerun.

## License

The scripts, readings and measurements are under the MIT license (`LICENSE`). The chart images they describe are
not, and are not distributed here.
