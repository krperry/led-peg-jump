# Research

The game that Play starts is Grandstand's Electronic Solitaire. This says what
is known about it, how it was found, and what is a guess. It is the game with
pegs, not the one with cards, so here it is called Peg Jump.

## Sources

Read in December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Grandstand-Solitaire)
- Peg solitaire on [Wikipedia](https://en.wikipedia.org/wiki/Peg_solitaire),
  for the well-known boards
- George Bell, [Diagonal Peg Solitaire](https://arxiv.org/abs/math/0606122),
  on jumps across the corners, and [Solving Triangular Peg
  Solitaire](https://arxiv.org/abs/math/0703865)
- John Beasley, [Solitaire: Recent
  Developments](https://arxiv.org/abs/0811.0851), on Wiegleb's board and its
  smaller relative

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Field | 30 red lights in 6 columns, A to F, and 5 rows, 1 to 5 | manual |
| Start | 29 lights and one hole | manual |
| Buttons | A to F, 1 to 5, reset, and eight around a circle for the ways | manual |
| Jump | in all eight directions, over a light into a hole | manual |
| Clock | two digits, counts up to 99, and then the game is over | manual |
| Switch | amateur or professional, where the clock runs faster | manual |
| Year | about 1980 | guess from its looks |

## Guesses and choices

- How long a unit of the clock is. Here it is 8 seconds, or 4 for
  professionals.
- Where the first hole is. Here it can be anywhere. A search found a solution
  for each of the 30 places.
- What happens when no light can jump. The manual only knows the end by the
  clock. Here the game ends at once.
- The error message and all sounds

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- A setting that turns the clock off
- The keys L, H, M and T

## The extended boards

| Board | Where it comes from |
|---|---|
| Plus | the English board, 33 places |
| Big plus | Wiegleb's board of 1779, 45 places |
| Uneven plus | the board between those two, 39 places |
| French board | the European board, 37 places |
| Diamond | an old French board, 41 places |
| Triangle | the well-known board with 15 places |
| Rectangles, big triangle, hexagon, star | made for this game |

One light cannot be left from every first hole. `make_solutions.py` looked for
a solution for each hole of each board. The game only starts with holes for
which it found one, and `tests/solutions.json` has them all. With jumps across
the corners that is every hole. With straight jumps it is not so on the 8 by 7
rectangle, the French board, the diamond, the big triangle, the hexagon and
the star. A search that finds nothing is no proof that there is nothing.

A hint comes from a short search. It says how few lights the best way that it
found can leave, which may not be the fewest that is possible.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
