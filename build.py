"""Build the site into _site/: every folder in games/ plus a dashboard listing them."""

import html
import json
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
GAMES = ROOT / "games"
SITE = ROOT / "_site"

NOINDEX = '<meta name="robots" content="noindex">'


def last_updated(folder):
    """When the game was last committed, or now if it hasn't been committed yet."""
    stamp = subprocess.run(
        ["git", "log", "-1", "--format=%ct", "--", str(folder)],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.strip()
    if stamp:
        return datetime.fromtimestamp(int(stamp), timezone.utc)
    return datetime.now(timezone.utc)


def read_game(folder):
    index = folder / "index.html"
    if not index.is_file():
        raise SystemExit(f"games/{folder.name} has no index.html")

    info_file = folder / "game.json"
    info = json.loads(info_file.read_text("utf-8")) if info_file.is_file() else {}

    page_title = re.search(r"<title[^>]*>(.*?)</title>", index.read_text("utf-8"), re.I | re.S)
    title = info.get("title") or (page_title and html.unescape(page_title[1]).strip()) or folder.name
    return {
        "slug": folder.name,
        "title": title,
        "description": info.get("description", ""),
        "updated": last_updated(folder),
    }


def render_game(game):
    description = f"<p>{html.escape(game['description'])}</p>" if game["description"] else ""
    updated = game["updated"]
    return f"""      <li>
        <a href="games/{quote(game['slug'])}/">
          <h2>{html.escape(game['title'])}</h2>
          {description}
          <time datetime="{updated.isoformat()}">Updated {updated.day} {updated:%b %Y}</time>
        </a>
      </li>"""


def main():
    folders = [f for f in GAMES.iterdir() if f.is_dir() and not f.name.startswith(".")]
    games = sorted(map(read_game, folders), key=lambda g: g["updated"], reverse=True)

    if games:
        listing = "<ul>\n" + "\n".join(map(render_game, games)) + "\n    </ul>"
    else:
        listing = '<p class="empty">No games published yet.</p>'

    shutil.rmtree(SITE, ignore_errors=True)
    shutil.copytree(GAMES, SITE / "games", ignore=shutil.ignore_patterns(".gitkeep"))

    # Game pages should stay out of search results too, not only the dashboard.
    for game in games:
        page = SITE / "games" / game["slug"] / "index.html"
        text = page.read_text("utf-8")
        page.write_text(re.sub(r"<head\b[^>]*>", lambda m: m[0] + NOINDEX, text, count=1, flags=re.I), "utf-8")

    template = (ROOT / "dashboard.html").read_text("utf-8")
    (SITE / "index.html").write_text(template.replace("{{games}}", listing), "utf-8")
    print(f"Built {len(games)} game(s): {', '.join(g['slug'] for g in games) or 'none'}")


if __name__ == "__main__":
    main()
