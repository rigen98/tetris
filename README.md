# Tetris

An offline Tetris game for any browser, on computer or phone. Everything is drawn with code: no images, fonts or internet needed to play.

## Play

Open the hosted page once, then add it to your home screen:

- **iPhone (Safari):** Share → Add to Home Screen
- **Android (Chrome):** ⋮ → Add to Home screen / Install app

After the first visit it works with no internet.

## Features

- Levels go up every 10 lines; speed tops out at level 10 and the run continues until the stack reaches the top
- Top-10 high score table, saved on the device
- Hold, next-3 preview, ghost piece, standard rotation with wall kicks, lock delay
- Special moves with their own labels and sounds: T-spins (T-Spin, Single, Double, Triple and Minis), L / J / S / Z / I spins, Tetris, back-to-back chains, combos and Perfect Clears

## Scoring

All points are multiplied by the level before the clear.

| Move | Points |
|---|---|
| Single / Double / Triple / Tetris | 100 / 300 / 500 / 800 |
| T-Spin (no lines) / Single / Double / Triple | 400 / 800 / 1,200 / 1,600 |
| Mini T-Spin (no lines) / Single / Double | 100 / 200 / 400 |
| L / J / S / Z / I spin | same as a normal clear, but keeps back-to-back going |
| Back-to-back Tetris or T-Spin clear | × 1.5 |
| Perfect Clear (board empty) Single / Double / Triple / Tetris | + 800 / 1,200 / 1,800 / 2,000 (3,200 for a back-to-back Tetris) |
| Combo (clears on consecutive pieces) | + 50 × combo count |
| Soft drop / hard drop | 1 / 2 per row |

**Back-to-back:** Tetrises, T-spin clears, other-piece spin clears and Perfect Clears form a chain. A normal Single, Double or Triple breaks it; placing a piece without clearing does not.

**How spins are detected:** the piece's last move must be a rotation.
- **T-spin:** at least 3 of the 4 corners around the T's centre are filled (walls and floor count). It is a full T-spin when both corners on the side the T points to are filled, or when the rotation needed the last wall-kick test; otherwise it is a Mini.
- **L / J / S / Z / I spin:** the piece cannot move left, right or up after rotating.

## Controls

| | Keyboard | Phone |
|---|---|---|
| Move | A / D or ← → | ◀ ▶ (left thumb) |
| Rotate right | W / ↑ / X | top button (left thumb) |
| Rotate left | S / Z | bottom button (left thumb) |
| Move down | ↓ | DOWN (right thumb) |
| Drop | Space | DROP (right thumb) |
| Hold | C / Shift | HOLD (right thumb) |
| Pause | P / Esc | pause button |

On the board you can also tap to rotate, drag to move, flick down to drop and flick up to hold.

## Files

- `index.html`: the whole game
- `sw.js`: offline support
- `manifest.webmanifest` and `*.png`: app name and icons (drawn by `make_icons.py`)

## Hosting with GitHub Pages

Settings → Pages → Source: *Deploy from a branch* → Branch: `main`, folder `/ (root)` → Save. The game appears at `https://<your-username>.github.io/<repo-name>/` within a minute or two.
