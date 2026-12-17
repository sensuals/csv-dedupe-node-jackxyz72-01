"""Fastest CSV Dedupe Sprint in Node entry.

Writes one short Node program, main.mjs, to /output/entry.txt. The
program deduplicates CSV rows in one pass with one Set of whole-line
keys: the header is printed once unchanged, exact duplicate data rows
are removed keeping the first occurrence in original order, one
trailing empty line is ignored, and every output line ends in a
newline. The text is fixed, so every run in the no-network sandbox
writes exactly the same bytes.
"""

from pathlib import Path

ENTRY = """// main.mjs — one pass, one Set, whole-line keys (no CSV parser).
import {readdirSync,readFileSync,writeFileSync} from 'node:fs';

// Id from argv, else every /input/*.in file.
const arg=process.argv[2]?.replace(/\\.in$/,'');
const ids=arg?[arg]:readdirSync('/input').filter(f=>f.endsWith('.in')).map(f=>f.slice(0,-3));

for(const id of ids){
  const lines=readFileSync(`/input/${id}.in`,'utf8').split(/\\r?\\n/);
  if(lines.at(-1)==='')lines.pop(); // final newline (LF or CRLF)
  if(lines.at(-1)==='')lines.pop(); // one trailing empty line ignored
  const seen=new Set(),kept=[lines[0]]; // header once, not in seen
  for(let i=1;i<lines.length;i++){
    const row=lines[i],size=seen.size;
    seen.add(row); // exact match; first occurrence, order kept
    if(seen.size>size)kept.push(row); // one Set lookup per row
  }
  writeFileSync(`/output/${id}.out`,lines.length?kept.join('\\n')+'\\n':'');
}"""

DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 1000


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    # The judged program must name its input and output paths and the
    # Set that carries the whole-line dedupe.
    for marker in ("/input/", "/output/", "new Set()"):
        if marker not in text:
            raise ValueError(f"entry is missing {marker!r}")


def main() -> None:
    check_entry(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
