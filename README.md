# LED Peg Jump

Grandstand's Electronic Solitaire of about 1980, made again for blind and
sighted players. 29 lights jump over each other until one is left. You can
play it entirely by ear. Sighted players get the red lights and round buttons
of the original. Both play the same game by the same rules.

The extended games have other boards: rectangles up to 10 by 9, the plus, the
French board, a diamond, triangles, a hexagon and a star. They can have a time
limit, and jumps across the corners can be on or off.

Play starts the original. To play on the other boards, set Game type in the
main menu to extended. For solitaire with cards, see [LED
Solitaire](https://github.com/krperry/led-solitaire).

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-peg-jump/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays Grandstand's Electronic Solitaire, a peg game of lights from about
1980. There are six columns, A to F, and five rows, 1 to 5. 29 lights are on,
and one place is a hole.

A light jumps over a light beside it, into a hole right behind it. The light
in the middle goes out. It can jump up, down, left, right and across the
corners. Try to leave a single light.

Press the letter and the number of a light, in any order. It blinks. Then
press an arrow key for the way to jump. Home, Page Up, End and Page Down jump
across the corners.

The clock counts to 99, and then the game is over. With the professional
setting it runs twice as fast. You can also turn it off.

L reads all lights, row by row. H or O tells the holes. M tells which lights
can jump, and T the time and how many lights are left.

| Key | What it does |
|---|---|
| A to F and 1 to 5 | Choose a light |
| Arrow keys | Jump up, down, left or right |
| Home, Page Up, End, Page Down | Jump across the corners |
| L | The lights, row by row |
| H or O | The holes |
| M | The lights that can jump |
| T | The time, and how many are left |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys in
the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Clock:** amateur; professional; off. At first amateur. In the original:
  how fast it counts to 99. Off means that you have all the time.

### The extended games

- **Rectangle:** like the original, in five sizes up to 10 by 9
- **Plus:** the English board, 33 places
- **Big plus:** with longer arms, 45 places
- **Uneven plus:** two long arms and two short ones, 39 places
- **French board:** a plus with its corners filled in, 37 places
- **Diamond:** 41 places
- **Triangle:** 15 places, and a short game
- **Big triangle:** 28 places
- **Hexagon:** 37 places
- **Star:** six points and only 13 places

Options:

- **Size of the rectangle:** 6 by 5; 7 by 6; 8 by 7; 9 by 8; 10 by 9. At first
  7 by 6.
- **Jumps across the corners:** by the board; on; off. At first by the board:
  on for the rectangles and the diamond, off for the others. The triangles,
  the hexagon and the star always have their six ways.
- **Time limit:** off; 10, 5, 3 or 2 minutes; 1 minute. At first off.
- **First hole:** the usual one; a new one each time. At first the usual one.
- **Undo:** on or off. At first on. Can you take jumps back?
- **Hints:** on or off. At first off. Does K tell a jump?
- **Practice:** Triangle with help; Plus with help; Rectangle with help.

## How to play the extended games

The game is the same as the original: jump over a light into a hole, and leave
a single light. But here you choose the board, and there are undo and hints.

The rectangle can be 6 by 5, as in the original, up to 10 by 9, with columns A
to J and rows 1 to 9. The plus is the well-known English board. The big plus
has longer arms. The uneven plus has two long arms and two short ones. The
French board and the diamond are old boards too.

On the triangles, the hexagon and the star, each light touches six others.
There lights jump left, right and across the corners, with Home, Page Up, End
and Page Down, but not straight up or down. In a triangle, row 1 has only A,
row 2 has A and B, and so on.

By the board, lights jump across the corners on the rectangles and the
diamond, and only straight on the others. In the options you can turn this on
or off for all boards but the ones with six ways.

A time limit is set in the options, from ten minutes down to one. The first
hole is always one from which a single light can be left. A perfect game
leaves it where the first hole was.

S tells the shape of the board, and O the holes. L, M and T work as in the
original. U takes a jump back, K gives a hint, and X starts the same board
again. The time goes on. A game with undo or a hint does not count for the
high scores.

| Key | What it does |
|---|---|
| A to J and 1 to 9 | Choose a light |
| Arrow keys | Jump up, down, left or right |
| Home, Page Up, End, Page Down | Jump across the corners |
| S | The shape of the board |
| O | The holes |
| L | The lights, row by row |
| M | The lights that can jump |
| T | The time, and how many are left |
| U | Undo |
| K | Hint |
| X | The same board again |

The high scores keep the fewest lights left on each board. Games with and
without jumps across the corners are kept apart.

## Practice

Practice is in Options, when Game type is extended. Undo and hints are on, and
there is no time limit.

- **Triangle with help:** the smallest one, to begin with
- **Plus with help:** the English board
- **Rectangle with help:** in the size that you chose

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original peg game

| Control | What it does |
| --- | --- |
| Right stick | Go to a light, starting in the middle: left and right for the letter, up and down for the number. |
| Directional pad or left stick | Jump up, down, left or right. |
| Left stick, across a corner | The same, one step across the corner. |
| A | The lights that can jump. |
| X | The lights, row by row. |
| Y | The holes. |
| Left bumper | The time, and how many are left. |

### The extended boards

| Control | What it does |
| --- | --- |
| Right stick | Go to a light, starting in the middle: left and right for the letter, up and down for the number. |
| Directional pad or left stick | Jump up, down, left or right. |
| Left stick, across a corner | The same, one step across the corner. |
| A | The lights that can jump. |
| B | Undo. |
| X | The lights, row by row. |
| Y | The holes. |
| Left bumper | The time, and how many are left. |
| Right bumper | Hint. |
| Left trigger | The shape of the board. |
| Right trigger | The same board again. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Peg Jump`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDPegJumpSetup-<version>.exe` with Inno Setup 6. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `boards.py`: the shapes, and the ways that lights can jump
- `classic.py`: the rules, with no sound, picture or keys
- `solver.py`: looks for good jumps, for the hints and the tests
- `handheld.py`: keys, words, sounds and picture of the original
- `extended.py`: the same for the other boards
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `make_solutions.py`: finds the solutions that the tests play through
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Peg Jump is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Grandstand, and contains no
part of its programs, manuals, recordings or artwork.
