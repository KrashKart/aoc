# Advent of Code
My solutions for [Advent of Code](https://adventofcode.com), created by the wonderful [Eric Wastl](https://was.tl/).

# Progress by Year
<!-- progress -->
![2025: 24/24 stars](badges/2025.svg)  
![2024: 50/50 stars](badges/2024.svg)  
![2023: 50/50 stars](badges/2023.svg)  
<!-- /progress -->

# Completion Times by Year
<!-- times -->
![2025 Part 1 and 2 completion times](badges/times_2025.png)
![2024 Part 1 and 2 completion times](badges/times_2024.png)
![2023 Part 1 and 2 completion times](badges/times_2023.png)
<!-- /times -->

# Workflow
One-time setup:
```
pip install -e .[dev]
# then create .env in the repo root containing:
AOC_SESSION=<session cookie from adventofcode.com>
AOC_USER_AGENT=<repo url> by <contact email>
AOC_BOARD=<private leaderboard id>  # optional
```

Each day, in order (commands take optional `[years] [days]`, e.g. `aoc finish 2026 3 7-9`; default is the newest unlocked puzzle):

| Step | Command | Does |
| --- | --- | --- |
| 1. Unlock | `aoc start` | Fetch the input, create `day_XX.py` from the template |
| 2. Example | `aoc run -t` | Run on the example pasted into `test.txt` (`--test=test2` for `test2.txt`); compare with the puzzle's answer |
| 3. Solve | `aoc run` | Run on the real input; submit on the site, then repeat 2–3 for part 2 |
| 4. Finish | `aoc finish --fresh` | Save answers to `answers.json`, redraw badges + charts, check the day |
| 5. Redraw (optional) | `aoc readme` | Run 15 min later if using `AOC_BOARD`, which AoC limits to one fetch per 15 min |
| Any time | `aoc check` | Re-run all solutions against `answers.json` |
| Any time | `ruff check --fix .` | Remove unused imports and sort imports |

# Ruff
Settings are in `pyproject.toml`; `.` is the whole repo, or name files instead.
- `ruff check --diff .`: preview the changes without touching any files
- `ruff check --statistics .`: count what would be fixed, by rule
- `ruff check --fix .`: apply the fixes
- `ruff check --fix --show-fixes .`: apply them and list what changed in each file
- `ruff check .`: confirm nothing is left (exit code 0, "All checks passed!")
- `aoc check`: confirm every solution still gives its accepted answers
