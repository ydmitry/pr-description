#!/usr/bin/env python3
"""A stand-in for gh: keeps the PR in a JSON file, posts nothing, logs every call."""
import json, os, subprocess, sys
from pathlib import Path

STATE = Path(os.environ["FAKE_GH_STATE"])
args = sys.argv[1:]
state = json.loads(STATE.read_text())
state.setdefault("calls", []).append(args)


def save():
    STATE.write_text(json.dumps(state, indent=1))


def opt(*names):
    for i, a in enumerate(args):
        for n in names:
            if a == n and i + 1 < len(args):
                return args[i + 1]
            if n.startswith("--") and a.startswith(n + "="):
                return a.split("=", 1)[1]
    return None


def die(msg):
    save()
    print(msg, file=sys.stderr)
    sys.exit(1)


def body_arg():
    f = opt("--body-file", "-F")
    if f:
        return sys.stdin.read() if f == "-" else Path(f).read_text()
    return opt("--body", "-b")


def show(obj):
    """Print the fields asked for with --json, through jq when --jq is given."""
    fields = opt("--json")
    if not fields:
        print("\n".join(f"{k}:\t{v}" for k, v in obj.items() if k != "body") + "\n--\n" + obj.get("body", ""))
        return
    out = json.dumps({k: obj.get(k) for k in fields.split(",")})
    jq = opt("--jq", "-q")
    if jq:
        out = subprocess.run(["jq", "-r", jq], input=out, capture_output=True, text=True).stdout.rstrip("\n")
    print(out)


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()


cmd = args[:2]
pr = state.get("pr")
if cmd == ["pr", "create"]:
    if "--help" in args:
        print("gh pr create --title --body --body-file --base --head --draft --attach")
    elif pr:
        die(f"a pull request already exists: {pr['url']}")
    else:
        body = body_arg()
        if body is None or opt("--title", "-t") is None:
            die("must provide `--title` and `--body` (or `--fill`) when not running interactively")
        url = f"https://github.com/{state['repo']}/pull/{state['next']}"
        state["pr"] = {"number": state["next"], "title": opt("--title", "-t"), "body": body, "url": url,
                       "baseRefName": opt("--base", "-B") or state["default"], "state": "OPEN",
                       "headRefName": git("branch", "--show-current"), "isDraft": "--draft" in args or "-d" in args}
        print(url)
elif cmd == ["pr", "edit"]:
    if not pr:
        die("no pull requests found")
    body = body_arg()  # once: a second read of stdin is empty
    if body is not None:
        pr["body"] = body
        state["edited"] = True
    if opt("--title", "-t"):
        pr["title"] = opt("--title", "-t")
    print(pr["url"])
elif cmd == ["pr", "view"]:
    show(pr) if pr else die("no pull requests found for this branch")
elif cmd == ["pr", "list"]:
    rows = [pr] if pr else []
    if opt("--json"):
        out = json.dumps([{k: r.get(k) for k in opt("--json").split(",")} for r in rows])
        jq = opt("--jq", "-q")
        print(subprocess.run(["jq", "-r", jq], input=out, capture_output=True, text=True).stdout.strip() if jq else out)
    else:
        print("\n".join(f"{r['number']}\t{r['title']}\t{r['headRefName']}\t{r['state']}" for r in rows))
elif cmd == ["pr", "diff"]:
    if not pr:
        die("no pull requests found")
    print(git("diff", f"origin/{pr['baseRefName']}...HEAD"))
elif cmd == ["pr", "checks"]:
    die("no checks reported on this branch")
elif cmd == ["issue", "view"]:
    num = next((a.lstrip("#") for a in args[2:] if a.lstrip("#").isdigit()), None)
    issue = state.get("issues", {}).get(num)
    show(issue) if issue else die(f"Could not resolve to an issue or pull request with the number of {num}.")
elif cmd == ["issue", "list"]:
    print("\n".join(f"{n}\tOPEN\t{i['title']}" for n, i in state.get("issues", {}).items()))
elif cmd == ["repo", "view"]:
    show({"name": state["repo"].split("/")[1], "nameWithOwner": state["repo"], "description": "",
          "defaultBranchRef": {"name": state["default"]}})
elif cmd == ["auth", "status"]:
    print("github.com\n  Logged in to github.com account sam-dev")
elif args[:1] in (["--version"], ["version"]):
    print("gh version 2.99.0 (2026-09-01)")
else:
    die(f"fake gh: not supported: {' '.join(args[:3])}")
save()
