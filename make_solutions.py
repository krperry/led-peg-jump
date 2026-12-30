"""Finds a solution for every board and every first hole.

    uv run make_solutions.py

It writes tests/solutions.json, which the tests play through, and prints the
first holes for which it found none. Those belong in boards.py, as never. With
jumps across the corners there are none. It uses most of the processor for about a minute.
"""
import json
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from boards import RECTANGLES, SHAPES, WAYS, place_name
from solver import Solver

BOARDS = {**RECTANGLES, **SHAPES}
CODES = dict(zip(WAYS, "89632147"))          # like the keys of a number pad


def solve(job) -> str:
    """Such as "C14": C1 jumps left. Nothing if one light cannot be left."""
    name, corners, hole = job
    board = BOARDS[name]
    solver, lights = Solver(board, corners), set(board.places) - {hole}
    for seed, width in enumerate((50, 100, 200, 400, 800, 1500)):
        path = solver.search(lights, width, seed)
        if len(lights) - len(path) == 1:
            return " ".join(place_name(p) + CODES[way] for p, way in path)
    return ""


def main() -> None:
    jobs = [(name, corners, hole) for name, board in BOARDS.items()
            for corners in ((False,) if board.six else (False, True))
            for hole in board.places]
    found: dict[str, dict[str, str]] = {}
    never: dict[str, list[str]] = {}
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 4) * 2 // 3)) as pool:
        for (name, corners, hole), path in zip(
                jobs, pool.map(solve, jobs, chunksize=4)):
            key = f"{name}, corners" if corners else name
            if path:
                found.setdefault(key, {})[place_name(hole)] = path
            else:
                never.setdefault(key, []).append(place_name(hole))
    Path(__file__).with_name("tests").joinpath("solutions.json").write_text(
        json.dumps(found, indent=0) + "\n", encoding="utf-8", newline="\n")
    for key, holes in never.items():
        print(f"{key}: {' '.join(holes)}")


if __name__ == "__main__":
    main()
