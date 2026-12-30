"""The extended boards: shapes, solutions, options, undo and hints."""
import json

import pygame
import pytest
from helpers import ROOT, heard, make_app, run_for

import extended
from boards import (COLUMNS, RECTANGLES, ROWS, SHAPES, WAYS, place_name,
                    place_of)
from classic import NO_CLOCK, PegGame
from extended import CORNERS, HINTS, HOLE, LIMIT, SIZE, UNDO
from handheld import DIRECTIONS
from main import BOARDS
from players import OVER
from solver import Solver

SOLUTIONS = json.loads((ROOT / "tests" / "solutions.json").read_text())
ALL = {**RECTANGLES, **SHAPES}
MODES = [(name, corners) for name, board in ALL.items()
         for corners in ((False,) if board.six else (False, True))]
KEYS = {way: key for key, way in DIRECTIONS.items()}
NAMES = dict(zip("89632147", WAYS))


def solution(name, corners, hole):
    text = SOLUTIONS[f"{name}, corners" if corners else name][
        place_name(hole)]
    return [(place_of(part), NAMES[part[2]]) for part in text.split()]


def make(name="Plus", corners=False, **more):
    return PegGame(1, NO_CLOCK, ALL[name], corners, **more)


def jump(game, place, way):
    game.letter(place[0])
    game.number(place[1])
    good = game.go(way)
    while game.moving:
        game.update(0.05)
    return good


@pytest.mark.parametrize("name, count", [
    ("6 by 5", 30), ("10 by 9", 90), ("Plus", 33), ("Big plus", 45),
    ("Uneven plus", 39), ("French board", 37), ("Diamond", 41),
    ("Triangle", 15), ("Big triangle", 28), ("Hexagon", 37), ("Star", 13)])
def test_the_shapes(name, count):
    board = ALL[name]
    assert len(set(board.places)) == count
    assert board.wide <= len(COLUMNS) and board.high <= len(ROWS)
    for y in range(board.high):          # shape_text() needs whole rows
        row = [x for x, other in board.places if other == y]
        assert row == list(range(row[0], row[-1] + 1))


@pytest.mark.parametrize("name, corners", MODES)
def test_every_first_hole_can_be_solved(name, corners):
    """Every game that is dealt can end with one light."""
    board = ALL[name]
    holes = board.first_holes(corners)
    assert board.usual_hole(corners) in holes
    for hole in holes:
        game = make(name, corners, hole=hole)
        game.pace = 0.01
        assert len(game.dots) == len(board.places) - 1
        for place, way in solution(name, corners, hole):
            assert jump(game, place, way), (name, hole, place, way)
        assert game.state == OVER and len(game.dots) == 1


def test_a_new_hole_is_always_one_that_can_be_solved():
    for name, corners in MODES:
        good = set(ALL[name].first_holes(corners))
        assert {PegGame(seed, NO_CLOCK, ALL[name], corners).hole
                for seed in range(60)} <= good


def test_jumps_across_the_corners_can_be_off():
    game = make("Plus", hole=(3, 3))
    assert set(game.all_moves()) == {(3, 1), (1, 3), (5, 3), (3, 5)}
    game = make("Plus", True, hole=(2, 2))
    assert (4, 4) in game.all_moves()
    assert not make("Plus", hole=(2, 2)).ways((4, 4))


def test_a_triangle_has_six_ways():
    game = make("Triangle", hole=(0, 0))
    assert game.all_moves() == {(0, 2): ["up right"], (2, 2): ["up left"]}
    assert not jump(game, (0, 2), "up")
    assert ("error", "no such way", (0, 2)) in game.events
    assert jump(game, (2, 2), "up left") and (1, 1) not in game.dots


def test_undo_goes_back_to_the_start():
    game = make(undo=True, hole=(3, 3))
    start = set(game.dots)
    path = solution("Plus", False, (3, 3))[:12]
    for place, way in path:
        jump(game, place, way)
    for _ in path:
        game.undo()
    assert game.dots == start and game.helped and game.jumps == 0
    game.take_events()
    game.undo()
    assert game.take_events() == [("no undo", False)]


def test_stuck_with_undo_is_not_the_end():
    game = make(undo=True, limit=60)
    game.dots = {(3, 0), (3, 1), (0, 3)}
    jump(game, (3, 0), "down")
    assert game.stuck and game.state == "play"
    before = game.time
    game.update(5)
    assert game.time == before           # the time stands still
    game.undo()
    assert not game.stuck and len(game.dots) == 3


def test_the_solver_only_makes_real_jumps():
    for name, corners in MODES:
        game = make(name, corners)
        path = Solver(ALL[name], corners).search(game.dots, 5)
        game.pace = 0.01
        for place, way in path:
            assert jump(game, place, way)


# ---- in the app ----------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


@pytest.mark.parametrize("line", BOARDS)
def test_every_board_plays_asks_and_draws(app, line):
    app.start_play(line, 1)
    assert "1 hole" in app.spoken[-1] and "places" in app.spoken[-1]
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 8
    app.draw()
    app.now.try_out()
    run_for(app, 1, 0.05)
    assert "left" in app.spoken[-1] and heard(app, "jump")
    for contrast in ("on", "off"):
        app.set_option("High contrast", contrast)
        app.draw()


