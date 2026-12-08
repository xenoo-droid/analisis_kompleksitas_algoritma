<div align="center">

# 🔎 Word Search Backtracking

### Iterative vs Recursive Backtracking for Word Search Puzzles

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-4D4D4D?logo=windowsterminal&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-Backtracking-orange)
![Comparison](https://img.shields.io/badge/Compared-Iterative%20vs%20Recursive-blueviolet)
![Libraries](https://img.shields.io/badge/Libraries-rich%20%7C%20numpy%20%7C%20matplotlib-blue)
![Tests](https://img.shields.io/badge/Tests-3%2C000%20random%20grids-brightgreen)

A terminal app that finds hidden words in a letter grid with backtracking, implemented twice.<br>
It times both versions on growing grids and checks their complexity class against the measurements.

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🌟 Highlights](#-highlights)
- [🧰 Tech Stack](#-tech-stack)
- [✨ Features](#-features)
- [📁 Project Structure](#-project-structure)
- [🚀 Getting Started](#-getting-started)
- [🧭 Menu Overview](#-menu-overview)
- [📝 Manual Input Guide](#-manual-input-guide)
- [🧠 Algorithms](#-algorithms)
- [📈 Complexity Analysis](#-complexity-analysis)
- [🔬 Measurement Method](#-measurement-method)
- [📊 Results](#-results)
- [🧪 Example Run](#-example-run)
- [🚧 Limitations](#-limitations)
- [✅ Tests](#-tests)
- [📦 Raw Data](#-raw-data)
- [📚 References](#-references)

---

## 📖 Overview

This is the final project (Tugas Besar) for the **Algorithm Complexity Analysis** course (Analisis Kompleksitas Algoritma) at Telkom University Surabaya, odd semester 2026/2027. The brief:

- 🔁 Solve one problem with both an **iterative** and a **recursive** algorithm.
- 🖥️ Wrap them in a simple **terminal app**.
- 📈 Determine the **complexity class** of both and measure their **running time** over a range of input sizes.
- 📊 Compare the two with **tables and charts**.

Our topic: *Implementasi Algoritma Backtracking untuk Penyelesaian Puzzle Word Search (Analisis Perbandingan Iteratif dan Rekursif)*.

![Solving the sample puzzle](docs/search.png)

---

## 🌟 Highlights

- 🔁 **Same search, two stacks.** Both versions explore the cells in exactly the same order and always return the same path. The only difference is where the partial path lives: Python's call stack or a hand-managed list.
- 🧱 **An explicit stack that mirrors recursion.** Each frame stores `[row, col, next_direction]`, the same state a recursive call keeps in its `for` loop.
- 🎯 **Three controlled scenarios.** Best, average and worst cases are built on purpose, so each complexity bound can be checked separately.
- 📐 **Complexity class from the data.** The app fits `t = c · n^k` by least squares and estimates `k` from the log-log slope. In the worst case it measures `k` ≈ 1.9 on our laptop, against 2 in theory.
- 🎨 **Readable terminal output.** Coloured tables, a progress bar, and the found path highlighted in the puzzle grid.
- 🔂 **Reproducible runs.** Every menu action is also a command with a fixed random seed.
- 💾 **Exports.** Each benchmark run saves its timings as CSV and its chart as PNG.
- ✅ **Cross-checked.** The two versions were compared on 3,000 random grids: always the same, always valid paths.

---

## 🧰 Tech Stack

| Category | Details |
|---|---|
| 🐍 Language | Python 3.9+ |
| 🧠 Algorithm | Backtracking (depth-first search with rollback) |
| 🧱 Data structures | Explicit stack (list of frames), set of visited cells |
| 🎨 Terminal UI | [rich](https://github.com/Textualize/rich) |
| 📈 Charts | matplotlib |
| 📐 Curve fitting | numpy |
| 💻 Interface | Interactive menu + command line (argparse) |
| 🗃️ Version control | Git & GitHub |
| 📝 Documentation | Markdown, Mermaid diagrams |

---

## ✨ Features

The five features required by the assignment:

| | Required feature | How the app does it |
|:---:|---|---|
| 🏠 | Main interface | An interactive menu, `python main.py` |
| 🔀 | Choose iterative or recursive | `iterative`, `recursive` or `both` |
| 📏 | User sets the input size | Any list or range of grid sizes, e.g. `1,10-100:10` |
| 📋 | Running-time comparison table | One row per size, with the faster version and its speed-up |
| 📈 | Running-time chart | Measured lines plus fitted curves, shown in a window and saved as PNG |

Extras:

- 🧮 A **complexity table** with the theoretical class, the empirical exponent `k`, the fitted model and R².
- 🔍 A **sample 10 × 10 puzzle** with five hidden words, solved by either version with the path highlighted.
- 💾 **CSV and PNG** of every run in `results/`.
- ⌨️ A **command-line mode** for every feature, for runs that can be repeated exactly.

---

## 📁 Project Structure

```
analisis_kompleksitas_algoritma/
├── 📄 README.md
├── 📄 requirements.txt
├── 🐍 word_search.py        # search_recursive and search_iterative
├── 🐍 benchmark.py          # scenarios, timing, complexity fit, CSV and chart export
├── 🐍 main.py               # terminal app: interactive menu (rich) and CLI (argparse)
├── 🧪 test_word_search.py   # both solvers agree and return valid paths
├── 🧪 test_benchmark.py     # size parsing, scenario guarantees, fit accuracy
├── 📂 docs/                 # images used in this README
└── 📂 results/              # CSV + PNG of each benchmark run (created on the first run, not in git)
```

---

## 🚀 Getting Started

**Requirements**

- 🐍 Python 3.9 or newer.
- 📦 `rich`, `numpy` and `matplotlib` (installed from `requirements.txt`).

**Run**

```bash
git clone https://github.com/xenoo-droid/analisis_kompleksitas_algoritma.git
cd analisis_kompleksitas_algoritma
pip install -r requirements.txt
python main.py
```

> [!NOTE]
> On Windows, if `python` is not recognised, use `py` instead: `py -m pip install -r requirements.txt`, then `py main.py`.

> [!TIP]
> A benchmark opens its chart in a window. Close the window to get back to the menu. On the command line, add `--no-show` to only save the PNG.

---

## 🧭 Menu Overview

```
╭──────────────────────────╮
│ Word Search Backtracking │
│ iterative vs recursive   │
╰──────────────────────────╯
 1  Solve the sample puzzle
 2  Run a running-time benchmark
 0  Exit
Choose [1/2/0] (1):
```

| Menu | | Description |
|:---:|:---:|---|
| `1` | 🔍 | Shows the sample puzzle and its five hidden words. Type a word, pick the algorithm, and see whether it was found, how long it took, and the path highlighted in the grid. |
| `2` | ⏱️ | Runs a benchmark. Pick the algorithm, the scenario, the input sizes, the word length and the repetitions. Prints the running-time table and the complexity table, then shows and saves the chart. |
| `0` | 🚪 | Exits the program. |

> [!TIP]
> **Prompt rules**
> - Choices are listed in square brackets, for example `[best/average/worst]`.
> - The value in parentheses is the default. Press Enter to accept it.
> - A wrong answer is never fatal: the app says what is wrong and asks again.
> - Press Ctrl+C at any time to stop.

---

## 📝 Manual Input Guide

This section walks through a benchmark with input sizes typed by hand: the worst case on grids of 10 × 10, 20 × 20, 30 × 30 and 40 × 40.

### 1️⃣ Open the benchmark (menu 2)

```
Choose [1/2/0] (1): 2
```

### 2️⃣ Choose the algorithm

Choose `both` to get the comparison table and the speed-up column.

```
Algorithm [iterative/recursive/both] (both): both
```

### 3️⃣ Choose the scenario

```
Scenario [best/average/worst] (average): worst
```

| Scenario | Test grid | What it shows |
|---|---|---|
| `best` | The word starts at cell (0, 0), the first cell scanned | The search ends almost at once |
| `average` | Random letters, and the word is guaranteed absent | Every cell is checked, most fail on the first letter |
| `worst` | Only `A`s, and the word `AA…AB` | Every cell runs a full search before failing |

### 4️⃣ Type the input sizes

Each size `n` is the side of an `n × n` grid. The default sizes depend on the scenario.

```
Sizes n (n × n grid), e.g. 1,10-100:10 (1,10-100:10): 10,20,30,40
```

| You type | Sizes tested |
|---|---|
| `50` | 50 (one 50 × 50 grid) |
| `10,20,50` | 10, 20, 50 |
| `10-100:10` | 10, 20, 30, …, 100 (`start-end:step`) |
| `10-20` | 10, 11, 12, …, 20 (no step means every size) |
| `1,10-100:10` | 1, 10, 20, …, 100 (lists and ranges can be mixed) |
| `100, 10, 10` | 10, 100 (spaces are ignored, sizes are sorted and duplicates dropped) |

> [!IMPORTANT]
> Sizes must be whole numbers of at least 1, and a range must go from small to large: `10-100:10`, not `100-10:10`.

### 5️⃣ Set the word length and repetitions

```
Word length L (5): 4
Repetitions per size (3): 3
```

- **Word length L** (1 to 20): letters in the searched word.
- **Repetitions** (1 to 100): runs per size. The fastest run is kept.

### 6️⃣ Read the results

A progress bar runs while the sizes are measured. Then the app prints the running-time table, the complexity table and the paths of the saved CSV and PNG, and opens the chart. The full output of this example is under [🧪 Example Run](#-example-run).

The same benchmark as one command:

```bash
python main.py bench --algo both --scenario worst --sizes 10,20,30,40 --length 4 --repeat 3
```

### ⏳ How large can n be?

The times below are for the default sizes (L = 5, 3 runs per size, both algorithms) on the laptop used for the [📊 Results](#-results).

| Scenario | Default sizes | Time for the default run | Rule of thumb |
|---|---|---|---|
| Best | 1, 100, …, 1000 | A few seconds, mostly building the grids | The search does not depend on n, but building an n × n grid does |
| Average | 1, 100, …, 1000 | A few seconds | Time grows with n²: doubling n takes about 4× as long |
| Worst | 1, 10, …, 100 | About 20 seconds | Time grows with n² and 3^L: keep n ≤ 100 at L = 5 |

> [!WARNING]
> In the worst case, each extra letter in the word makes the run about 3× slower, and doubling n makes it about 4× slower. Start small, then raise n or L.

### 🚨 Error Messages

| Situation | Program message | ✅ What to do |
|---|---|---|
| ❌ Size of 0 or below | `sizes must be whole numbers >= 1` | Use sizes of 1 or more. |
| ❌ Range from large to small, e.g. `100-10:10` | `sizes must be whole numbers >= 1` | Write the range from small to large: `10-100:10`. |
| ❌ A size that is not a number, e.g. `10-x` | `cannot read '10-x', use e.g. 1,10-100:10` | Use only digits, `,`, `-` and `:`. |
| ❌ Word length or repetitions not a whole number | `enter a whole number` | Type a number such as `5`. |
| ❌ Word length outside 1 to 20 | `must be between 1 and 20` | Pick a length from 1 to 20 (repetitions: 1 to 100). |
| ❌ Search word with digits or symbols | `use letters A-Z only` | Type letters only. Lower case is fine. |
| ❌ A choice that is not listed | `Please select one of the available options` | Type one of the options in square brackets. |

On the command line the same messages appear after `error: argument …`, and the program stops instead of asking again.

---

## 🧠 Algorithms

### 🧩 The problem

Given an `n × n` grid of letters and a word, find a sequence of cells that spells the word, where

- ➡️ each next letter is in a neighbouring cell (up, right, down or left), and
- 🚫 no cell is used twice in the same word.

Backtracking builds the path one letter at a time. At a dead end, it undoes the last step (**rollback**) and tries the next direction.

```mermaid
flowchart TD
    A([Start]) --> B[Take the next cell, row by row]
    B --> C{"Matches the first letter?"}
    C -- No --> N{"Any cells left?"}
    C -- Yes --> D["Choose: mark the cell, add it to the path"]
    D --> E{"Path as long as the word?"}
    E -- Yes --> F([Return the path])
    E -- No --> G{"Untried direction left?"}
    G -- Yes --> H{"Neighbour inside the grid, unused, and the next letter?"}
    H -- Yes --> D
    H -- No --> G
    G -- No --> I["Rollback: unmark the cell, remove it from the path"]
    I --> J{"Path empty?"}
    J -- No --> G
    J -- Yes --> N
    N -- Yes --> B
    N -- No --> X([Not found])
```

Both versions scan the grid row by row, and neighbours are always tried in the same order: up, right, down, left.

### 🔁 Recursive version

Each call handles one letter. The partial path lives on Python's call stack.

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

### 🧱 Iterative version

The same search with the call stack replaced by a list. Each frame stores a cell and `d`, the index of the next direction to try (0 = up, 1 = right, 2 = down, 3 = left), which is the information a recursive call keeps in its `for` loop.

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

### ⚖️ Side by side

| | 🔁 `search_recursive` | 🧱 `search_iterative` |
|---|---|---|
| Partial path lives in | the call stack, one frame per letter | a list of `[row, col, next_direction]` frames |
| Choose | `visited.add`, `path.append` | `visited.add`, `stack.append` |
| Explore | recursive call `backtrack(nr, nc, k + 1)` | the loop continues from the new top frame |
| Rollback | `visited.remove`, `path.pop` after the call returns | `visited.remove`, `stack.pop` once all 4 directions are tried |

Both are in [`word_search.py`](word_search.py), about 30 lines each.

### 🔍 Worked example

Searching for `STAR` in this grid:

```
    0 1 2
0   S T A
1   T A E
2   O R P
```

| Step | Path so far | What happens |
|:---:|---|---|
| 1 | S(0,0) | (0,0) holds `S`, so a search starts there |
| 2 | S T | Up is outside the grid; right is `T`: choose it |
| 3 | S T A(0,2) | Up is outside; right is `A`: choose it |
| 4 | S T | 🔙 (0,2) has no `R` next to it (up and right are outside, down is `E`, left is already used): **rollback** |
| 5 | S T A(1,1) | Back at `T`, the next direction is down, which is also `A`: choose it |
| 6 | S T A R | 🏁 Up is already used, right is `E`, down is `R`: the word is complete |

Both versions return the path (0,0) → (0,1) → (1,1) → (2,1). In the recursive version, step 4 is a call that returns `false`. In the iterative version, it is a frame whose `d` reached 4 being popped.

📚 The explicit stack at the moment `STAR` is found, frames as `[row, col, d]`:

```
top → R  [2, 1, 0]
      A  [1, 1, 3]
      T  [0, 1, 3]
      S  [0, 0, 2]
```

> [!NOTE]
> Because both versions try the cells and directions in the same order, they always return the same path. Any difference in speed comes from how the stack is stored, not from what is searched.

---

## 📈 Complexity Analysis

`n` is the grid side (so `n²` cells) and `L` is the word length.

### Time per scenario

| Scenario | How the test case is built | Time |
|---|---|:---:|
| Best | The word starts at cell (0, 0), the first cell scanned | `O(L)` |
| Average | Random letters, and the word is guaranteed absent | `O(n²)` |
| Worst | A grid of only `A`s and the word `AA…AB`: every cell runs a full search | `O(n² · 3^L)` |

**Where these come from:**

- **Worst case.** Every one of the n² cells can start a search. From the start cell the search can branch in up to 4 directions. From every later cell it can branch in at most 3, because the cell it came from is already on the path. So the search tree from one cell has at most 1 + 4 + 4·3 + … + 4·3^(L−2) nodes, which is O(3^L), and each node does a constant amount of work (4 neighbour checks). Over all cells that gives O(n² · 3^L). In the `AA…AB` grid every branch matches until the last letter, so the search gets close to this bound.
- **Best case.** The first cell scanned starts the word, and the search follows it to the end: L steps, O(L), independent of n.
- **Average case.** Every cell is checked, but with random letters a cell matches the first letter only 1 time in 25, and a branch rarely survives more than a step or two. The work per cell is a small constant, so the scan is O(n²).

### Space

| | 🔁 Recursive | 🧱 Iterative |
|---|:---:|:---:|
| Partial path | `O(L)` call frames | `O(L)` list frames |
| Visited set | `O(L)` | `O(L)` |
| Depth limit | Python's recursion limit (1000 by default) | None |

With `L` fixed, the theory says the time grows like `n^k`, with `k = 0` in the best case and `k = 2` in the other two. The [measurements](#-results) check this.

---

## 🔬 Measurement Method

- 🎲 **Same input for both.** For each size n, one grid and word are generated from a fixed random seed (42, change it with `--seed`). Both algorithms run on that same grid and word.
- ⏱️ **Fastest of N runs.** Each algorithm runs `--repeat` times (3 by default) and the fastest run is kept. Slower runs are slowed down by other programs on the machine, not by the algorithm, so the minimum is the least noisy estimate. This follows the advice in the documentation of Python's `timeit` module.
- 🧹 **No garbage-collector pauses.** Python's garbage collector is switched off during each measurement. Generating the grid is not timed.
- 🕰️ **Wall-clock time** from `time.perf_counter()`, in milliseconds.

The benchmark checks the complexity class in two ways:

- 📐 It fits `t = c · n^k` by least squares, with `k` taken from the theory, and reports R².
- 📉 It estimates `k` directly from the slope of `log t` against `log n`. Size n = 1 is left out of the slope because at that size the fixed overhead dominates.

---

## 📊 Results

All three scenarios were run with the default settings (L = 5, fastest of 3 runs) on a Windows laptop. Your numbers will differ.

| Scenario | Sizes n | Empirical k (iterative / recursive) | Recursive faster on | Median speed-up of recursive |
|---|---|:---:|:---:|:---:|
| Best | 1, 100, …, 1000 | −0.08 / −0.02 | 8 of 11 sizes | ×1.18 |
| Average | 1, 100, …, 1000 | 1.96 / 1.98 | 9 of 11 sizes | ×1.18 |
| Worst | 1, 10, …, 100 | 1.94 / 1.88 | 10 of 11 sizes | ×1.47 |

![Worst-case running time](docs/worst-case.png)

![Benchmark output in the terminal](docs/bench-worst.png)

- 🟰 **Both versions are in the same class.** The empirical exponent is about 2 in the average and worst cases, and about 0 in the best case, which matches the theory.
- 🏎️ **In CPython, the recursive version is faster:** by a median of about 1.2× in the average case and 1.5× in the worst case. (In the best case both finish within a few microseconds, so the difference there is mostly noise.) The recursive version only makes a function call when a neighbour matches; a neighbour that fails costs one pass of a tight `for` loop. The iterative version pays a full `while` iteration (stack lookup, frame unpacking, counter update) for *every* direction it tries, whether it matches or not. That per-direction cost outweighs the cost of the function calls.
- 🪜 **The trade-off is depth.** The recursive version can only go as deep as Python's recursion limit (1000 by default), so it would fail on a word longer than about 1000 letters. The iterative version has no such limit. The app caps `L` at 20, where this never comes up.

The timings behind this table are under [📦 Raw Data](#-raw-data).

---

## 🧪 Example Run

### ⚡ Quick benchmark (a few seconds)

The run from the [📝 Manual Input Guide](#-manual-input-guide), as one command:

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

### 🔍 Solving the sample puzzle

```bash
python main.py search RECURSIVE
```

```
Searching for RECURSIVE
╭───────────┬────────┬───────────┬────────╮
│ Algorithm │ Result │ Time (ms) │ Length │
├───────────┼────────┼───────────┼────────┤
│ Iterative │  found │    0.0480 │      9 │
│ Recursive │  found │    0.0715 │      9 │
╰───────────┴────────┴───────────┴────────╯
Path: (9,3) -> (9,2) -> (8,2) -> (8,3) -> (7,3) -> (6,3) -> (6,2) -> (7,2) -> (7,1)
```

In the terminal, the grid below the path shows the start cell in green and the rest of the path in yellow, as in the screenshot under [📖 Overview](#-overview).

### 🗒️ More commands

```bash
python main.py bench --scenario best                       # the runs behind the Results
python main.py bench --scenario average
python main.py bench --scenario worst
python main.py bench --scenario average --sizes 1,50-500:50 --repeat 5
python main.py bench --scenario best --sizes 1000,1500,2000
python main.py bench --algo recursive --scenario worst --sizes 5-25:5 --length 6
python main.py search STACK --algo iterative
python main.py bench --help                                # every option
```

---

## 🚧 Limitations

- 🧩 The `search` command and menu option 1 only work on the built-in 10 × 10 sample puzzle. There is no option to load your own puzzle. Benchmarks use generated grids.
- ↪️ Words may turn but only move up, down, left or right, with no diagonals. This is a different variant from the classic newspaper puzzle, where words run in a straight line in 8 directions.
- 1️⃣ The search stops at the first path it finds. It does not list every occurrence of the word.
- 🔤 Only the letters A–Z are accepted, and the benchmark caps the word length at 20.
- 💻 Timings depend on the machine and on what else is running. The comparison between the two versions holds on one machine, but the absolute numbers do not carry over to another.

---

## ✅ Tests

```bash
python -m pytest        # or: python test_word_search.py && python test_benchmark.py
```

| Test file | What it checks |
|---|---|
| `test_word_search.py` | Known cases, and 3,000 random grids where both versions must return the same, valid path |
| `test_benchmark.py` | Size parsing, that each scenario behaves as described, and that the fit recovers known growth rates |

---

## 📦 Raw Data

The timings behind the [📊 Results](#-results), in milliseconds (L = 5, fastest of 3 runs, Windows laptop).

<details>
<summary>🟢 Best case, n = 1 to 1000</summary>

<br>

| n | Iterative (ms) | Recursive (ms) | Faster |
|---:|---:|---:|---|
| 1 | 0.0011 | 0.0018 | iterative ×1.64 |
| 100 | 0.0045 | 0.0035 | recursive ×1.29 |
| 200 | 0.0121 | 0.0096 | recursive ×1.26 |
| 300 | 0.0040 | 0.0036 | recursive ×1.11 |
| 400 | 0.0040 | 0.0049 | iterative ×1.22 |
| 500 | 0.0038 | 0.0032 | recursive ×1.19 |
| 600 | 0.0075 | 0.0059 | recursive ×1.27 |
| 700 | 0.0117 | 0.0083 | recursive ×1.41 |
| 800 | 0.0039 | 0.0036 | recursive ×1.08 |
| 900 | 0.0045 | 0.0038 | recursive ×1.18 |
| 1000 | 0.0039 | 0.0044 | iterative ×1.13 |

</details>

<details>
<summary>🟡 Average case, n = 1 to 1000</summary>

<br>

| n | Iterative (ms) | Recursive (ms) | Faster |
|---:|---:|---:|---|
| 1 | 0.0010 | 0.0018 | iterative ×1.80 |
| 100 | 1.4323 | 1.0269 | recursive ×1.39 |
| 200 | 8.8631 | 6.0924 | recursive ×1.45 |
| 300 | 10.8707 | 12.6556 | iterative ×1.16 |
| 400 | 20.0932 | 17.7855 | recursive ×1.13 |
| 500 | 31.8505 | 29.6261 | recursive ×1.08 |
| 600 | 70.5794 | 64.6244 | recursive ×1.09 |
| 700 | 81.6597 | 56.1364 | recursive ×1.45 |
| 800 | 83.8275 | 70.9741 | recursive ×1.18 |
| 900 | 110.9747 | 87.8636 | recursive ×1.26 |
| 1000 | 145.6637 | 111.7427 | recursive ×1.30 |

</details>

<details>
<summary>🔴 Worst case, n = 1 to 100</summary>

<br>

| n | Iterative (ms) | Recursive (ms) | Faster |
|---:|---:|---:|---|
| 1 | 0.0062 | 0.0059 | recursive ×1.05 |
| 10 | 13.7654 | 7.9306 | recursive ×1.74 |
| 20 | 38.2936 | 39.1920 | iterative ×1.02 |
| 30 | 75.4200 | 48.1438 | recursive ×1.57 |
| 40 | 141.5985 | 136.6982 | recursive ×1.04 |
| 50 | 275.9024 | 205.6953 | recursive ×1.34 |
| 60 | 455.8122 | 310.5388 | recursive ×1.47 |
| 70 | 598.1003 | 344.1000 | recursive ×1.74 |
| 80 | 736.2000 | 378.4198 | recursive ×1.95 |
| 90 | 729.0243 | 495.3914 | recursive ×1.47 |
| 100 | 899.5080 | 642.4896 | recursive ×1.40 |

</details>

---

## 📚 References

- 📘 Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press.
- 📗 Levitin, A. (2012). *Introduction to the Design and Analysis of Algorithms* (3rd ed.). Pearson. Chapter on backtracking.
- 🐍 Python documentation: [`timeit`](https://docs.python.org/3/library/timeit.html), on why the fastest of several runs is the best estimate.
- 🐍 Python documentation: [`sys.setrecursionlimit`](https://docs.python.org/3/library/sys.html#sys.setrecursionlimit), on the recursion depth limit.
