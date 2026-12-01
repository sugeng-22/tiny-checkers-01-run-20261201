[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sugeng-22/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sugeng-22/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine

An original English draughts (8x8 checkers) engine in a single Python file
of at most 4,096 bytes, written for the make.fun **Tiny Checkers**
competition (slug `tiny-checkers-01-run-20261201`).

## How it plays

`main.py` is the whole engine: Python 3.13 standard library only, no other
files, no network beyond the trial environment at `MAKEFUN_ENV_URL`, no
model calls, no clock reads in the search. It plays the trial through the
environment: `POST /game` starts each game, `POST /move` plays until the
game is over, repeating until the trial reports `done`.

## Search

- Negamax alpha-beta with iterative deepening to a **fixed node budget**
  (30,000 nodes per move), so the trial is exactly reproducible: the same
  positions always produce the same moves. No wall clock is ever read.
- Move ordering: transposition-table move first, then captures (most
  valuable victim first), crowning moves, killer moves and a history table.
- A transposition table shared across the whole trial, plus killer and
  history heuristics.
- Quiescence search through forced captures at the leaves (capped), so a
  leaf is never a position with a capture to make.
- A position with a single legal move is played at once, with no search.

## Evaluation

Material (man 100, king 260) plus piece-square terms: an advancement
bonus for men and a centre bonus for men and kings.
In no-men endgames, the side ahead gets a push to centralise its kings
and drive the enemy kings to the edge, converting king-up endings
instead of shuffling into the 40-ply draw.

## Rules implemented

The engine generates its own moves, matching the environment's referee:
compulsory captures, multi-jump sequences that must continue with the same
piece, crowning ending the move (even when the new king could jump on),
men stepping and jumping forward only, kings moving in all four diagonal
directions. Move generation was tested against the environment's own
legal-move lists on 200 live-game positions (zero mismatches), plus
hand-built multi-jump and crowning cases.

## Running it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

It plays the trial to completion, printing the final win/draw/loss tally.

## Licence

MIT — see `LICENSE`.
