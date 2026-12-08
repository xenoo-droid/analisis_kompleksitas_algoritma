# Word Search Backtracking: Iterative vs Recursive

Final project for the *Algorithm Complexity Analysis* course (Analisis Kompleksitas Algoritma), odd semester 2026/2027.

This project solves word search puzzles with **backtracking**, implemented twice: once **recursively** (on Python's call stack) and once **iteratively** (with a hand-managed stack). Both versions explore the search tree in the same order and always return the same path, so any difference in speed comes from how the stack is stored, not from what is searched. The app times both versions on grids of growing size, prints the results as tables in the terminal, and fits a complexity model to the measurements to check the class predicted by theory.

![Solving the sample puzzle](docs/search.png)

## The problem

Given an `n × n` grid of letters and a word, find a sequence of cells that spells the word, where

- each next letter is in a neighbouring cell (up, right, down or left), and
- no cell is used twice in the same word.

Backtracking builds the path one letter at a time. When it reaches a dead end, it undoes the last step (rollback) and tries the next direction.

## The two algorithms

Both versions scan the grid row by row. Every cell holding the first letter of the word starts a depth-first search, and neighbours are always tried in the same order: up, right, down, left.

**Recursive.** Each call handles one letter. The partial path lives on Python's call stack.

```
SEARCH-RECURSIVE(grid, word)
    for each cell (r, c), row by row
        if grid[r][c] = word[0]
            mark (r, c), path ← [(r, c)]
            if BACKTRACK(r, c, 0) then return path
            unmark (r, c), path ← []
    return not found

BACKTRACK(r, c, k)                        // (r, c) already matches word[k]
    if k = L − 1 then return true
    for each direction in up, right, down, left
        (nr, nc) ← neighbour of (r, c) in that direction
        if (nr, nc) is inside the grid, unmarked, and grid[nr][nc] = word[k + 1]
            mark (nr, nc), append it to path              // choose
            if BACKTRACK(nr, nc, k + 1) then return true  // explore
            unmark (nr, nc), remove it from path          // rollback
    return false
```

**Iterative.** The same search with the call stack replaced by a list. Each frame stores a cell and `d`, the index of the next direction to try (0 = up, 1 = right, 2 = down, 3 = left), which is the information a recursive call keeps in its `for` loop.

```
SEARCH-ITERATIVE(grid, word)
    for each cell (r, c), row by row
        if grid[r][c] ≠ word[0] then skip it
        stack ← [(r, c, d = 0)], mark (r, c)
        while stack is not empty
            if size of stack = L then return the cells in stack
            (fr, fc, d) ← top frame
            if d = 4
                unmark (fr, fc), pop the top frame                 // rollback
            else
                top frame's d ← d + 1
                (nr, nc) ← neighbour of (fr, fc) in direction d
                if (nr, nc) is inside the grid, unmarked, and grid[nr][nc] = word[size of stack]
                    mark (nr, nc), push (nr, nc, 0)                // choose + explore
    return not found
```

| | `search_recursive` | `search_iterative` |
|---|---|---|
| Partial path lives in | the call stack, one frame per letter | a list of `[row, col, next_direction]` frames |
| Choose | `visited.add`, `path.append` | `visited.add`, `stack.append` |
| Explore | recursive call `backtrack(nr, nc, k + 1)` | the loop continues from the new top frame |
| Rollback | `visited.remove`, `path.pop` after the call returns | `visited.remove`, `stack.pop` once all 4 directions are tried |

Both are in [`word_search.py`](word_search.py), about 30 lines each.

### Worked example

Searching for `STAR` in this grid:

```
    0 1 2
0   S T A
1   T A E
2   O R P
```

| Step | Path so far | What happens |
|---|---|---|
| 1 | S(0,0) | (0,0) holds `S`, so a search starts there |
| 2 | S T | up is outside the grid; right is `T`: choose it |
| 3 | S T A(0,2) | up is outside; right is `A`: choose it |
| 4 | S T | (0,2) has no `R` next to it (up and right are outside, down is `E`, left is already used): **rollback** |
| 5 | S T A(1,1) | back at `T`, the next direction is down, which is also `A`: choose it |
| 6 | S T A R | up is already used, right is `E`, down is `R`: the word is complete |

Both versions return the path (0,0) → (0,1) → (1,1) → (2,1). In the recursive version, step 4 is a call that returns `false`; in the iterative version, it is a frame whose `d` reached 4 being popped.

## Complexity

`n` is the grid side (so `n²` cells) and `L` is the word length.

| Scenario | How the test case is built | Time |
|---|---|---|
| Best | the word starts at cell (0, 0), the first cell scanned | O(L) |
| Average | random letters, and the word is guaranteed absent | O(n²) |
| Worst | a grid of only `A`s and the word `AA…AB`: every cell runs a full DFS | O(n² · 3^L) |

**Where these come from:**

- **Worst case.** Every one of the n² cells can start a search. From the start cell the search can branch in up to 4 directions. From every later cell it can branch in at most 3, because the cell it came from is already on the path. So the search tree from one cell has at most 1 + 4 + 4·3 + … + 4·3^(L−2) nodes, which is O(3^L), and each node does a constant amount of work (4 neighbour checks). Over all cells that gives O(n² · 3^L). In the `AA…AB` grid every branch matches until the last letter, so the search gets close to this bound.
- **Best case.** The first cell scanned starts the word, and the search follows it to the end: L steps, O(L), independent of n.
- **Average case.** Every cell is checked, but with random letters a cell matches the first letter only 1 time in 25, and a branch rarely survives more than a step or two. The work per cell is a small constant, so the scan is O(n²).

Space is O(L) for both: the recursion depth, or the explicit stack size, is at most `L`, and the visited set never holds more than `L` cells.

## How the running time is measured

- For each size n, one grid and word are generated from a fixed random seed (42, change it with `--seed`). Both algorithms run on that same grid and word, so they are compared on identical input.
- Each algorithm runs `--repeat` times (3 by default) and the **fastest** run is kept. Slower runs are slowed down by other programs on the machine, not by the algorithm, so the minimum is the least noisy estimate. This follows the advice in the documentation of Python's `timeit` module.
- Python's garbage collector is switched off during each measurement, so its pauses do not land in the timings. Generating the grid is not timed.
- Times are wall-clock times from `time.perf_counter()`, in milliseconds.

With `L` fixed, the theory says the time grows like `n^k`, with `k = 0` in the best case and `k = 2` in the other two. The benchmark checks this in two ways:

- It fits `t = c · n^k` by least squares, with `k` taken from the theory, and reports R².
- It estimates `k` directly from the slope of `log t` against `log n`. Size n = 1 is left out of the slope because at that size the fixed overhead dominates.

## Results

All three scenarios were run with the default settings (L = 5, fastest of 3 runs) on a Windows laptop. Your numbers will differ.

| Scenario | Sizes n | Empirical k (iterative / recursive) | Recursive faster on | Median speed-up of recursive |
|---|---|---|---|---|
| Best | 1, 100, …, 1000 | −0.08 / −0.02 | 8 of 11 sizes | ×1.18 |
| Average | 1, 100, …, 1000 | 1.96 / 1.98 | 9 of 11 sizes | ×1.18 |
| Worst | 1, 10, …, 100 | 1.94 / 1.88 | 10 of 11 sizes | ×1.47 |

![Worst-case running time](docs/worst-case.png)

![Benchmark output in the terminal](docs/bench-worst.png)

- **Both versions are in the same class.** The empirical exponent is about 2 in the average and worst cases, and about 0 in the best case, which matches the theory.
- **In CPython, the recursive version is faster:** by a median of about 1.2× in the average case and 1.5× in the worst case. (In the best case both finish within a few microseconds, so the difference there is mostly noise.) The recursive version only makes a function call when a neighbour matches; a neighbour that fails costs one pass of a tight `for` loop. The iterative version pays a full `while` iteration (stack lookup, frame unpacking, counter update) for *every* direction it tries, whether it matches or not. That per-direction cost outweighs the cost of the function calls.
- **The trade-off is depth.** The recursive version can only go as deep as Python's recursion limit (1000 by default), so it would fail on a word longer than about 1000 letters. The iterative version has no such limit. The app caps `L` at 20, where this never comes up.

## Usage

Requires Python 3.9+.

```bash
pip install -r requirements.txt
python main.py                 # interactive menu
```

The interactive menu covers the five required features: a main menu, a choice of iterative, recursive or both, the input sizes, a results table, and a chart. Every feature is also available as a command (see [Demo](#demo)).

### Entering the input size by hand

Choose `2` in the menu and answer the prompts. The value in parentheses is the default: press Enter to accept it, or type your own value.

```
Choose [1/2/0] (1): 2

Algorithm [iterative/recursive/both] (both): both
Scenario [best/average/worst] (average): worst
Sizes n (n × n grid), e.g. 1,10-100:10 (1,10-100:10): 10,20,30,40
Word length L (5): 4
Repetitions per size (3): 3
```

| Prompt | What it sets | Accepts |
|---|---|---|
| Algorithm | which version(s) to time | `iterative`, `recursive`, `both` |
| Scenario | how the test grids are built | `best`, `average`, `worst` |
| Sizes n | the grid sides to test, one run per size | see the size syntax below |
| Word length L | letters in the searched word | 1 to 20 |
| Repetitions per size | runs per size; the fastest is kept | 1 to 100 |

On the command line the same values are `--algo`, `--scenario`, `--sizes`, `--length` and `--repeat`.

### Size syntax

| You type | Sizes tested |
|---|---|
| `50` | 50 (one 50 × 50 grid) |
| `10,20,50` | 10, 20, 50 |
| `10-100:10` | 10, 20, 30, …, 100 (`start-end:step`) |
| `10-20` | 10, 11, 12, …, 20 (no step means every size) |
| `1,10-100:10` | 1, 10, 20, …, 100 (lists and ranges can be mixed) |
| `100, 10, 10` | 10, 100 (spaces are ignored, sizes are sorted and duplicates dropped) |

Sizes must be whole numbers of at least 1, and a range must go from small to large. A wrong answer is not fatal: the app explains the problem and asks again.

```
Sizes n (n × n grid), e.g. 1,10-100:10 (1,10-100:10): 0
  sizes must be whole numbers >= 1
Sizes n (n × n grid), e.g. 1,10-100:10 (1,10-100:10): 10-x
  cannot read '10-x', use e.g. 1,10-100:10
Sizes n (n × n grid), e.g. 1,10-100:10 (1,10-100:10): 10-50:10
```

### How large can n be?

Running time depends heavily on the scenario. The times below are for the default sizes (L = 5, 3 runs per size, both algorithms) on the laptop used for the [Results](#results).

| Scenario | Default sizes | Time for the default run | Rule of thumb |
|---|---|---|---|
| Best | 1, 100, …, 1000 | a few seconds, mostly building the grids | the search does not depend on n, but building an n × n grid does, so very large n still takes a while |
| Average | 1, 100, …, 1000 | a few seconds | time grows with n²: doubling n takes about 4× as long |
| Worst | 1, 10, …, 100 | about 20 seconds | time grows with n² and 3^L: keep n ≤ 100 at L = 5; each extra letter makes it about 3× slower |

If a run takes too long, press Ctrl+C to stop it.

### Demo

**1. Quick check (a few seconds).** A small worst-case run, enough to see every part of the output:

```bash
python main.py bench --scenario worst --sizes 10,20,30,40 --length 4 --no-show
```

Example output from a test run (your times will differ):

```
Running time: worst case, L = 4, fastest of 3 run(s)
╭────┬────────────────┬────────────────┬─────────────────╮
│  n │ Iterative (ms) │ Recursive (ms) │ Faster          │
├────┼────────────────┼────────────────┼─────────────────┤
│ 10 │         1.9312 │         1.2453 │ recursive ×1.55 │
│ 20 │         8.0903 │         5.3361 │ recursive ×1.52 │
│ 30 │        19.5343 │        12.9005 │ recursive ×1.51 │
│ 40 │        34.5040 │        24.9686 │ recursive ×1.38 │
╰────┴────────────────┴────────────────┴─────────────────╯
Recursive was faster on 4 of 4 sizes; median: recursive ×1.52 faster.
Complexity class from the data
╭───────────┬───────────┬─────────────┬──────────────┬────────╮
│ Algorithm │ Theory    │ Empirical k │ Fitted model │     R² │
├───────────┼───────────┼─────────────┼──────────────┼────────┤
│ Iterative │ O(n²·3^L) │        2.09 │ 0.0215·n² ms │ 0.9994 │
│ Recursive │ O(n²·3^L) │        2.16 │ 0.0152·n² ms │ 0.9949 │
╰───────────┴───────────┴─────────────┴──────────────┴────────╯
k = slope of log t vs log n (n > 1). With L fixed, theory
O(n²·3^L) predicts k ≈ 2.
╭─ Saved ──────────────────────────────╮
│ results/worst_L4_20261208-155454.csv │
│ results/worst_L4_20261208-155454.png │
╰──────────────────────────────────────╯
```

**2. The runs behind the [Results](#results).** One command per scenario, with the default sizes:

```bash
python main.py bench --scenario best
python main.py bench --scenario average
python main.py bench --scenario worst
```

**3. Your own sizes.** Examples of custom ranges:

```bash
python main.py bench --scenario average --sizes 1,50-500:50 --repeat 5
python main.py bench --scenario best --sizes 1000,1500,2000
python main.py bench --algo recursive --scenario worst --sizes 5-25:5 --length 6
```

**4. Solving the sample puzzle.** Menu option `1`, or:

```bash
python main.py search RECURSIVE
python main.py search STACK --algo iterative
```

Each benchmark run saves a CSV of the timings and a PNG of the chart to `results/`. Add `--no-show` to skip opening the chart window, and see `python main.py bench --help` for every option.

## Limitations

- The `search` command and menu option 1 only work on the built-in 10 × 10 sample puzzle. There is no option to load your own puzzle. Benchmarks use generated grids.
- Words may turn but only move up, down, left or right, with no diagonals. This is a different variant from the classic newspaper puzzle, where words run in a straight line in 8 directions.
- The search stops at the first path it finds. It does not list every occurrence of the word.
- Only the letters A–Z are accepted, and the benchmark caps the word length at 20.
- Timings depend on the machine and on what else is running. The comparison between the two versions holds on one machine, but the absolute numbers do not carry over to another.

## Project structure

```
word_search.py        the two backtracking solvers
benchmark.py          test-case scenarios, timing, complexity fit, CSV and chart export
main.py               terminal app: interactive menu (rich) and CLI (argparse)
test_word_search.py   both solvers agree and return valid paths (3,000 random grids)
test_benchmark.py     size parsing, scenario guarantees, fit accuracy
docs/                 images used in this README
```

## Tests

```bash
python -m pytest        # or: python test_word_search.py && python test_benchmark.py
```
