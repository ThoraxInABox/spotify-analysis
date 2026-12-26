# Spotify Music Analysis

## Purpose

The purpose is to analyze Spotify streaming history and Exportify audio features using version-controlled Power BI Project (PBIP) report.

## Repository Structure

- [`data/`](data/) — Local data storage for raw exports, cleaned datasets, and sample files
  - [`processed/`](data/processed/) — Cleaned and transformed datasets ready for staging or analysis *(git-ignored)*
  - [`raw/`](data/raw/) — Unmodified Spotify Extended Streaming History JSONs and Exportify CSV exports *(git-ignored)*
  - [`sample/`](data/sample/) — Anonymized sample data (`sample_streams.csv`) committed for testing and schema reference
- [`doc/`](doc/) — [Folder description]
  - [`guides/`](doc/guides/) 
    - [`commands.md`](doc/guides/commands.md) — Step-by-step PowerShell command reference organized by project phase e.g., setup, environment, Git, and data processing
    - [`commit_message_conventions.md`](doc/guides/commit_message_conventions.md) — Git commit prefix rules and formatting syntax 
    - [`databricks_connection.md`](doc/guides/databricks-connection.md) — Databricks wrapper
    - [`technical_reference.md`](doc/guides/technical_reference.md) — Architectural rationale and troubleshooting guide explaining the logic behind each tool, file, command, and workflow decision
  - [`01_architecture.md`](doc/01_architecture.md) — High-level data flow diagram, schema overview, Native SQL transformation rules, and PBIP conventions
  - [`02_data_dictionary.md`](doc/02_data_dictionary.md) 
  - [`03_source_to_target_mapping.md`](doc/03_source_to_target_mapping.md) 
  - [`04_data_model.md`](doc/04_data_model.md) 
  - [`theme.md`](doc/theme.md)
- [`notebooks/`](notebooks/) — Collection of SQL codes
  - [`dim_date.sql`](notebooks/dim_date.sql) 
- [`powerbi/`](powerbi/) — Holds the PBIP
  - [`documentation/`](powerbi/documentation/)
- [`src/`](src/) — Reusable Python scripts for configuration, API authentication, and data extraction/transformation
  - [`config.py`](src/config.py) — Central configuration module loading environment variables and file paths from `.env`
  - [`test_connection.py`](src/test_connection.py) — Diagnostic script verifying Spotify API OAuth authentication and connectivity
- [`theme/`](theme/) — [Folder description]
  - [`spotify_theme.json`](theme/spotify_theme.json) — .json theme file to use in PBI
- [`.env.example`](.env.example) — Template listing required environment variables (API credentials and data paths) without exposing secrets
- [`.gitignore`](.gitignore) — Git exclusion rules preventing personal data, `.env`, `.venv`, and Power BI cache files from being committed
- [`requirements.txt`](requirements.txt) — Python package dependencies required to run the scripts and notebooks