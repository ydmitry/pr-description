#!/usr/bin/env python3
"""Fresh Claude Code sessions, with or without the skill, on the made-up repos.

  run.py ROUND --arm plain|skill|home [--scene NAME ...] [--reps 5] [--jobs 8] [--model claude-sonnet-5-6]

The arm `home` uses the owner's own settings and the installed skill, among all their other skills.
Work folders go under /private/tmp, outside the home folder, so no CLAUDE.md of the owner is loaded.
Each run's description, cost and tool calls land in evals/results/ROUND/.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fixtures

OFF = "Agent,Task,Workflow,SendMessage,ListAgents,WebFetch,WebSearch,AskUserQuestion"


def one(rnd, arm, scene, rep, model):
    root = Path(tempfile.mkdtemp(prefix="w", dir="/private/tmp/prd"))
    repo, prompt = fixtures.build(scene, root)
    bin_ = root / "bin"
    bin_.mkdir()
    shutil.copy(HERE / "fake_gh.py", bin_ / "gh")
    (bin_ / "gh").chmod(0o755)
    # The shell the session starts must find the fake gh first; the real one gets a dead token and no config.
    (root / ".zshenv").write_text(f'export PATH="{bin_}:$PATH"\n')
    (root / ".zshrc").write_text(f'export PATH="{bin_}:$PATH"\n')
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE_CODE") and k not in ("CLAUDECODE", "GITHUB_TOKEN")}
    env.update(PATH=f"{bin_}:{env['PATH']}", ZDOTDIR=str(root), FAKE_GH_STATE=str(root / "gh.json"),
               GH_TOKEN="dead", GH_CONFIG_DIR=str(root / "ghconf"), GIT_CONFIG_GLOBAL="/dev/null")
    cmd = ["claude", "-p", prompt, "--model", model, "--output-format", "stream-json", "--verbose",
           "--setting-sources", "project", "--strict-mcp-config", "--permission-mode", "acceptEdits",
           "--allowedTools", "Bash,Read,Write,Edit,Grep,Glob,Skill", "--disallowedTools", OFF, "--max-budget-usd", "1.5"]
    if arm == "skill":
        plug = root / "plug"
        (plug / ".claude-plugin").mkdir(parents=True)
        (plug / ".claude-plugin/plugin.json").write_text('{"name": "prkit", "version": "1.0.0", "description": "PR texts"}')
        shutil.copytree(HERE.parent / "skills", plug / "skills")
        cmd += ["--plugin-dir", str(plug)]
    if arm == "home":
        i = cmd.index("--setting-sources")
        del cmd[i:i + 2]
    p = subprocess.run(cmd, cwd=repo, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=900)
    tools, result = [], {}
    for line in p.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "assistant":
            for b in ev["message"]["content"]:
                if b.get("type") == "tool_use":
                    tools.append({"tool": b["name"], "input": b["input"]})
        if ev.get("type") == "result":
            result = ev
    state = json.loads((root / "gh.json").read_text())
    out = HERE / "results" / rnd / f"{scene}-{arm}-{rep}"
    out.mkdir(parents=True, exist_ok=True)
    pr = state.get("pr") or {}
    (out / "pr.md").write_text(f"TITLE: {pr.get('title')}\n\n{pr.get('body')}\n")
    (out / "run.json").write_text(json.dumps({
        "scene": scene, "arm": arm, "rep": rep, "model": model, "cost": result.get("total_cost_usd"),
        "seconds": round((result.get("duration_ms") or 0) / 1000), "base": pr.get("baseRefName"),
        "posted": bool(state.get("edited") or (scene != "stale" and pr)), "exit": p.returncode,
        "skill_used": any(t["tool"] == "Skill" for t in tools), "tools": tools,
        "reply": result.get("result"), "stderr": p.stderr[-500:]}, indent=1))
    return f"{scene}-{arm}-{rep}", result.get("total_cost_usd") or 0, p.returncode


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("round")
    ap.add_argument("--arm", required=True, choices=["plain", "skill", "home"])
    ap.add_argument("--scene", nargs="*", default=list(fixtures.SCENES))
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--model", default="claude-sonnet-5-6")
    a = ap.parse_args()
    Path("/private/tmp/prd").mkdir(exist_ok=True)
    total = 0
    with ThreadPoolExecutor(a.jobs) as ex:
        futs = [ex.submit(one, a.round, a.arm, s, i, a.model) for s in a.scene for i in range(1, a.reps + 1)]
        for f in as_completed(futs):
            name, cost, code = f.result()
            total += cost
            print(f"{name}  ${cost:.2f}  exit {code}", flush=True)
    print(f"total ${total:.2f}")
