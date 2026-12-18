# Command Reference: All Commands by Phase

All commands run in the VS Code terminal (PowerShell) from the repo root unless noted otherwise.
Windows PowerShell 5.1: chain commands with `;` (not `&&`).

---

## Phase 2: Install tools

```powershell
# Check installs
python --version
py --version
git --version
where.exe python

# Configure Git (once per machine)
git config --global user.name "<Your Name>"
git config --global user.email "<your-personal-email>"
git config --global --list

# Allow PowerShell scripts (once per user)
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

# Optional: install PowerShell 7 (enables &&)
winget install Microsoft.PowerShell
```

---

## Phase 3: Set up the repository

```powershell
# Clone the repo
mkdir C:\dev
cd C:\dev
git clone [https://github.com/<your-username>/spotify-music-analysis.git](https://github.com/%3cyour-username%3e/spotify-music-analysis.git)
cd spotify-music-analysis

# Create the folder structure with .gitkeep files
$folders = "src","notebooks","data/raw","data/processed","data/sample","powerbi","theme","docs/images"
foreach ($f in $folders) {
    New-Item -ItemType Directory -Force -Path $f | Out-Null
    New-Item -ItemType File -Force -Path "$f/.gitkeep" | Out-Null
}

# Optional: data folders in a cloud-synced location (example: OneDrive)
echo $env:OneDrive
New-Item -ItemType Directory -Force -Path "$env:OneDrive\SpotifyData\raw"
New-Item -ItemType Directory -Force -Path "$env:OneDrive\SpotifyData\processed"

# Create .env from the template
Copy-Item .env.example .env

# Check that files are in the right place
dir requirements.txt
dir .env*

# Create and activate the virtual environment, install dependencies
python -m venv .venv; .venv\Scripts\Activate.ps1; pip install -r requirements.txt

# Optional: upgrade pip
python -m pip install --upgrade pip

# Check that the packages are installed
python -c "import spotipy, pandas, dotenv; print('All good')"

# Check the ignore rules
git status
git check-ignore -v .env
git check-ignore -v data/raw/test.json

# First commit
git add .
git commit -m "Set up project structure"
git push
```

VS Code (no terminal):
- `Ctrl+Shift+P` > **Python: Select Interpreter** > `.venv`
- `Ctrl+Shift+P` > **Python: Create Environment** (alternative to the venv command)

---

## Phase 4: Build while waiting for the data

```powershell
# Start of session
cd C:\dev\spotify-music-analysis
.venv\Scripts\Activate.ps1
git pull

# Step 1: config + API test
python src/test_connection.py
dir .cache
git status
git add src/config.py src/test_connection.py
git commit -m "Add config and API connection test"
git push

# If the login token breaks (forces a new login)
Remove-Item .cache
python src/test_connection.py

# Step 2: colour scheme
git add theme/spotify_theme.json theme/palette.png docs/theme.md
git commit -m "Add Spotify colour theme"
git push

# Step 3: data model docs
git add docs/data_model.md docs/architecture.md docs/decisions.md
git commit -m "Add data model and architecture docs"
git push
```

Power BI (no terminal):
- **View > Themes > Browse for themes** > `theme/spotify_theme.json`

---

## Phase 5: When the export arrives

```powershell
# Start of session
cd C:\dev\spotify-music-analysis
.venv\Scripts\Activate.ps1
git pull

# Step 4: unzip the export into data/raw
Expand-Archive -Path "$env:USERPROFILE\Downloads\my_spotify
