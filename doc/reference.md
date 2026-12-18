# Project Reference: Logic Behind Each Step

This document explains why each step, command, file and package exists.

---

## Phase 1: Start the waits

| Step | Why |
| --- | --- |
| Create a developer app | The export only contains track and artist names and URIs. The API adds metadata (genres, album, release date, popularity, images). The API requires a registered app. |
| Redirect URI `http://127.0.0.1:8888/callback` | Used by OAuth: after you log in, Spotify sends the token back to this address. Spotify no longer accepts `localhost`, only the loopback IP. It must match exactly in the dashboard and in `.env`. |
| Password manager for the secret | The secret gives access to your app. It must never be stored in Git, so it needs a safe home outside the repo. |

---

## Phase 2: Tools

| Tool | Why |
| --- | --- |
| Python 3.10+ | Language for extraction and transformation. 3.10+ is required by current pandas and pyarrow versions. |
| Add to PATH | Lets you type `python` in any terminal. Without it, Windows can't find the executable. |
| Disable Store aliases | Windows ships fake `python.exe` shortcuts that open the Microsoft Store. They take priority over the real install and cause "python not found" confusion. |
| Git | Version control: tracks every change, lets you undo, and syncs with GitHub as an off-device backup. |
| `git config user.name/email` | Every commit is stamped with an author. Use your personal email so the work isn't linked to your employer. |
| VS Code + Python/Jupyter extensions | One editor for scripts, notebooks, the terminal and Git. The extensions add interpreter selection, debugging and notebook support. |
| GitHub Desktop (optional) | A visual alternative to Git commands. Same result. |
| Power BI Desktop + PBIP preview | PBIP saves the report as text files (JSON/TMDL) instead of one binary `.pbix`, so Git can track and compare report changes. |
| `Set-ExecutionPolicy RemoteSigned` | Windows blocks PowerShell scripts by default, including `.venv\Scripts\Activate.ps1`. `RemoteSigned` allows local scripts but still blocks unsigned downloaded ones. `-Scope CurrentUser` avoids needing admin rights. |
| `python --version; git --version` | A quick check that both tools are installed and on PATH. `;` chains commands in Windows PowerShell 5.1, which doesn't support `&&`. |

---

## Phase 3: Repository setup

### Repo creation

| Choice | Why |
| --- | --- |
| Private repo | Listening history is personal data. Private repos are free and only visible to you and invited collaborators. |
| Personal GitHub account | Keeps the project separate from employer accounts and policies. |
| README template | GitHub shows it on the repo homepage. It's the project's front page. |
| MIT license | A permissive license, in case you make the repo public later. Without a license, nobody can legally reuse the code. |
| Python `.gitignore` template | A starting point covering common Python clutter. |

### Clone location

| Choice | Why |
| --- | --- |
| `C:\dev\...` (outside OneDrive or Google Drive) | Sync clients also sync the `.git` folder, which can lock files, create conflicting copies and corrupt the repo. Git is already the backup for code. |
| `git clone <url>` | Downloads the repo, sets GitHub as the `origin` remote and creates a local working copy. |

### Folder script

```powershell
$folders = "src","notebooks","data/raw","data/processed","data/sample","powerbi","theme","docs/images"
foreach ($f in $folders) {
    New-Item -ItemType Directory -Force -Path $f | Out-Null
    New-Item -ItemType File -Force -Path "$f/.gitkeep" | Out-Null
}
```

| Part | Why |
| --- | --- |
| `$folders = ...` | A list of the folders to create. |
| `foreach` | Loops through each folder. |
| `New-Item -ItemType Directory` | Creates the folder. |
| `-Force` | No error if the folder already exists, so the script is safe to rerun. |
| `New-Item -ItemType File ... .gitkeep` | Git doesn't track empty folders. A placeholder file makes the folder appear on GitHub. |
| `| Out-Null` | Hides the output to keep the terminal clean. |

### Folder purposes

| Folder | Why it exists |
| --- | --- |
| `src/` | Reusable Python scripts, separate from exploration. |
| `notebooks/` | Ad hoc exploration. Kept apart so production logic lives in scripts. |
| `data/raw/` | Untouched source data. Never edited, so you can always rebuild from it. |
| `data/processed/` | Script outputs. Disposable, because they can be regenerated. |
| `data/sample/` | A small anonymised dataset, so the repo works for others without your personal data. |
| `powerbi/` | The PBIP report and semantic model. |
| `theme/` | Colour scheme assets, reusable across reports. |
| `docs/` | Technical documentation, kept out of the README to keep it short. |

### .gitignore rules

