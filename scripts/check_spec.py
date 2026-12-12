"""The spec kit's script assertions and the agent's copy (instrument 8.1 version 3, draft).

The kit (``docs/protocol/instruments/spec_kit_v1/``) writes a specification as a small linked wiki
under ``spec/``. Two things are a script's job, not a session's (layout rule 13): the mechanical
checks on a written spec, and the copy the build agent gets, with every trace stripped.

Checks (``check_tree``), each a finding naming the file and line:

- every Markdown file under ``spec/`` is listed in ``INDEX.md`` and every relative link resolves;
- in the writer's copy, every sentence of the traced pages ends with a trace (``[d:<id>]``,
  ``[f:<passage>]`` or ``[t:<turn>]``), and no ``[BRACKET]`` placeholder is left;
- ``product.md``'s In, Out and Later lists are the founding scope word for word, when a
  ``founding_scope.csv`` is given;
- no sentence of a traced page appears on another page (state once, link elsewhere);
- no banned name (the application's own names, given as a file of lines) appears anywhere;
- when the decision list is given, every decision an arm C page cites is the person with the
  need's, knowable at the start and mapped to a fitted question, and every decision
  ``left_to_builder.md`` cites is the builder's (layout rule 12);
- arm C holds no ``design/`` folder; arm D holds the six design pages.

The agent's copy (``strip_tree``) is the writer's copy with every trace and ``[built]`` tag removed
and nothing else changed.
"""

from __future__ import annotations

import csv
import re
import shutil
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

TRACE = re.compile(r"\s*\[(?:d|f|t):[^\]]+\]")
KIT = re.compile(r"\s*\[kit\]")
"""A line the kit itself wrote (a standing instruction, a fixed task line): no trace is owed."""
BUILT = re.compile(r"\s*\[built\]")
DECISION = re.compile(r"\[d:([^\]]+)\]")
PLACEHOLDER = re.compile(r"\[[A-Z][A-Z _-]+\]")
LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
SENTENCE_END = re.compile(r"[.!?]['\")]*$")

TRACED_PAGES: tuple[str, ...] = (
    "capabilities",
    "data.md",
    "rules.md",
    "access.md",
    "qualities.md",
    "constraints.md",
    "design/built_decisions.md",
)
"""Pages whose every sentence must trace (level-of-detail rule 3; layout rule 12)."""

DESIGN_PAGES: tuple[str, ...] = (
    "architecture.md",
    "data_model.md",
    "screens.md",
    "libraries.md",
    "risks.md",
    "built_decisions.md",
)
"""The ``design/`` pages arm D holds and arm C must not (layout section 4)."""

SCOPE_HEADINGS: dict[str, str] = {"capability": "In", "out_of_scope": "Out", "later": "Later"}
"""``founding_scope.csv`` kinds and the ``product.md`` scope heading each fills, verbatim."""

NOT_OWED = "Not owed:"
NOTHING_SETTLED = "Nothing settled for"
"""The kit's own two placeholder lines: a page or heading the application does not owe, or a
heading with no settled decision; neither is a sentence that needs a trace."""


@dataclass(frozen=True)
class Finding:
    """One failed assertion: where, and what."""

    file: str
    line: int
    what: str

    def __str__(self) -> str:
        return f"{self.file}:{self.line}: {self.what}"


CHECK_LOG = "check_log.md"
"""The checker's log: kept beside the pages, never indexed, never in the agent's copy."""


def _pages(spec: Path) -> list[Path]:
    return sorted(p for p in spec.rglob("*.md") if p.is_file() and p.name != CHECK_LOG)


def _rel(path: Path, spec: Path) -> str:
    return path.relative_to(spec).as_posix()


def _is_traced_page(rel: str) -> bool:
    return any(rel == page or rel.startswith(page + "/") for page in TRACED_PAGES)


def _prose_lines(text: str) -> Iterable[tuple[int, str]]:
    """Lines that carry a sentence: not headings, blank lines, fences, tables or link-only lines."""
    fenced = False
    for n, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if line.startswith("```"):
            fenced = not fenced
            continue
        if fenced or not line or line.startswith(("#", "|", "<!--")) or line == "---":
            continue
        body = re.sub(r"^(?:[-*+]|\d+\.)\s+", "", line)
        if _pointer(body) or body.startswith((NOT_OWED, NOTHING_SETTLED)):
            continue
        yield n, body


