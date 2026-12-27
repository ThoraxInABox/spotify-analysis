## Purpose

The purpose is to analyze Spotify streaming history and Exportify audio features using version-controlled Power BI Project (PBIP) report.

## Repository Structure

- [`data/`](data/) — Data storage for reference data and sample files
  - [`reference/`](data/reference/) — Folder dedicated to lookup data
  - [`sample/`](data/sample/) — Anonymized sample data committed for testing and schema reference
- [`doc/`](doc/) — Folder containing project documentation
  - [`guides/`](doc/guides/) 
    - [`commands.md`](doc/guides/commands.md) — Step-by-step PowerShell command reference organized by project phase e.g., setup, environment, Git, and data processing
    - [`commit_message_conventions.md`](doc/guides/commit_message_conventions.md) — Git commit prefix rules and formatting syntax 
    - [`databricks_connection.md`](doc/guides/databricks-connection.md) — Databricks wrapper
    - [`development_environment.md`](doc/guides/development_environment.md) — Simple reference page with tools used and links for easier update installments
    - [`technical_reference.md`](doc/guides/technical_reference.md) — Architectural rationale and troubleshooting guide explaining the logic behind each tool, file, command, and workflow decision
  - [`01_architecture.md`](doc/01_architecture.md) — High-level data flow diagram, schema overview, Native SQL transformation rules, and PBIP conventions
  - [`02_data_dictionary.md`](doc/02_data_dictionary.md) 
  - [`03_source_to_target_mapping.md`](doc/03_source_to_target_mapping.md) 
  - [`04_data_model.md`](doc/04_data_model.md) 
  - [`theme.md`](doc/theme.md)
- [`notebooks/`](notebooks/) — Code collection
- [`powerbi/`](powerbi/) — Holds the PBIP
  - [`documentation/`](powerbi/documentation/)
- [`src/`](src/) — Reusable Python scripts for configuration, API authentication, and data extraction/transformation
  - [`config.py`](src/config.py) — Central configuration module loading environment variables and file paths from `.env`
  - [`test_connection.py`](src/test_connection.py) — Diagnostic script verifying Spotify API OAuth authentication and connectivity
- [`theme/`](theme/) — Folder containing the .json theme file to use in PBI
- [`.env.example`](.env.example) — Template listing required environment variables (API credentials and data paths) without exposing secrets
- [`.gitignore`](.gitignore) — Git exclusion rules preventing personal data, `.env`, `.venv`, and Power BI cache files from being committed
- [`requirements.txt`](requirements.txt) — Python package dependencies required to run the scripts and notebooks
