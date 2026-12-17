# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/coffteaaa03/csv-dedupe-sprint-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/coffteaaa03/csv-dedupe-sprint-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
"Fastest CSV Dedupe Sprint in Node": one short Node program `main.mjs`
(995 of 1000 characters) that deduplicates CSV rows, written by
`main.py` to `/output/entry.txt`.

## The program

- Reads `/input/<id>.in`, writes `/output/<id>.out`.
- One pass over the text with `indexOf` scanning: no intermediate
  row array, one `Set` lookup per data row (add, keep if size grew).
- Header printed once unchanged and never seeded into the seen-set,
  so a data row identical to the header still survives once.
- Exact duplicate data rows removed, first occurrence and original
  order kept; rows compared as whole lines (no CSV parsing).
- One trailing empty line ignored; CRLF normalized to LF; a last
  row without a newline still gets one; every output line ends
  with a newline. Empty input produces empty output.

## Verification

- 17-case correctness suite (header-equal data row, trailing empty
  lines 0/1/2, empty middle row, CRLF, unicode, `__proto__` rows,
  quoted commas, BOM header) against 8 candidate mechanisms; the
  shipped scan was the fastest of the three that passed all cases
  on a 1M-row / 29 MB synthetic input.
- The frozen entry, run end-to-end as `main.mjs`, matched an
  independent reference on 10 fixed cases and 300 fuzz cases.
