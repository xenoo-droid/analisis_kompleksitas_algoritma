import random

from word_search import search_iterative, search_recursive


def is_valid_path(grid, word, path):
    if len(path) != len(word) or len(set(path)) != len(path):
        return False
    for i, (r, c) in enumerate(path):
        if grid[r][c] != word[i]:
            return False
        if i > 0:
            pr, pc = path[i - 1]
            if abs(r - pr) + abs(c - pc) != 1:
                return False
    return True


def check(grid, word, expected=None):
    it = search_iterative(grid, word)
    rec = search_recursive(grid, word)
    assert it == rec, (grid, word, it, rec)
    if it is not None:
        assert is_valid_path(grid, word, it), (grid, word, it)
    if expected is not None:
        assert (it is not None) == expected, (grid, word, expected)


def test_known_cases():
    grid = ["ABCE",
            "SFCS",
            "ADEE"]
    check(grid, "ABCCED", True)
    check(grid, "SEE", True)
    check(grid, "ABCB", False)
    check(grid, "A", True)
    check(grid, "Z", False)
    check(["A"], "AA", False)
    check(["AA"], "AA", True)


def test_random_cross_check():
    rng = random.Random(0)
    for _ in range(3000):
        rows, cols = rng.randint(1, 6), rng.randint(1, 6)
        grid = ["".join(rng.choice("AB") for _ in range(cols)) for _ in range(rows)]
        word = "".join(rng.choice("AB") for _ in range(rng.randint(1, 8)))
        check(grid, word)


if __name__ == "__main__":
    test_known_cases()
    test_random_cross_check()
    print("All word search tests passed.")
