# web-games
Collection of web games that I built

Play them at https://jvdp-lns.github.io/web-games/

## Publish a game

1. Put the built web export in `games/<name>/`, with its start page at `games/<name>/index.html`.
2. Optionally add `games/<name>/game.json` to set how it is listed:

   ```json
   { "title": "My Game", "description": "One line about it." }
   ```

   Without it, the title comes from the page's `<title>`.
3. Merge to `main`. The dashboard lists the game by itself, most recently updated first.

Godot exports must have thread support turned off, because GitHub Pages can't send the headers that threads need.

## Preview locally

```sh
python3 build.py
python3 -m http.server -d _site
```
