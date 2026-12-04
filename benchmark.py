from __future__ import annotations

import csv
import gc
import random
import time
from dataclasses import dataclass
from typing import Callable, Optional

import matplotlib.pyplot as plt
import numpy as np

from word_search import search_iterative, search_recursive

ALGORITHMS = {"iterative": search_iterative, "recursive": search_recursive}
COLORS = {"iterative": "#257de0", "recursive": "#f47230"}
SCENARIOS = ("best", "average", "worst")
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SUPERSCRIPT = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")

THEORY = {
    "best": ("O(L)", 0),
    "average": ("O(n²)", 2),
    "worst": ("O(n²·3^L)", 2),
}


def make_case(scenario: str, n: int, length: int,
              rng: random.Random) -> tuple[list[list[str]], str]:
    if scenario == "best":
        grid = [rng.choices(LETTERS, k=n) for _ in range(n)]
        word = "".join(rng.choices(LETTERS, k=length))
        if n * n >= length:
            for i, ch in enumerate(word):
                r, c = divmod(i, n)
                grid[r][n - 1 - c if r % 2 else c] = ch
    elif scenario == "average":
        grid = [rng.choices(LETTERS[:-1], k=n) for _ in range(n)]
        word = "".join(rng.choices(LETTERS[:-1], k=length - 1)) + "Z"
    elif scenario == "worst":
        grid = [["A"] * n for _ in range(n)]
        word = "A" * (length - 1) + "B"
    else:
        raise ValueError(f"unknown scenario: {scenario}")
    return grid, word


def measure(func: Callable, grid, word: str, repeat: int) -> float:
    times = []
    gc.disable()
    try:
        for _ in range(repeat):
            start = time.perf_counter()
            func(grid, word)
            times.append((time.perf_counter() - start) * 1000)
    finally:
        gc.enable()
    return min(times)


@dataclass
class BenchmarkResult:
    scenario: str
    length: int
    repeat: int
    seed: int
    sizes: list[int]
    times_ms: dict[str, list[float]]


def run_benchmark(algorithms: list[str], scenario: str, sizes: list[int],
                  length: int, repeat: int, seed: int = 42,
                  on_step: Optional[Callable[[int, str], None]] = None) -> BenchmarkResult:
    rng = random.Random(seed)
    times: dict[str, list[float]] = {name: [] for name in algorithms}
    for n in sizes:
        grid, word = make_case(scenario, n, length, rng)
        for name in algorithms:
            times[name].append(measure(ALGORITHMS[name], grid, word, repeat))
            if on_step:
                on_step(n, name)
    return BenchmarkResult(scenario, length, repeat, seed, list(sizes), times)


@dataclass
class ComplexityFit:
    power: int
    coef: float
    r2: Optional[float]
    exponent: Optional[float]

    @property
    def model(self) -> str:
        if self.power == 0:
            return f"{self.coef:.3g} ms"
        return f"{self.coef:.3g}·n{str(self.power).translate(SUPERSCRIPT)} ms"


def fit_complexity(sizes: list[int], times: list[float], power: int) -> ComplexityFit:
    n = np.asarray(sizes, dtype=float)
    t = np.asarray(times, dtype=float)
    f = n ** power
    coef = float(f @ t / (f @ f))

    r2 = None
    ss_tot = float(((t - t.mean()) ** 2).sum())
    if power > 0 and ss_tot > 0:
        r2 = 1 - float(((t - coef * f) ** 2).sum()) / ss_tot

    mask = (n > 1) & (t > 0)
    exponent = None
    if len(set(n[mask])) >= 2:
        exponent = float(np.polyfit(np.log(n[mask]), np.log(t[mask]), 1)[0])
    return ComplexityFit(power, coef, r2, exponent)


def save_csv(result: BenchmarkResult, path: str) -> None:
    names = list(result.times_ms)
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["n"] + [f"{name}_ms" for name in names])
        for i, n in enumerate(result.sizes):
            writer.writerow([n] + [f"{result.times_ms[name][i]:.6f}" for name in names])


def plot_result(result: BenchmarkResult, fits: dict[str, ComplexityFit]):
    sizes = result.sizes
    smooth = np.linspace(min(sizes), max(sizes), 200)
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for name, times in result.times_ms.items():
        label, fit = name.capitalize(), fits[name]
        ax.plot(sizes, times, color=COLORS[name], linewidth=2, marker="o",
                markersize=6, label=f"{label} (measured)")
        ax.plot(smooth, fit.coef * smooth ** fit.power, color=COLORS[name],
                linewidth=1.5, linestyle="--", alpha=0.6, label=f"{label} fit: {fit.model}")
        ax.annotate(label, (sizes[-1], times[-1]), xytext=(6, 0),
                    textcoords="offset points", va="center", color="#333333")

    theory = THEORY[result.scenario][0]
    ax.set_title(f"Word search running time: {result.scenario} case, L = {result.length} "
                 f"(theory {theory})", color="#1a1a1a", loc="left")
    ax.set_xlabel("Input size n (n × n grid)", color="#555555")
    ax.set_ylabel(f"Running time (ms, fastest of {result.repeat})", color="#555555")
    ax.grid(True, color="#e6e6e6", linewidth=0.8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(colors="#555555")
    ax.legend(frameon=False)
    fig.tight_layout()
    return fig
