"""aoc: start, solve and finish days.

Usage: aoc start  [years...] [days...]   fetch the input and create day_XX.py from day_template.py
       aoc run    [years...] [days...]   run day_XX.py (each in turn); -t/--test reads test.txt, --test=test2 reads test2.txt
       aoc finish [years...] [days...]   fetch answers.json from the solved puzzle pages, update the README, run check.py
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
from utils.api import days_in, fetch_answers, fetch_input, input_path, personal_stats, unlocked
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

def finish(jobs):
    years = sorted({y for y, _ in jobs})
    for y in years:
        ds = [d for yy, d in jobs if yy == y]
        ans = fetch_answers(y, ds)
        for d in ds:
            print(f"{y} day {d:02}: answers {ans.get(f'{d:02}', [None, None])}")
    print("\nREADME badges + charts")
    update_readme(years)
    print()
    passed, n = check(years, {d for _, d in jobs})
    return passed < n

def refresh(years):
    """Re-download your stats pages unless fetched in the last FRESH_AGE seconds (the private board keeps its 15 minutes)."""
    for y in years:
        personal_stats(y, FRESH_AGE)

def cli():
    cmd, *rest = sys.argv[1:] or [""]
    cmd, fresh = cmd.lstrip("-"), "--fresh" in rest
    # --test / -t reads test.txt, --test=test2 reads test2.txt
    test = next((a.partition("=")[2] or "test" for a in rest if a in ("-t", "--test") or a.startswith("--test=")), None)
    rest = [a for a in rest if a not in ("--fresh", "-t", "--test") and not a.startswith("--test=")]
    try:
        match cmd:
            case "check":
                passed, n = check(*check_args(rest))
                sys.exit(passed < n)
            case "readme":
                years = sorted({y for y, _ in parse_args(rest)})
                if fresh:
                    refresh(years)
                update_readme(years)
            case "start" | "run" | "finish":
                if not (jobs := parse_args(rest)):
                    sys.exit("nothing unlocked to do")
                if cmd == "finish":
                    if fresh:
                        refresh({y for y, _ in jobs})
                    sys.exit(finish(jobs))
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