| Rule | Why |
| --- | --- |
| `data/raw/*`, `data/processed/*` | Personal data stays off GitHub. `*` ignores the contents, not the folder itself. |
| `!data/raw/.gitkeep`, `!data/processed/.gitkeep` | `!` is an exception: keep the placeholder so the folder structure survives. |
| `.env` | Contains real secrets. |
| `.cache` | spotipy stores your OAuth access/refresh token here. Leaking it gives access to your Spotify account. |
| `*.pbix` | A binary file that Git can't compare, and it may embed data. PBIP replaces it. |
| `**/.pbi/localSettings.json` | Machine-specific Power BI settings, not project logic. |
| `**/.pbi/cache.abf` | A cached copy of the model data. It's large and contains your data. |
| `__pycache__/` | Compiled Python bytecode, regenerated automatically. |
| `.venv/` | The virtual environment: large, machine-specific, rebuilt from `requirements.txt`. |
| `.ipynb_checkpoints/` | Jupyter autosave copies. |
| `.vscode/` | Personal editor settings. |

Note: `.gitignore` only affects untracked files. Anything already committed needs `git rm --cached <file>`.

### requirements.txt

| Package | Why |
| --- | --- |
| `spotipy` | Python wrapper for the Spotify Web API. Handles OAuth, token refresh, pagination and rate limits. |
| `pandas` | DataFrames for loading JSON, cleaning, joining and aggregating. |
| `pyarrow` | Engine that lets pandas write and read Parquet. |
| `python-dotenv` | Loads `.env` values into environment variables, so secrets stay out of code. |
| `jupyter` | Runs `exploration.ipynb`. |
| `matplotlib` | Basic plotting during exploration. |
| `seaborn` | Nicer statistical plots on top of matplotlib. |
| `>=` versions | Sets a minimum known-working version while allowing updates. Use `==` (pinning) for exact reproducibility. |

### .env and .env.example

| Item | Why |
| --- | --- |
| `.env` | Real values, local only. Code reads from it, so secrets never appear in scripts. |
| `.env.example` | Committed template: shows which variables are needed without exposing values. |
| `Copy-Item .env.example .env` | Creates the real file from the template, so no variable is forgotten. |
| `DATA_*_DIR` variables | Paths differ per machine (local vs cloud folder). Changing `.env` avoids editing code. |

### Virtual environment

```powershell
python -m venv .venv; .venv\Scripts\Activate.ps1; pip install -r requirements.txt
```

| Part | Why |
| --- | --- |
| `python -m venv .venv` | Creates an isolated Python install for this project, so package versions don't clash with other projects. |
| `.venv` (leading dot) | A convention: VS Code detects it automatically, and the dot sorts it as a hidden or system folder. |
| `.venv\Scripts\Activate.ps1` | Switches the terminal to the project's Python and pip. Shown by the `(.venv)` prompt. Needed in every new terminal. |
| `pip install -r requirements.txt` | Installs all listed packages into `.venv` only. |
| `python -m pip install --upgrade pip` | Optional: a newer pip resolves dependencies more reliably. |
| Select Interpreter in VS Code | VS Code then runs, debugs and lints with `.venv`, and auto-activates it in new terminals. |

### First commit

| Command | Why |
| --- | --- |
| `git status` | Shows what will be committed. The safety check that no data or secrets slip in. |
| `git add .` | Stages all changes (respecting `.gitignore`). |
| `git commit -m "..."` | Saves a snapshot locally with a description. |
| `git push` | Uploads commits to GitHub, the off-device backup. |

---

## Phase 4: Build while waiting

| Step | Why |
| --- | --- |
| `config.py` | One place for settings. Other scripts import from it instead of each reading `.env`, which avoids duplication and typos. |
| `test_connection.py` with scope `user-top-read` | Proves authentication works before the export arrives. Top artists only need this one permission (least privilege). |
| Palette (primary, background, accents, text) | Power BI themes need a consistent set: data colours for series, plus background and text colours. |
| WCAG contrast 4.5:1 | The accessibility minimum for normal text, so labels stay readable on a dark background. |
| `spotify_theme.json` | Power BI's theme format. Applies colours and fonts to every visual at once instead of formatting each manually. |
| `palette.png` | A visual reference for the README and docs. |
| `docs/theme.md` | Records why colours were chosen, so changes stay consistent. |
| Star schema | One fact table (events) surrounded by dimensions (descriptions). It's Power BI's preferred model: simpler DAX, faster queries, clear filters. |
| `fact_streams` (one row per play) | The lowest grain. Any aggregate (per day, artist or hour) can be derived from it. |
| `dim_date`, `dim_time` | Enable time intelligence (YoY, monthly trends) and hour-of-day analysis. Power BI needs a proper date table. |
| `dim_track`, `dim_artist`, `dim_album` | Avoid repeating names and metadata on every stream row, and enable slicing by attributes. |
| `dim_platform` | Device and platform analysis (phone vs desktop vs web). |
| `architecture.md` | Explains the data flow to anyone (including future you). |
| `decisions.md` | Captures why choices were made, so they aren't reopened later. |

