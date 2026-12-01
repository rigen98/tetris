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
- Scoring: 100 / 300 / 500 / 800 × level, back-to-back Tetris bonus, combos, drop points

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
