from __future__ import annotations

import argparse
import os
import statistics
import time
from datetime import datetime

import matplotlib.pyplot as plt
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.progress import (BarColumn, MofNCompleteColumn, Progress, SpinnerColumn,
                           TextColumn, TimeElapsedColumn)
from rich.prompt import Prompt
from rich.table import Table
from rich.text import Text

from benchmark import (ALGORITHMS, COLORS, SCENARIOS, THEORY, BenchmarkResult,
                       ComplexityFit, fit_complexity, plot_result, run_benchmark, save_csv)

console = Console()
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(PROJECT_DIR, "results")

PUZZLE = [
    "SHHZEZROCC",
    "KQPDJRJWDR",
    "KRGZTRSJOC",
    "ETTZMKKCSH",
    "RIJFGFBART",
    "ATTVIPLGCK",
    "VIISCVAOYC",
    "EEVRESTRBA",
    "EBCUKCAICW",
    "RVERMMHTWQ",
]
HIDDEN_WORDS = ["ALGORITHM", "RECURSIVE", "ITERATIVE", "BACKTRACK", "STACK"]

ALGO_CHOICES = {"iterative": ["iterative"], "recursive": ["recursive"],
                "both": ["iterative", "recursive"]}
DEFAULT_SIZES = {"best": "1,100-1000:100", "average": "1,100-1000:100", "worst": "1,10-100:10"}
DEFAULT_LENGTH, DEFAULT_REPEAT, DEFAULT_SEED = 5, 3, 42


def parse_sizes(text: str) -> list[int]:
    sizes = []
    for part in text.replace(" ", "").split(","):
        try:
            if "-" in part:
                span, _, step = part.partition(":")
                start, end = map(int, span.split("-"))
                sizes.extend(range(start, end + 1, int(step or 1)))
            else:
                sizes.append(int(part))
        except ValueError:
            raise ValueError(f"cannot read '{part}', use e.g. 1,10-100:10") from None
    if not sizes or min(sizes) < 1:
        raise ValueError("sizes must be whole numbers >= 1")
    return sorted(set(sizes))


def parse_word(text: str) -> str:
    word = text.strip().upper()
    if not (word.isascii() and word.isalpha()):
        raise ValueError("use letters A-Z only")
    return word


def int_between(low: int, high: int):
    def parse(text: str) -> int:
        try:
            value = int(text)
        except ValueError:
            raise ValueError("enter a whole number") from None
        if not low <= value <= high:
            raise ValueError(f"must be between {low} and {high}")
        return value
    return parse


def as_arg(parse):
    def convert(text):
        try:
            return parse(text)
        except ValueError as e:
            raise argparse.ArgumentTypeError(str(e)) from None
    return convert


def ask(prompt: str, default, parse):
    while True:
        try:
            return parse(Prompt.ask(prompt, default=str(default)))
        except ValueError as e:
            console.print(f"[red]  {e}[/]")


def render_grid(grid, path=None) -> Table:
    order = {cell: i for i, cell in enumerate(path or [])}
    table = Table(box=box.SIMPLE_HEAD, header_style="dim", padding=0,
                  caption_style="none")
    table.add_column("", style="dim", justify="right")
    for c in range(len(grid[0])):
        table.add_column(f" {c} ", justify="center")
    for r, row in enumerate(grid):
        cells = []
        for c, ch in enumerate(row):
            if (r, c) in order:
                bg = "#00b894" if order[(r, c)] == 0 else "#f2a600"
                style = f"bold #111111 on {bg}"
            else:
                style = "dim" if path else ""
            cells.append(Text(f" {ch} ", style=style))
        table.add_row(f"{r} ", *cells)
    if path:
        table.caption = "[#111111 on #00b894] start [/] [#111111 on #f2a600] path [/]"
    return table


def algo_label(name: str) -> Text:
    return Text(name.capitalize(), style=f"bold {COLORS[name]}")


