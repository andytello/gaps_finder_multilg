# Gaps Finder Multi Linkage Group

When analysing biological data such as BLAST results, it's very hard to see if the results are as good as it seems. So this project helps to identify missing intervals (gaps) in a sequence and reports coverage statistics respecting your query lenght.
This update allows to analyse results from multiple linkage groups as a whole. It helps to better understand the nature of the BLAST results.

## What it does

- Parses interval data from raw text.
- Groups intervals by linkage group identifier.
- Merges overlapping and adjacent intervals.
- Computes missing coverage gaps for a fixed sequence length.
- Reports total missing bases, coverage percentage, and per-group summaries.

## Project files

- `main.py`: example entrypoint that runs the analysis on default input.
- `analysis_functions.py`: reusable analysis functions and result printing helper.
- `README.md`: project documentation.

## Usage

1. Edit `DEFAULT_INPUT_DATA` in `main.py` with your interval text.
2. Set `SEQUENCE_LENGTH` to the length of the sequence you are analyzing.
3. Run the script from the project folder:

```bash
python main.py
```

The script prints:

- overall coverage statistics
- total missing bases
- number of missing gaps
- per-group coverage and merged intervals

## Input format

Input is a text block containing group labels and numeric start/end coordinate pairs.
Each record should include a group identifier followed by two positions.

Example:

```
lg7 1 122, lg7 267 415, lg22 4969 5071
```

This will be parsed as three ranges:

- `lg7` from 1 to 122
- `lg7` from 267 to 415
- `lg22` from 4969 to 5071

The script merges overlapping or adjacent intervals and reports coverage per group and overall.

## Notes

- The interval parser supports labels like `lg7`, `lg22`, or `ptg000527l`.
- If a start value is greater than an end value, the script swaps them automatically.
- The analysis assumes a fixed-length sequence and computes gaps against that full range.
