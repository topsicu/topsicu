# Publishing Your `@topsicu` Pixel CRT GitHub Profile

This kit contains everything needed for a **Shiny Chrome Silver CRT & Game Boy** pixelated GitHub profile README.

## 1. Create the Special Profile Repository

1. Go to [github.com/new](https://github.com/new).
2. Set **Repository name** to **`topsicu`** (it must match your exact GitHub username).
3. Set visibility to **Public**.
4. Leave README/gitignore unchecked (you'll push the files from this folder).
5. Click **Create repository**.

## 2. Push This Kit

Run these commands inside this folder (`topsicu-github-profile`):

```bash
git init -b main
git add .
git commit -m "style: switch profile theme to shiny bright silver"
git remote add origin https://github.com/topsicu/topsicu.git
git push -u origin main
```

## 3. Enable & Run the Contribution Snake Workflow

1. On GitHub, open your `topsicu/topsicu` repo → **Settings** → **Actions** → **General**.
2. Under **Workflow permissions**, select **Read and write permissions** and click **Save**.
3. Open the **Actions** tab → click **Generate Contribution Snake** → **Run workflow** → **Run workflow**.
4. Once it finishes (~30s), it creates the `output` branch with `github-contribution-grid-snake-silver.svg`, and the snake automatically renders in your `README.md`. It will then refresh daily at `00:00 UTC`.

## 4. Customizing Your Profile

All text, colors, stats, skills, project descriptions/tags, and socials live in a single `CONFIG` dictionary at the top of [`scripts/generate_assets.py`](./scripts/generate_assets.py).

After editing `CONFIG` (for example, tweaking the 2-line descriptions or tags for **CX86** and **Photoval**, or adjusting your XP bars):

```bash
python scripts/generate_assets.py
```

Open [`preview.html`](./preview.html) in your browser to inspect your changes locally, then commit and push.

## 5. Folder Structure

- `README.md` — Your GitHub profile page markup
- `assets/` — 10 pure-SVG pixel-art & animated CRT components (no external fonts or scripts)
- `.github/workflows/snake.yml` — Daily GitHub Action for the chrome silver contribution snake
- `scripts/generate_assets.py` — Standard-library Python generator for all SVG assets
- `preview.html` — Local dark/light preview matching GitHub's layout
- `SETUP.md` — This guide