def results_table(result: BenchmarkResult) -> Table:
    names = list(result.times_ms)
    both = len(names) == 2
    title = (f"Running time: {result.scenario} case, L = {result.length}, "
             f"fastest of {result.repeat} run(s)")
    table = Table(title=title, min_width=len(title), box=box.ROUNDED,
                  header_style="bold", title_justify="left")
    table.add_column("n", justify="right")
    for name in names:
        table.add_column(f"{name.capitalize()} (ms)", justify="right", style=COLORS[name])
    if both:
        table.add_column("Faster", justify="left")
    for i, n in enumerate(result.sizes):
        row = [str(n)] + [f"{result.times_ms[name][i]:.4f}" for name in names]
        if both:
            it, rec = result.times_ms["iterative"][i], result.times_ms["recursive"][i]
            winner, ratio = ("recursive", it / rec) if rec < it else ("iterative", rec / it)
            row.append(f"{winner} ×{ratio:.2f}")
        table.add_row(*row)
    return table


def speedup_summary(result: BenchmarkResult) -> str:
    it, rec = result.times_ms["iterative"], result.times_ms["recursive"]
    ratios = [i / r for i, r in zip(it, rec)]
    wins = sum(ratio > 1 for ratio in ratios)
    median = statistics.median(ratios)
    leader, factor = ("recursive", median) if median > 1 else ("iterative", 1 / median)
    return (f"Recursive was faster on [bold]{wins}[/] of {len(ratios)} sizes; "
            f"median: [bold]{leader}[/] ×{factor:.2f} faster.")


def complexity_table(result: BenchmarkResult, fits: dict[str, ComplexityFit]) -> Table:
    theory, power = THEORY[result.scenario]
    table = Table(title="Complexity class from the data", box=box.ROUNDED,
                  header_style="bold", title_justify="left",
                  caption=f"k = slope of log t vs log n (n > 1). With L fixed, theory "
                          f"{theory} predicts k ≈ {power}.", caption_justify="left")
    for column in ("Algorithm", "Theory", "Empirical k", "Fitted model", "R²"):
        table.add_column(column, justify="right" if column in ("Empirical k", "R²") else "left")
    for name, fit in fits.items():
        table.add_row(algo_label(name), theory,
                      "-" if fit.exponent is None else f"{fit.exponent:.2f}",
                      fit.model,
                      "-" if fit.r2 is None else f"{fit.r2:.4f}")
    return table


def solve(word: str, algorithms: list[str]) -> None:
    table = Table(title=f"Searching for [bold]{word}[/]", box=box.ROUNDED,
                  header_style="bold", title_justify="left")
    for column in ("Algorithm", "Result", "Time (ms)", "Length"):
        table.add_column(column, justify="right" if column != "Algorithm" else "left")
    path = None
    for name in algorithms:
        start = time.perf_counter()
        path = ALGORITHMS[name](PUZZLE, word)
        ms = (time.perf_counter() - start) * 1000
        found = "[green]found[/]" if path else "[red]not found[/]"
        table.add_row(algo_label(name), found, f"{ms:.4f}", str(len(path)) if path else "-")
    console.print(table)
    if path:
        console.print("Path: " + " -> ".join(f"({r},{c})" for r, c in path))
        console.print(render_grid(PUZZLE, path))


def bench(algorithms: list[str], scenario: str, sizes: list[int], length: int,
          repeat: int, seed: int, show: bool) -> None:
    columns = (SpinnerColumn(), TextColumn("{task.description}"), BarColumn(),
               MofNCompleteColumn(), TimeElapsedColumn())
    with Progress(*columns, console=console, transient=True) as progress:
        task = progress.add_task("Benchmarking", total=len(sizes) * len(algorithms))
        result = run_benchmark(
            algorithms, scenario, sizes, length, repeat, seed,
            on_step=lambda n, name: progress.update(task, advance=1, description=f"n = {n}"))

    power = THEORY[scenario][1]
    fits = {name: fit_complexity(result.sizes, times, power)
            for name, times in result.times_ms.items()}

    console.print(results_table(result))
    if len(algorithms) == 2:
        console.print(speedup_summary(result))
    console.print(complexity_table(result, fits))

    os.makedirs(RESULTS_DIR, exist_ok=True)
    stem = os.path.join(RESULTS_DIR, f"{scenario}_L{length}_{datetime.now():%Y%m%d-%H%M%S}")
    save_csv(result, stem + ".csv")
    fig = plot_result(result, fits)
    fig.savefig(stem + ".png", dpi=150)
    shown = os.path.relpath(stem, PROJECT_DIR)
    console.print(Panel(f"{shown}.csv\n{shown}.png", title="Saved", title_align="left",
                        border_style="dim", expand=False))
    if show:
        console.print("[dim]Close the chart window to continue.[/]")
        plt.show()
    plt.close(fig)