def _pointer(body: str) -> bool:
    """A line that only points elsewhere: links and at most eight other words ("The change cannot be
    saved: see")."""
    rest = KIT.sub("", TRACE.sub("", LINK.sub("", body)))
    return bool(LINK.search(body)) and len(re.findall(r"[^\W\d_]+", rest)) <= 8


def strip_text(text: str) -> str:
    """The text with every ``[d:]``, ``[f:]``, ``[t:]`` trace and ``[built]`` tag removed."""
    return KIT.sub("", BUILT.sub("", TRACE.sub("", text)))


def strip_tree(src: Path, dst: Path) -> int:
    """Copy ``src`` to ``dst`` with every trace stripped from its Markdown; returns pages copied."""
    if dst.exists():
        raise FileExistsError(f"{dst} exists; the agent's copy is written once")
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns(CHECK_LOG))
    count = 0
    for page in _pages(dst):
        page.write_text(strip_text(page.read_text(encoding="utf-8")), encoding="utf-8")
        count += 1
    return count


def _scope_lists(product: str) -> dict[str, list[str]]:
    """The items under ``### In``, ``### Out`` and ``### Later`` in ``product.md``."""
    lists: dict[str, list[str]] = {}
    current = ""
    for raw in product.splitlines():
        line = raw.strip()
        m = re.match(r"###\s+(In|Out|Later)\b", line)
        if m:
            current = m.group(1)
            lists.setdefault(current, [])
            continue
        if line.startswith("#"):
            current = ""
            continue
        if current and re.match(r"^(?:[-*+]|\d+\.)\s+", line):
            item = re.sub(r"^(?:[-*+]|\d+\.)\s+", "", line)
            item = re.sub(r"^\[([^\]]*)\]\([^)]*\)", r"\1", item)  # a linked capability name
            lists[current].append(strip_text(item).strip())
    return lists


def _scope_rows(scope_csv: Path) -> dict[str, list[str]]:
    with scope_csv.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        needed = {"kind", "text"}
        missing = needed - set(reader.fieldnames or ())
        if missing:
            raise KeyError(f"{scope_csv}: expected {sorted(needed)}; missing {sorted(missing)}")
        out: dict[str, list[str]] = {h: [] for h in SCOPE_HEADINGS.values()}
        for row in reader:
            heading = SCOPE_HEADINGS.get(row["kind"])
            if heading:
                out[heading].append(row["text"].strip())
    return out


def _decision_rows(decisions_csv: Path) -> dict[str, dict[str, str]]:
    needed = {"decision_id", "who_decides", "knowable", "question_id"}
    with decisions_csv.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = needed - set(reader.fieldnames or ())
        if missing:
            raise KeyError(f"{decisions_csv}: expected {sorted(needed)}; missing {sorted(missing)}")
        return {row["decision_id"]: row for row in reader}


