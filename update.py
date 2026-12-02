"""aoc: start, solve and finish days.

Usage: aoc start  [years...] [days...]   fetch the input and create day_XX.py from day_template.py
       aoc run    [years...] [days...]   run day_XX.py (each in turn); -t/--test reads test.txt, --test=test2 reads test2.txt
       aoc fetch  [years...] [days...]   fetch answers.json from the solved puzzle pages; --force re-requests complete days
       aoc finish [years...] [days...]   aoc fetch, run check.py, then update the README badges + charts of years that passed
       aoc check  [years...] [days...]   check.py
       aoc readme [years...]             README badges + charts for those years
  --fresh (finish, readme): re-download the chosen years' stats pages instead of waiting out their 15-minute cache;
          the private leaderboard (AOC_BOARD) still waits, as AoC asks for at most one fetch per 15 minutes there.
  4-digit numbers are years, anything else is a day or range (5, 7-9) applied to every chosen year.
  No year: every year folder. No day: every unlocked day. e.g. aoc finish 2026 1, aoc finish 2026, aoc finish
Without the aoc command (pip install -e .): python update.py <command> ...
"""
import os
import shutil
import subprocess
import sys
from check import check, parse_args as check_args
from utils.api import cache_note, days_in, fetch_answers, fetch_input, input_path, personal_stats, unlocked
from utils.core import ROOT
from utils.progress import all_years, update_readme

FRESH_AGE = 60

def parse_args(args):
    years, days = [], []
    for a in args:
        if len(a) == 4 and a.isdigit():
            years.append(int(a))
        else:
            lo, _, hi = a.partition("-")
            days += range(int(lo), int(hi or lo) + 1)
    return [(y, d) for y in years or all_years() for d in days or range(1, days_in(y) + 1) if unlocked(y, d)]

def start(year, day):
    if not unlocked(year, day):
        return print(f"{year} day {day:02}: still locked")
    f = input_path(day, year)
    # older days may keep their input under other names (e.g. 2023 day 8's nodes.txt)
    if f.exists() and f.stat().st_size or any(not p.name.startswith("test") for p in f.parent.glob("*.txt")):
        print(f"{year} day {day:02}: input already there")
    else:
        fetch_input(day, year)
        print(f"{year} day {day:02}: fetched {f.relative_to(ROOT)}")
    if not (py := f.with_suffix(".py")).exists():
        shutil.copyfile(ROOT / "day_template.py", py)
        print(f"{year} day {day:02}: created {py.relative_to(ROOT)}")

def run(jobs, test=None):
    """Run each day_XX.py in turn; test names a file in its folder (e.g. "test", "test2") that readFile/readRaw read instead.

    A single day exits on a missing script or test file; several days skip those and return the worst exit code."""
    code, many = 0, len(jobs) > 1
    for year, day in jobs:
        py = input_path(day, year).with_suffix(".py")
        missing = (f"{py.relative_to(ROOT)} does not exist; aoc start {year} {day} first" if not py.exists() else
                   f"{f.relative_to(ROOT)} does not exist; paste the puzzle's example into it"
                   if test and not (f := py.with_name(f"{test}.txt")).exists() else None)
        if missing and not many:
            sys.exit(missing)
        if many:
            print(f"\n{year} day {day:02}" + (f": skipped, {missing}" if missing else ""), flush=True)
        if not missing:
            env = os.environ | {"AOC_TEST": test} if test else None
            code = max(code, subprocess.run([sys.executable, py.name], cwd=py.parent, env=env).returncode)
    return code

def fetch(jobs, force=False):
    """Fill answers.json from the solved puzzle pages, one status line per day; complete days are not re-requested."""
    for y, d in jobs:
        print(f"  {y} day {d:02}: ", end="", flush=True)
        got = []
        def fetching(_):
            got.append(1)
            print(f"fetching /{y}/day/{d}... ", end="", flush=True)
        a = fetch_answers(y, [d], force, fetching).get(f"{d:02}", [None, None])
        two = "no part 2 (last day)" if d == days_in(y) else f"part 2 = {a[1]}" if a[1] else "part 2 not solved yet"
        print(("" if got else "already saved: ") + ("not solved yet" if a[0] is None else f"part 1 = {a[0]}, {two}"))

def finish(jobs, fresh=False):
    """Fetch answers, check them, then update the README only for years whose checked days all passed."""
    years, steps = sorted({y for y, _ in jobs}), 3 + fresh
    print(f"[1/{steps}] Answers -> answers.json")
    fetch(jobs)
    print(f"\n[2/{steps}] Check")
    passed, n, bad = check(years, {d for _, d in jobs}, "  ")
    good = [y for y in years if y not in bad]
    if fresh and good:
        print(f"\n[3/{steps}] Stats pages (--fresh)")
        refresh(good)
    print(f"\n[{steps}/{steps}] README badges + charts")
    if bad:
        print(f"  skipping {', '.join(map(str, sorted(bad)))}: check failed, fix it and run aoc finish again")
    if good:
        update_readme(good)
    return passed < n

def refresh(years):
    """Re-download your stats pages unless fetched in the last FRESH_AGE seconds (the private board keeps its 15 minutes)."""
    for y in years:
        print(f"  {y}: stats page {cache_note(f'self_{y}.html', FRESH_AGE)}", flush=True)
        personal_stats(y, FRESH_AGE)

def cli():
    cmd, *rest = sys.argv[1:] or [""]
    cmd, fresh, force = cmd.lstrip("-"), "--fresh" in rest, "--force" in rest
    # --test / -t reads test.txt, --test=test2 reads test2.txt
    test = next((a.partition("=")[2] or "test" for a in rest if a in ("-t", "--test") or a.startswith("--test=")), None)
    rest = [a for a in rest if a not in ("--fresh", "--force", "-t", "--test") and not a.startswith("--test=")]
    try:
        match cmd:
            case "check":
                passed, n, _ = check(*check_args(rest))
                sys.exit(passed < n)
            case "readme":
                years = sorted({y for y, _ in parse_args(rest)})
                if fresh:
                    refresh(years)
                update_readme(years)
            case "start" | "run" | "finish" | "fetch":
                if not (jobs := parse_args(rest)):
                    sys.exit("nothing unlocked to do")
                if cmd == "finish":
                    sys.exit(finish(jobs, fresh))
                if cmd == "fetch":
                    return fetch(jobs, force)
                if cmd == "run":
                    sys.exit(run(jobs, test))
                for job in jobs:
                    start(*job)
            case _:
                sys.exit(__doc__)
    except RuntimeError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    cli()