def test_the_largest_board_uses_all_its_letters(app):
    """H, I and J are columns here, not questions."""
    app.chosen.update({SIZE: "10 by 9", HOLE: "a new one each time"})
    app.start_play("Rectangle", 5)
    for x, y in app.game.board.places:
        app.key(pygame.K_a + x)
        app.key(pygame.K_1 + y)
        assert place_name((x, y)) in app.spoken[-1]
    app.key(pygame.K_s)
    assert "Rows 1 to 9: A to J." in app.spoken[-1]
    assert "90 places" in app.spoken[-1]


def test_places_that_are_not_there(app):
    app.start_play("Plus", 1)
    app.key(pygame.K_a)
    app.key(pygame.K_1)
    assert "A1 is not on this board" in app.spoken[-1]
    app.key(pygame.K_h)
    assert "last column is G" in app.spoken[-1]
    app.key(pygame.K_9)
    assert "last row is 7" in app.spoken[-1]
    app.key(pygame.K_s)
    assert "Rows 1 to 2: C to E. Rows 3 to 5: A to G." in app.spoken[-1]


def test_the_corners_option(app):
    for value, line, corners in (
            ("by the board", "Rectangle", True), ("off", "Rectangle", False),
            ("by the board", "Plus", False), ("on", "Plus", True),
            ("on", "Triangle", False)):
        app.chosen[CORNERS] = value
        app.start_play(line, 1)
        assert app.game.corners == corners
    app.chosen[CORNERS] = "off"
    app.start_play("Rectangle", 1)
    place = next(iter(app.game.all_moves()))
    app.key(pygame.K_a + place[0])
    app.key(pygame.K_1 + place[1])
    app.key(pygame.K_HOME)
    assert "do not jump across the corners" in app.spoken[-1]


def test_a_time_limit(app):
    app.chosen[LIMIT] = "1 minute"
    app.start_play("Plus", 1)
    app.key(pygame.K_t)
    assert "1 minute to go" in app.spoken[-1]
    app.draw()
    run_for(app, 31, 0.1)
    assert "30 seconds left" in " ".join(app.spoken)
    run_for(app, 31, 0.1)
    assert app.game.state == OVER and "The time is over" in app.spoken[-1]


def test_a_perfect_game_and_its_record(app):
    app.start_play("Plus", 1)
    app.game.pace = 0.01
    game, path = app.game, Solver(SHAPES["Plus"], False)
    steps = next(way for seed in range(60) if len(
        way := path.search(game.dots, 400, seed)) == 31
        and place_after(game, way) == game.hole)
    for place, way in steps:
        app.key(pygame.K_a + place[0])
        app.key(pygame.K_1 + place[1])
        app.key(KEYS[way])
        run_for(app, 0.05)
    run_for(app, 2, 0.05)
    assert "perfect" in app.spoken[-1] and app.records == {"Plus": 1}
    app.open_page("High scores")
    assert "Plus with straight jumps: lights left, 1" in app.page_items()


def place_after(game, steps):
    place, way = steps[-1]
    return game.after(place, way, 2)


def finish_badly(app):
    app.game.dots = {(3, 0), (3, 1), (0, 3)}
    for key in (pygame.K_d, pygame.K_1, pygame.K_DOWN):
        app.key(key)
    run_for(app, 2, 0.05)


def test_help_gives_no_record(app):
    app.start_play("Plus", 1)
    finish_badly(app)
    assert "U takes a jump back" in app.spoken[-1]
    assert app.records == {"Plus": 2}
    app.records.clear()
    app.start_play("Plus", 1)
    app.now.try_out()
    run_for(app, 1, 0.05)
    app.key(pygame.K_u)
    run_for(app, 1, 0.05)
    assert "Taken back" in app.spoken[-1]
    finish_badly(app)
    app.start_play("Plus with help", 1)
    finish_badly(app)
    assert not app.records


def test_undo_and_hints_can_be_off(app):
    app.chosen.update({UNDO: "off", HINTS: "off"})
    app.start_play("Plus", 1)
    app.key(pygame.K_u)
    assert "Undo is off" in app.spoken[-1]
    app.key(pygame.K_k)
    assert "Hints are off" in app.spoken[-1]
    finish_badly(app)
    assert app.game.state == OVER


def test_a_hint_leads_to_one_light(app):
    app.start_play("Triangle with help", 1)
    app.game.AT_ONCE = True
    app.key(pygame.K_k)
    run_for(app, 1, 0.05)
    assert "a single light can be left" in app.spoken[-1]
    assert "could jump" in app.spoken[-1]


def test_the_same_board_again(app):
    app.chosen[HOLE] = "a new one each time"
    app.start_play("Rectangle", 4)
    start = set(app.game.dots)
    app.now.try_out()
    run_for(app, 1, 0.05)
    assert app.game.dots != start
    app.key(pygame.K_x)
    assert app.game.dots == start and app.game.jumps == 0


def test_the_mouse_can_play_every_board(app):
    from panel import BOARD
    for line in BOARDS:
        app.chosen[SIZE] = "10 by 9"
        app.start_play(line, 1)
        app.draw()
        keys = {key for _, key in app.panel.hot}
        board = app.game.board
        assert {pygame.K_a + x for x in range(board.wide)} <= keys
        assert {pygame.K_1 + y for y in range(board.high)} <= keys
        assert {KEYS[way] for way in app.game.directions} <= keys
        assert all(BOARD.contains(box) for box, _ in app.panel.hot)
        boxes = [box for box, _ in app.panel.hot]
        assert not any(a.colliderect(b) for i, a in enumerate(boxes)
                       for b in boxes[:i])


def test_every_record_has_words():
    names = {extended.record_name(ALL[name], corners)
             for name, corners in MODES}
    assert names == set(extended.records())
