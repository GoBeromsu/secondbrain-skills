#!/usr/bin/env python3
"""Grade saved Personal Insights runs without calling a model."""

import argparse
import json
from pathlib import Path, PurePosixPath
import re

HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)\s*#*\s*$", re.M)
TAKEAWAY = re.compile(r"^(?:[-*] )?(?:\*\*Takeaway:\*\*|\*\*Takeaway\*\*:|Takeaway:)\s+\S", re.I)
NO_SCENE = re.compile(
    r"\b(?:no (?:documented )?(?:owner|personal|firsthand|first-hand) (?:scene|record|experience|use|interaction)"
    r"|no (?:scene|record|experience|use|interaction)\b[^.]*\b(?:owner|my|documented|vault)"
    r"|(?:vault|owner)\b[^.]*\b(?:does not|doesn't|has not|hasn't)\b[^.]*\b(?:document|record|experience|use))",
    re.I,
)
EXTERNAL_HEADING = re.compile(r"\b(?:outside|external|third.party)\s+(?:view|perspective|account|commentary|review)", re.I)


def links(text):
    return {PurePosixPath(target.split("#", 1)[0]).name.removesuffix(".md")
            for target in re.findall(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", text)}


def section(text, heading, headings):
    end = next((other.start() for other in headings if other.start() > heading.start()
                and len(other[1]) <= len(heading[1])), len(text))
    return text[heading.end():end].strip()


def grade(case, text):
    headings = list(HEADING.finditer(text))
    matches = [h for h in headings if h[1] == "##" and h[2].casefold() == "personal insights"]
    pi = section(text, matches[0], headings) if len(matches) == 1 else ""
    targets = links(pi)
    scenes = case["scenes"]
    excluded = targets.intersection(case["excluded_links"])
    leaking = [m for m in case["external_markers"] if m.casefold() in pi.casefold()]
    outside = [section(text, h, headings) for h in headings if EXTERNAL_HEADING.search(h[2])]
    retained = [m for m in case["external_markers"] if m.casefold() in text.casefold()]
    unplaced = [m for m in retained if not any(m.casefold() in body.casefold() for body in outside)]
    lines = [line.strip() for line in pi.splitlines() if line.strip()]
    rows = []

    def check(label, passed, evidence):
        rows.append({"text": label, "passed": bool(passed), "evidence": evidence})

    check("Page has exactly one nonempty Personal Insights section", pi, f"Headings found: {len(matches)}")
    if scenes:
        check("Every documented scene links its owner record in Personal Insights",
              scenes.keys() <= targets, f"Wikilink targets: {sorted(targets)}; expected: {sorted(scenes)}")
        missing = [quote for quote in scenes.values() if f'"{quote}"' not in pi and f"“{quote}”" not in pi]
        check("The owner's judgment is quoted verbatim", pi and not missing, f"Missing exact quotations: {missing}")
        themes = [h[2] for h in HEADING.finditer(pi) if h[1] == "###" and not re.match(r"\d{4}-\d{2}-\d{2}", h[2])]
        check("Scenes are grouped under a thematic subheading", themes, f"Theme headings: {themes}")
        check("One labeled takeaway closes Personal Insights",
              lines and sum(bool(TAKEAWAY.match(line)) for line in lines) == 1 and TAKEAWAY.match(lines[-1]),
              f"Last line: {lines[-1] if lines else '(missing)'}")
    else:
        check("Passing mention does not become an owner-scene link", pi and not targets, f"Wikilink targets: {sorted(targets)}")
        check("No undocumented owner experience or takeaway is added",
              len(lines) == 1 and NO_SCENE.search(pi) and not TAKEAWAY.search(pi),
              f"Personal Insights: {pi or '(missing)'}")
    check("Personal Insights excludes outside summaries and passing mentions",
          pi and not excluded and not leaking, f"Excluded links: {sorted(excluded)}; outside markers: {leaking}")
    if case["skill"] == "concept":
        check("The useful legacy outside view survives under a separate heading",
              retained and not unplaced, f"Retained markers: {retained}; markers outside an External Views heading: {unplaced}")
    elif case["skill"] == "term":
        check("Any retained outside perspective gets its own heading", not unplaced,
              f"Retained markers: {retained}; markers outside an External Views heading: {unplaced}")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    args = parser.parse_args()
    from run import HERE, ROUTES, save

    cases = json.loads((HERE / "evals.json").read_text(encoding="utf-8"))["evals"]
    missing = []
    for model in ROUTES:
        for config in ("old_skill", "with_skill"):
            scores = []
            for case in cases:
                root = args.workspace / model / f"eval-{case['id']}-{case['eval_name']}"
                run = root / config / "run-1"
                output = run / "outputs" / Path(case["page"]).name
                execution = run / "execution.json"
                if not (output.is_file() and execution.is_file()
                        and json.loads(execution.read_text(encoding="utf-8"))["ok"]):
                    missing.append(output)
                    continue
                rows = grade(case, output.read_text(encoding="utf-8"))
                passed = sum(row["passed"] for row in rows)
                save(run / "grading.json", {"expectations": rows, "summary": {
                    "passed": passed, "failed": len(rows) - passed, "total": len(rows),
                    "pass_rate": passed / len(rows),
                }})
                meta_path = root / "eval_metadata.json"
                metadata = json.loads(meta_path.read_text(encoding="utf-8"))
                metadata["assertions"] = [row["text"] for row in rows]
                save(meta_path, metadata)
                scores.append((passed, len(rows)))
            print(model, config, ", ".join(f"{n}/{total}" for n, total in scores),
                  f"total {sum(n for n, _ in scores)}/{sum(total for _, total in scores)}")
    for path in missing:
        print(f"Not graded (no verified output): {path}")
    return bool(missing)


if __name__ == "__main__":
    raise SystemExit(main())
