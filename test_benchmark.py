import random

from benchmark import fit_complexity, make_case
from main import parse_sizes
from word_search import search_iterative


def test_parse_sizes():
    assert parse_sizes("1,10-30:10") == [1, 10, 20, 30]
    assert parse_sizes("30, 10, 10") == [10, 30]
    for bad in ("", "0", "abc", "10-x:5"):
        try:
            parse_sizes(bad)
        except ValueError:
            continue
        raise AssertionError(f"accepted {bad!r}")


def test_scenarios_behave_as_described():
    rng = random.Random(1)
    for n in (3, 10, 25):
        grid, word = make_case("best", n, 5, rng)
        assert search_iterative(grid, word)[0] == (0, 0)
        grid, word = make_case("average", n, 5, rng)
        assert search_iterative(grid, word) is None
        grid, word = make_case("worst", n, 5, rng)
        assert search_iterative(grid, word) is None and word == "AAAAB"


def test_fit_recovers_known_growth():
    sizes = [10, 20, 40, 80, 160]
    quadratic = fit_complexity(sizes, [3e-4 * n * n for n in sizes], power=2)
    assert abs(quadratic.exponent - 2) < 1e-9
    assert abs(quadratic.coef - 3e-4) < 1e-12
    assert quadratic.r2 > 0.999999
    constant = fit_complexity(sizes, [0.5] * len(sizes), power=0)
    assert abs(constant.exponent) < 1e-9 and constant.r2 is None


if __name__ == "__main__":
    test_parse_sizes()
    test_scenarios_behave_as_described()
    test_fit_recovers_known_growth()
    print("All benchmark tests passed.")