---

## Phase 5: When the export arrives

| Step | Why |
| --- | --- |
| Unzip into `data/raw/` | Scripts look there by convention (via `.env`). |
| Keep the original zip in cloud storage | Raw data isn't in Git, so it needs its own backup. Everything else can be rebuilt from it. |
| Exploration notebook first | Understand the real structure (columns, nulls, date range, podcasts mixed with music) before writing production logic. |
| Clear notebook outputs | Outputs embed your data and images in the `.ipynb`, which would leak personal data and bloat the diffs. |
| `extract.py`: read all `Streaming_History_Audio_*.json` | The export is split into multiple files by size or year. All of them must be combined. |
| Enrich via API in batches | The API accepts up to 50 IDs per call. Batching avoids rate limits and is much faster. |
| Cache API responses in `data/raw/api/` | Avoids re-calling the API on every run. Speeds up development and protects against rate limits. |
| `transform.py`: remove very short plays | Plays of a few seconds are usually skips or accidental, and would inflate stream counts. Choose a threshold such as 30 seconds and document it. |
| Convert to local time | Export timestamps are in UTC. Hour-of-day analysis would be wrong otherwise. |
| Drop `ip_addr` and other sensitive fields | Not needed for the analysis, and they are personal data. Data minimisation. |
| Parquet output | Columnar, compressed, keeps data types (dates stay dates), and loads faster than CSV in Power BI. |
| `python src/extract.py; python src/transform.py` | Runs the pipeline in order. Extract must finish before transform. |
| `DataFolder` parameter | One place to switch the data location (local, cloud, sample) without editing every query. Makes the report portable. |
| `Parquet.Document(File.Contents(...))` | The Power Query M functions that read a Parquet file from a path. |
| Relationships and marking the date table | Lets filters flow from dimensions to the fact table, and enables DAX time intelligence. |
| DAX measures | Defined once in the model and reused in every visual. Consistent definitions, for example Skip Rate = skipped plays / total plays. |
| Report pages | Each page answers one question area, which keeps the visuals focused. |
| Save as PBIP | Text-based files that Git can track. The cache and local settings are excluded by `.gitignore`. |
| `create_sample.py` | Lets others (or a portfolio reviewer) run the project without your data. Anonymise by removing sensitive fields and shifting or sampling dates. |
| Test with `DataFolder` set to `data/sample` | Proves the sample actually works with the report. |
| `data_dictionary.md` | Defines every column, so measures and visuals are interpreted correctly. |
| Screenshots and insights in the README | Shows the result without anyone opening Power BI. |
| Remove unneeded `.gitkeep` files | Placeholders are only needed while a folder is empty. Keep them in the data folders, because their contents stay ignored. |

---

## Phase 6: Publish and maintain

| Step | Why |
| --- | --- |
| Publish to the Power BI Service | Lets you share the report and view it in a browser or on mobile. |
| Personal gateway vs Azure Blob | The Service can't read local files directly. A gateway bridges your PC (which must be on), while Azure Blob is reachable from the cloud with no gateway. |
| GitHub Actions scheduled job | Automates collecting new plays. The API's recently-played endpoint only returns the last 50, so frequent runs prevent gaps. |
| `git tag v1.0; git push --tags` | Marks a stable version you can return to or reference. |
| Re-request the export periodically | The API can't backfill history. Only the export gives complete data. |

---

## Daily workflow logic

| Command | Why |
| --- | --- |
| `cd C:\dev\spotify-music-analysis` | Git and the scripts work relative to the repo root. |
| `.venv\Scripts\Activate.ps1` | Uses the project's Python and packages. |
| `git pull` | Gets changes made on another device or on github.com, which avoids conflicts. |
| `git status` | Checks what changed and that no secrets or data are included. |
| `git add .` | Stages the changes. |
| `git commit -m "..."` | Saves a snapshot with a meaningful message. Small, frequent commits are easier to undo. |
| `git push` | Backs up to GitHub. Do it at the end of every session. |

---

## Common errors

| Error | Cause | Fix |
| --- | --- | --- |
| `python is not recognized` | Python is not installed or not on PATH | Reinstall with PATH ticked, disable Store aliases, restart VS Code |
| `running scripts is disabled` | PowerShell execution policy | `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` |
| `'&&' is not a valid statement separator` | Windows PowerShell 5.1 | Use `;` instead |
| `fatal: not a git repository` | Wrong folder | `cd` into the repo root |
| `INVALID_CLIENT: Invalid redirect URI` | Redirect URI mismatch | Make the dashboard and `.env` match exactly |
| `403` on audio features | Spotify restricted this endpoint for new apps | Use track, artist and genre data instead |
