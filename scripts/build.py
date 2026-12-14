"""Build the GitHub reading list and arXiv bibliography from data/papers.csv."""

import argparse
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BEGIN = "<!-- BEGIN CATALOG -->"
END = "<!-- END CATALOG -->"
GROUPS = {
    "D1": "Perception and context",
    "D2": "Reasoning and inference",
    "E1": "Decision frequency",
    "E2": "Action and skill composition",
    "E3": "Asynchronous execution",
    "E4": "Verification and recovery",
    "X1": "Memory and skill reuse",
    "X2": "Self-improvement and learning",
    "B": "Benchmarks",
    "S": "Related surveys",
}
SECTIONS = {"D1": "Single decision", "E1": "One episode", "X1": "Across episodes"}


def load_papers():
    with (ROOT / "data/papers.csv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    seen = set()
    for number, row in enumerate(rows, start=2):
        aid = row["arxiv_id"]
        if None in row or None in row.values() or not all(
            row[k].strip() for k in ("name", "title", "summary", "authors")
        ):
            raise ValueError(f"Missing or misaligned fields at row {number}")
        if not re.fullmatch(r"\d{2}(?:0[1-9]|1[0-2])\.\d{4,5}", aid) or aid in seen:
            raise ValueError(f"Invalid or duplicate arXiv ID at row {number}: {aid}")
        seen.add(aid)
        group = row["primary"]
        tags = row["secondary"].split()
        if (group not in GROUPS or group in tags or len(tags) != len(set(tags))
                or set(tags) - (GROUPS.keys() - {"B", "S"})):
            raise ValueError(f"Invalid category at row {number}")
        url = row["resource_url"]
        if url and not re.fullmatch(r"https://[^\s|()]+", url):
            raise ValueError(f"Invalid resource URL at row {number}")
    return sorted(rows, key=lambda r: r["arxiv_id"], reverse=True)


def catalog(rows):
    groups = {k: [r for r in rows if r["primary"] == k] for k in GROUPS}
    methods = len(rows) - len(groups["B"]) - len(groups["S"])
    lines = [f"**{methods} methods · {len(groups['B'])} benchmarks · "
             f"{len(groups['S'])} related surveys**", ""]
    for group, label in GROUPS.items():
        if group in SECTIONS:
            lines += [f"## {SECTIONS[group]}", ""]
        heading = f"## {label}" if group in ("B", "S") else f"### {group} {label}"
        lines += [heading, "", "| Date | Paper | Focus | Links |", "| --- | --- | --- | --- |"]
        for row in groups[group]:
            aid = row["arxiv_id"]
            date = f"20{aid[:2]}-{aid[2:4]}"
            name = row["name"].replace("|", r"\|")
            summary = row["summary"].replace("|", r"\|")
            url = row["resource_url"]
            links = f"[PDF](https://arxiv.org/pdf/{aid})"
            if url:
                kind = "Repo" if url.startswith("https://github.com/") else "Project"
                links += f" · [{kind}]({url})"
            lines.append(f"| {date} | [{name}](https://arxiv.org/abs/{aid}) | {summary} | {links} |")
        lines.append("")
    return "\n".join(lines)


def bibliography(rows):
    entries = []
    for row in rows:
        aid = row["arxiv_id"]
        title = re.sub(r"(?<!\\)([&#%_])", r"\\\1", row["title"])
        authors = row["authors"].replace("ñ", r"{\~n}")
        key = "ra" + aid.replace(".", "")
        entries.append(
            f"@misc{{{key},\n"
            f"  title = {{{{{title}}}}},\n"
            f"  author = {{{authors}}},\n"
            f"  year = {{20{aid[:2]}}},\n"
            f"  eprint = {{{aid}}},\n"
            "  archivePrefix = {arXiv},\n"
            f"  url = {{https://arxiv.org/abs/{aid}}}\n"
            "}\n"
        )
    return "\n".join(entries)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Fail on stale generated files")
    args = cli.parse_args()
    rows = load_papers()
    readme = ROOT / "README.md"
    original = readme.read_text(encoding="utf-8")
    if original.count(BEGIN) != 1 or original.count(END) != 1 or original.index(BEGIN) >= original.index(END):
        raise ValueError("Expected one ordered pair of catalog markers in README.md")
    body = original.split(BEGIN)[0] + BEGIN + "\n\n" + catalog(rows) + "\n" + END + original.split(END)[1]
    for path, text in ((readme, body), (ROOT / "references.bib", bibliography(rows))):
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"Run python3 scripts/build.py to update {path.name}")
        else:
            path.write_text(text, encoding="utf-8")
    print(f"{len(rows)} unique papers")


if __name__ == "__main__":
    main()
