# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## Not released yet

- Works with a game controller, in the menus and in the games. The part Game
  controller in the help tells what each button does, and so does Controller
  buttons in the Help menu. The keyboard works as before.
- The controller vibrates with what happens in a game. Controller vibration,
  in Settings, turns that off.

## 1.0.0, 29 December 2026

The first version. The automatic tests pass, but blind players have not tested
it yet, and their reports are very welcome.

- The original peg game of lights, with its clock and all eight directions. It
  was a part of LED Solitaire before
- Rectangles up to 10 by 9, three kinds of plus, the French board, a diamond,
  two triangles, a hexagon and a star
- Jumps across the corners, on or off
- Time limits from ten minutes down to one
- Undo, hints and the same board again
- The game says why a move is not allowed
- Speech through JAWS, NVDA, other screen readers or Windows
- Practice, sound lessons and a sound quiz
- Open source under the MIT License