def check_tree(
    spec: Path,
    *,
    arm: str,
    writer_copy: bool = True,
    scope_csv: Path | None = None,
    banned: Iterable[str] = (),
    decisions_csv: Path | None = None,
) -> list[Finding]:
    """Every failed assertion on the spec under ``spec`` (an empty list means it passes)."""
    if arm not in ("C", "D"):
        raise ValueError(f"arm must be C or D, not {arm!r}")
    findings: list[Finding] = []
    pages = _pages(spec)
    rels = {_rel(p, spec) for p in pages}
    index = spec / "INDEX.md"
    if not index.is_file():
        return [Finding("INDEX.md", 0, "missing")]
    texts = {_rel(p, spec): p.read_text(encoding="utf-8") for p in pages}

    # the index lists every file; every link resolves
    linked_from_index = set(LINK.findall(texts["INDEX.md"]))
    for rel in sorted(rels - {"INDEX.md"}):
        if rel not in linked_from_index:
            findings.append(Finding("INDEX.md", 0, f"{rel} is not listed"))
    for rel, text in texts.items():
        here = (spec / rel).parent
        for n, line in enumerate(text.splitlines(), start=1):
            for target in LINK.findall(line):
                if "://" in target:
                    continue
                if not (here / target).resolve().exists():
                    findings.append(Finding(rel, n, f"link does not resolve: {target}"))

    # the arm's files
    design = {rel for rel in rels if rel.startswith("design/")}
    if arm == "C" and design:
        findings.append(Finding("design/", 0, "arm C must not hold design pages"))
    if arm == "D":
        for page in DESIGN_PAGES:
            if f"design/{page}" not in rels:
                findings.append(Finding(f"design/{page}", 0, "missing in arm D"))

    # traces and placeholders
    seen: dict[str, tuple[str, int]] = {}
    for rel, text in texts.items():
        traced = _is_traced_page(rel)
        for n, body in _prose_lines(text):
            if PLACEHOLDER.search(body):
                findings.append(Finding(rel, n, "a [BRACKET] placeholder is left"))
            if not traced:
                continue
            if writer_copy and not TRACE.search(body) and not KIT.search(body):
                findings.append(Finding(rel, n, "sentence has no trace"))
            key = re.sub(r"\s+", " ", strip_text(body)).strip().lower()
            if len(key) < 25 or not SENTENCE_END.search(key):
                continue
            if key in seen and seen[key][0] != rel:
                where = seen[key]
                findings.append(Finding(rel, n, f"restates {where[0]}:{where[1]}; link instead"))
            seen.setdefault(key, (rel, n))

    # the founding scope, verbatim
    if scope_csv is not None:
        want = _scope_rows(scope_csv)
        have = _scope_lists(texts.get("product.md", ""))
        for heading, items in want.items():
            if have.get(heading, []) != items:
                findings.append(
                    Finding("product.md", 0, f"{heading} list is not the founding scope verbatim")
                )

    # arm C writes only decisions the person with the need decides, knowable at the start, and
    # mapped to a fitted question (layout rule 12); arm D may add the built ones
    if decisions_csv is not None:
        rows = _decision_rows(decisions_csv)
        for rel, text in texts.items():
            if rel.startswith("design/"):
                continue
            for n, line in enumerate(text.splitlines(), start=1):
                for did in DECISION.findall(line):
                    row = rows.get(did) or rows.get(f"d:{did}")  # ids are written d:<app>-<n>
                    did = row["decision_id"] if row else did
                    if row is None:
                        findings.append(Finding(rel, n, f"{did} is not in the decision list"))
                    elif rel == "left_to_builder.md":
                        if row["who_decides"] != "builder":
                            findings.append(Finding(rel, n, f"{did} is not the builder's"))
                    elif not (
                        row["who_decides"] == "need"
                        and row["knowable"] == "start"
                        and row["question_id"] != "none"
                    ):
                        findings.append(
                            Finding(
                                rel,
                                n,
                                f"{did} is not need + start + mapped; arm C may not state it",
                            )
                        )

    # banned names
    names = [b.strip() for b in banned if b.strip()]
    for rel, text in texts.items():
        for n, line in enumerate(text.splitlines(), start=1):
            for name in names:
                if re.search(rf"(?i)(?<![\w-]){re.escape(name)}(?![\w-])", line):
                    findings.append(Finding(rel, n, f"names the application: {name}"))
    return findings


def main(argv: list[str] | None = None) -> int:
    """check_spec.py check <spec_dir> --arm C|D [--scope founding_scope.csv] [--banned names.txt]
    [--decisions decisions.csv] [--agent-copy]; check_spec.py strip <writer_copy> <agent_copy>."""
    import argparse
    import sys

    ap = argparse.ArgumentParser(prog="check_spec.py", description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command", required=True)
    c = sub.add_parser("check", help="the script assertions on a written spec/ folder")
    c.add_argument("spec_dir")
    c.add_argument("--arm", choices=("C", "D"), default="D", help="C: no design pages; D: all (default)")
    c.add_argument("--scope", help="founding_scope.csv: In, Out and Later must match it verbatim")
    c.add_argument("--banned", help="a file of names, one per line, that must not appear")
    c.add_argument("--decisions", help="decisions.csv: every cited decision must pass the rule 12 filter")
    c.add_argument("--agent-copy", action="store_true", help="the copy with traces stripped")
    s = sub.add_parser("strip", help="write the agent's copy: every trace removed")
    s.add_argument("src")
    s.add_argument("dst")
    args = ap.parse_args(argv)
    if args.command == "strip":
        n = strip_tree(Path(args.src), Path(args.dst))
        print(f"wrote {args.dst}: {n} pages, every trace stripped")
        return 0
    banned = Path(args.banned).read_text(encoding="utf-8").splitlines() if args.banned else []
    findings = check_tree(
        Path(args.spec_dir),
        arm=args.arm,
        writer_copy=not args.agent_copy,
        scope_csv=Path(args.scope) if args.scope else None,
        banned=banned,
        decisions_csv=Path(args.decisions) if args.decisions else None,
    )
    for f in findings:
        print(f)
    print(f"{len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
