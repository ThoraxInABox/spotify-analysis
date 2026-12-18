%md
# Spotify-analysis

An analysis of my personal Spotify data, 
shown in an interactive Power BI report 
with a custom colour scheme. 

## Goals

- Find out what, when and how much I listen to music
- Spot trends in artists, genres, audio and audio features (energy, danceability, mood)
- Design a custom colour scheme and apply it as a Power BI theme
- Practice version-controlled BI development with Power BI Project (PBIP) files.

## Data Sources

| Source | Description |
| --- | --- |
| Spotify Extended Streaming History | Full listening history (JSON) |
| Spotify Web API | Track metadata, artist genres and audio features |

> Raw data is not committed to this repository because it contains personal listening history.

## Repository Structure

    spotify-music-analysis/
    ├── data/
    │   ├── raw/            # Spotify export files (git-ignored)
    │   └── processed/      # Cleaned datasets (git-ignored)
    ├── src/
    │   ├── extract.py      # Parse export files and call the Spotify API
    │   └── transform.py    # Clean and model the data
    ├── notebooks/          # Exploratory analysis
    ├── powerbi/            # Power BI report in PBIP format
    ├── theme/
    │   ├── spotify_theme.json   # Power BI theme
    │   └── palette.png          # Colour scheme preview
    ├── docs/               # Data model diagrams and notes
    ├── .env.example        # Template for API credentials
    ├── requirements.txt
    └── README.md

## Getting Started

### Prerequisites

- Python 3.10+
- Power BI Desktop (with PBIP preview enabled)
- A Spotify Developer account for API access

### Setup

1. Clone the repository:

       git clone https://github.com/<your-username>/spotify-music-analysis.git
       cd spotify-music-analysis

2. Install dependencies:

       pip install -r requirements.txt

3. Copy `.env.example` to `.env` and add your Spotify API credentials:

       SPOTIFY_CLIENT_ID=<your-client-id>
       SPOTIFY_CLIENT_SECRET=<your-client-secret>

4. Put your Spotify export JSON files in `data/raw/`.

5. Run the pipeline:

       python src/extract.py
       python src/transform.py

6. Open `powerbi/SpotifyAnalysis.pbip` in Power BI Desktop and refresh the data.

## Colour Scheme

| Role | Colour | Hex |
| --- | --- | --- |
| Primary | Spotify Green | `#1DB954` |
| Background | Dark | `#191414` |
| Accent 1 | <name> | `<hex>` |
| Accent 2 | <name> | `<hex>` |
| Text | White | `#FFFFFF` |

To apply the theme in Power BI: **View > Themes > Browse for themes**, then select `theme/spotify_theme.json`.

## Key Insights

<Add your findings here, for example top artists, listening peaks by hour, or genre shifts over time.>

## Roadmap

- [ ] Ingest streaming history
- [ ] Enrich with Spotify API metadata
- [ ] Build the data model (star schema)
- [ ] Design the colour scheme and theme
- [ ] Build the report pages
- [ ] Automate data refresh