def ask_algorithms() -> list[str]:
    return ALGO_CHOICES[Prompt.ask("Algorithm", choices=list(ALGO_CHOICES), default="both")]


def interactive() -> None:
    while True:
        console.print()
        console.print(Panel.fit("[bold]Word Search Backtracking[/]\n"
                                "[#257de0]iterative[/] vs [#f47230]recursive[/]",
                                border_style="#257de0"))
        console.print(" [bold]1[/]  Solve the sample puzzle\n"
                      " [bold]2[/]  Run a running-time benchmark\n"
                      " [bold]0[/]  Exit")
        choice = Prompt.ask("Choose", choices=["1", "2", "0"], default="1")
        if choice == "0":
            return
        console.print()
        if choice == "1":
            console.print(render_grid(PUZZLE))
            console.print("Hidden words: " + ", ".join(HIDDEN_WORDS))
            word = ask("Word to find", HIDDEN_WORDS[0], parse_word)
            solve(word, ask_algorithms())
        else:
            algorithms = ask_algorithms()
            scenario = Prompt.ask("Scenario", choices=list(SCENARIOS), default="average")
            sizes = ask("Sizes n (n × n grid), e.g. 1,10-100:10",
                        DEFAULT_SIZES[scenario], parse_sizes)
            length = ask("Word length L", DEFAULT_LENGTH, int_between(1, 20))
            repeat = ask("Repetitions per size", DEFAULT_REPEAT, int_between(1, 100))
            bench(algorithms, scenario, sizes, length, repeat, DEFAULT_SEED, show=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Word search backtracking: iterative vs recursive. "
                    "Run without arguments for the interactive menu.")
    commands = parser.add_subparsers(dest="command")

    search = commands.add_parser("search", help="find a word in the sample puzzle")
    search.add_argument("word", type=as_arg(parse_word))
    search.add_argument("--algo", choices=ALGO_CHOICES, default="both")

    b = commands.add_parser("bench", help="measure running time and fit the complexity class")
    b.add_argument("--algo", choices=ALGO_CHOICES, default="both")
    b.add_argument("--scenario", choices=SCENARIOS, default="average")
    b.add_argument("--sizes", type=as_arg(parse_sizes),
                   help="grid sides, e.g. 1,10-100:10 (default depends on the scenario)")
    b.add_argument("--length", type=as_arg(int_between(1, 20)), default=DEFAULT_LENGTH,
                   help="word length L (default %(default)s)")
    b.add_argument("--repeat", type=as_arg(int_between(1, 100)), default=DEFAULT_REPEAT,
                   help="runs per size; the fastest is reported (default %(default)s)")
    b.add_argument("--seed", type=int, default=DEFAULT_SEED,
                   help="random seed for the grids (default %(default)s)")
    b.add_argument("--no-show", action="store_true",
                   help="save the chart without opening a window")
    return parser


def main(argv=None) -> None:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "search":
            solve(args.word, ALGO_CHOICES[args.algo])
        elif args.command == "bench":
            sizes = args.sizes or parse_sizes(DEFAULT_SIZES[args.scenario])
            bench(ALGO_CHOICES[args.algo], args.scenario, sizes, args.length,
                  args.repeat, args.seed, show=not args.no_show)
        else:
            interactive()
    except (KeyboardInterrupt, EOFError):
        console.print("\n[dim]Interrupted.[/]")


if __name__ == "__main__":
    main()
