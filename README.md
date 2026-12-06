# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/prisma-ui/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/prisma-ui/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for the make.fun
[Strongest Checkers Engine in 4 KB](https://make.fun/bounty/tiny-checkers-01-run-20261201)
bounty. `main.py` is the whole engine: it plays the house ladder
through the env, one game after another.

## How it plays

- **Rules**: English draughts as OpenSpiel plays them — compulsory
  captures, multi-jumps with the same piece, crowning ends the move,
  no move loses, 40 plies without a capture draws, 400 plies caps a game.
- **Search**: negamax alpha-beta with a transposition table, capture
  quiescence (leaves never hold a forced capture), and iterative
  deepening to a **fixed node budget** — never a clock, so a replay
  plays the same moves.
- **Evaluation**: material (man 100, king 160), piece-square terms for
  advancement and centralisation, and a term that makes the side ahead
  in material more ahead as pieces come off.
- **Move choice**: a lone legal move is played at once; otherwise the
  deepest completed iteration's move stands.

## Files

- `main.py` — the engine (≤ 4,096 bytes, standard library only)
- `LICENSE` — MIT
