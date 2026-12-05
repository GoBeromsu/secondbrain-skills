#!/usr/bin/env python3
"""Run the Personal Insights fixture tasks in independent Hermes sessions."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROUTES = {"sol": ("openai-codex", "gpt-6.2-sol"), "opus": ("anthropic", "claude-opus-5-5")}
POLICY = """# Fixture vault policy

`Knowledge/` is the wiki. Its Term, Concept and product Entity folders are
`Knowledge/Terms/`, `Knowledge/Concepts/` and `Knowledge/Products/`.
`Sources/` holds third-party clips and references. `Projects/` and `Journal/`
are the owner's work area. Use the skill's bundled page template. These
synthetic records are the entire evidence set; use local files, not the web
or Obsidian. The request concerns the wiki page, not any work note.
"""


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def snapshot(path):
    return {p.relative_to(path).as_posix(): p.read_bytes() for p in path.rglob("*") if p.is_file()}


def inputs(case):
    policy = POLICY + ("\n" + case["policy"] + "\n" if case.get("policy") else "")
    return {"Guideline.md": policy, **case["files"]}


def evaluate(case, skills, model_route, run, collect_only):
    provider, model = ROUTES[model_route]
    entry = skills / case["skill"] / "SKILL.md"
    if collect_only:
        return collect(case, entry, model, run)
    run.mkdir(parents=True)
    vault = run / "vault"
    for name, text in inputs(case).items():
        path = vault / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    for folder in ("Terms", "Concepts", "Products"):
        (vault / "Knowledge" / folder).mkdir(parents=True, exist_ok=True)
    prompt = f"""{case['prompt']}

This is a disposable synthetic vault at {vault}. Read its Guideline.md and
follow the source skill at {entry} and applicable siblings/templates in
that same tree. That tree is read-only; use it instead of installed skills.
Use only the available file tools. Only the requested page, {case['page']},
may be written. Finish by reading back the file you wrote.
"""
    try:
        response = subprocess.run(
            ["hermes", "chat", "--oneshot", "--format", "stream-json", "--ignore-rules",
             "-t", "file", "--provider", provider, "-m", model, "--reasoning", "medium",
             "--in", str(vault), "--query-file", "-"],
            input=prompt, capture_output=True, text=True, check=False, timeout=150,
        )
    except subprocess.TimeoutExpired as exc:
        (run / "stream.jsonl").write_bytes(exc.stdout or b"")
        return f"{run.relative_to(run.parents[3])}: timed out"
    (run / "stream.jsonl").write_text(response.stdout, encoding="utf-8")
    (run / "stderr.log").write_text(response.stderr, encoding="utf-8")
    save(run / "process.json", {"exit_code": response.returncode})
    return collect(case, entry, model, run)


def successful_read(event):
    if event["type"] != "tool_result" or event["name"] != "read_file" or event.get("is_error"):
        return False
    # The gateway can truncate large read payloads inside otherwise valid JSONL events.
    output = event.get("output", "")
    try:
        payload = json.loads(output)
        return bool(payload.get("content")) and not payload.get("not_found")
    except json.JSONDecodeError:
        return output.startswith('{"content":')


def collect(case, entry, model, run):
    stream = run / "stream.jsonl"
    if not stream.is_file():
        return f"{run}: no transcript"
    vault = run / "vault"
    before = {name: text.encode("utf-8") for name, text in inputs(case).items()}
    events = [json.loads(line) for line in stream.read_text(encoding="utf-8").splitlines()
              if line.startswith('{"type":')]
    result = next((event for event in reversed(events) if event["type"] == "result"), {})
    reported = next((event.get("model") for event in events if event["type"] == "system"), None)
    successful = {event["tool_call_id"] for event in events if successful_read(event)}
    tool_calls = [event for event in events if event["type"] == "tool_use"]
    entry_read = any(event["name"] == "read_file" and event["input"].get("path") == str(entry)
                     and event["tool_call_id"] in successful for event in tool_calls)
    target = vault / case["page"]
    read_back = False
    for event in tool_calls:
        if vault / event["input"].get("path", "") != target:
            continue
        if event["name"] in ("write_file", "patch"):
            read_back = False
        if event["name"] == "read_file" and event["tool_call_id"] in successful:
            read_back = True
    after = snapshot(vault)
    changed = {name for name in before.keys() | after.keys() if before.get(name) != after.get(name)}
    process = run / "process.json"
    exit_code = json.loads(process.read_text(encoding="utf-8"))["exit_code"] if process.exists() else None
    ok = (exit_code in (None, 0) and result.get("exit_code") == 0 and reported == model
          and entry_read and read_back and changed == {case["page"]} and after.get(case["page"]))
    save(run / "execution.json", {"model": reported, "model_expected": model,
         "session_id": result.get("session_id"), "entry_read": entry_read, "read_back": read_back,
         "changed": sorted(changed), "error": result.get("error"), "ok": bool(ok)})
    if not ok:
        return f"{run}: no verified output; see execution.json and stream.jsonl"
    duration = result["duration_ms"]
    save(run / "timing.json", {"duration_ms": duration, "total_duration_seconds": duration / 1000,
                               "total_tokens": result["tokens"]["total"]})
    output = run / "outputs"
    output.mkdir(exist_ok=True)
    shutil.copyfile(vault / case["page"], output / Path(case["page"]).name)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--old-skills", required=True, type=Path)
    parser.add_argument("--new-skills", default=HERE.parents[1] / "plugin" / "skills", type=Path)
    parser.add_argument("--collect-only", action="store_true", help="Verify and collect retained runs")
    parser.add_argument("--case", type=int, help="Run only this case on both models and skill versions")
    parser.add_argument("workspace", type=Path, help="Iteration directory")
    args = parser.parse_args()
    cases = [case for case in json.loads((HERE / "evals.json").read_text(encoding="utf-8"))["evals"]
             if args.case is None or case["id"] == args.case]
    if not cases:
        parser.error("Unknown case ID")
    configs = {"with_skill": args.new_skills.resolve(), "old_skill": args.old_skills.resolve()}
    for skills in configs.values():
        for case in cases:
            if not (skills / case["skill"] / "SKILL.md").is_file():
                parser.error(f"Missing {case['skill']} in {skills}")
    workspace = args.workspace.resolve()
    workspace.mkdir(parents=True, exist_ok=args.collect_only or args.case is not None)
    jobs = []
    for model in ROUTES:
        for case in cases:
            directory = workspace / model / f"eval-{case['id']}-{case['eval_name']}"
            if not args.collect_only:
                directory.mkdir(parents=True)
                save(directory / "eval_metadata.json", {"eval_id": case["id"],
                     "eval_name": case["eval_name"], "prompt": case["prompt"], "assertions": []})
            for config, skills in configs.items():
                jobs.append((case, skills, model, directory / config / "run-1", args.collect_only))
    with ThreadPoolExecutor(max_workers=len(jobs)) as pool:
        failures = [failure for failure in pool.map(lambda job: evaluate(*job), jobs) if failure]
    for failure in failures:
        print(failure)
    print(f"Verified {len(jobs) - len(failures)}/{len(jobs)} model outputs")
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())
