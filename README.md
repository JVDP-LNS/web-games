# web-games
Collection of web games that I built

Play them at https://jvdp-lns.github.io/web-games/

## Publish a game

1. Put the built web export in `games/<name>/`, with its start page at `games/<name>/index.html`. Use lowercase letters, digits and hyphens for the name.
2. Optionally add a title, description and update date for it in `_data/games.yml`. Without them, the folder name is shown.
3. Merge to `main`. GitHub Pages rebuilds the site, and the dashboard lists the game by itself.

For Godot exports:

- Turn thread support off, because GitHub Pages can't send the headers that threads need.
- Add `<meta name="robots" content="noindex">` to the export's Head Include option to keep the game out of search results. The dashboard already has it.
