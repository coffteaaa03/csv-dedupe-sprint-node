"""Entry writer for the make.fun bounty "Fastest CSV Dedupe Sprint in Node".

Writes the frozen Node program (995 of 1000 characters) to
/output/entry.txt. The program deduplicates CSV rows in one pass:
header once and never seeded into the seen-set, exact duplicate
data rows removed keeping first occurrence and original order,
whole-line comparison, one trailing empty line ignored, CRLF
normalized, every output line newline-terminated. Verified against
an independent reference on fixed and fuzz cases before freezing.
"""
import os

ENTRY = r'''import {readdirSync, readFileSync, writeFileSync, mkdirSync} from 'node:fs';

// One pass, no split array, one Set lookup per row. Header prints
// once, never seeded into `seen`: a data row equal to it survives.
const file = readdirSync('/input').find(f => f.endsWith('.in'));
let csv = readFileSync('/input/' + file, 'utf8');
if (csv.includes('\r')) csv = csv.replaceAll('\r\n', '\n');
if (csv.endsWith('\n\n')) csv = csv.slice(0, -1); // 1 trailing empty line ignored

const seen = new Set(), out = [];
let start = 0, header = true;
while (start < csv.length) {
  let end = csv.indexOf('\n', start);
  if (end < 0) end = csv.length; // last row may lack a newline
  const row = csv.slice(start, end);
  if (header) { out.push(row); header = false; }
  else { const n = seen.size; seen.add(row); if (seen.size > n) out.push(row); }
  start = end + 1;
}
mkdirSync('/output', {recursive: true});
writeFileSync('/output/' + file.slice(0, -3) + '.out',
  out.length ? out.join('\n') + '\n' : '');
'''

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(ENTRY)
