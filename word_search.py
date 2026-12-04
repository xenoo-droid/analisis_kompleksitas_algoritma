from __future__ import annotations

from typing import Optional, Sequence

Grid = Sequence[Sequence[str]]
Path = list[tuple[int, int]]

DIRECTIONS = ((-1, 0), (0, 1), (1, 0), (0, -1))


def search_recursive(grid: Grid, word: str) -> Optional[Path]:
    rows, cols = len(grid), len(grid[0])
    path: Path = []
    visited: set[tuple[int, int]] = set()

    def backtrack(r: int, c: int, k: int) -> bool:
        if k == len(word) - 1:
            return True
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and (nr, nc) not in visited and grid[nr][nc] == word[k + 1]):
                visited.add((nr, nc))
                path.append((nr, nc))
                if backtrack(nr, nc, k + 1):
                    return True
                visited.remove((nr, nc))
                path.pop()
        return False

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == word[0]:
                visited.add((r, c))
                path.append((r, c))
                if backtrack(r, c, 0):
                    return path
                visited.remove((r, c))
                path.pop()
    return None


def search_iterative(grid: Grid, word: str) -> Optional[Path]:
    rows, cols = len(grid), len(grid[0])
    visited: set[tuple[int, int]] = set()

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != word[0]:
                continue
            stack = [[r, c, 0]]
            visited.add((r, c))
            while stack:
                if len(stack) == len(word):
                    return [(fr, fc) for fr, fc, _ in stack]
                frame = stack[-1]
                fr, fc, d = frame
                if d == len(DIRECTIONS):
                    visited.remove((fr, fc))
                    stack.pop()
                    continue
                frame[2] += 1
                nr, nc = fr + DIRECTIONS[d][0], fc + DIRECTIONS[d][1]
                k = len(stack)
                if (0 <= nr < rows and 0 <= nc < cols
                        and (nr, nc) not in visited and grid[nr][nc] == word[k]):
                    visited.add((nr, nc))
                    stack.append([nr, nc, 0])
    return None
