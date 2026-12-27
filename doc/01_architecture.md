# Music Analytics Dashboard — Architecture Documentation

## 1. Overview & Data Flow

This **Power BI Project (PBIP)** models personal Spotify listening history enriched with Exportify playlist metadata and reference seed tables. Original downloads are preserved in their native formats. A **Python cleaning and validation layer** prepares consistent staging datasets, which are loaded into a relational database. **Native SQL** (`Value.NativeQuery`) constructs analytical tables that Power BI imports.

```mermaid
flowchart LR
    subgraph Sources[Raw Sources]
        S1[Spotify Extended History<br/>JSON]
        S2[Exportify Playlist Details<br/>CSV]
        S3[Seed / Reference Data<br/>ISO 3166 CSV and calendar rules]
    end

    subgraph Python[Python ETL - Cleaning and Validation]
        P1[Ingest and standardize]
        P2[Validate schemas, types, keys]
        P3[Write cleaned staging data]
        P1 --> P2 --> P3
    end

    DB[(Relational Database<br/>Clean Staging Tables)]

    subgraph SQL[Native SQL - Analytical Transformations]
        F1[fact_streams]
        D1[dim_tracks]
        D2[dim_genres and bridge_track_genres]
        D3[dim_date and dim_country]
    end

    subgraph PBI[Power BI Semantic Model - TMDL]
        SM[Star Schema + M2M Bridge]
        RPT[PBIR Visual Layer]
        SM --> RPT
    end

    S1 --> P1
    S2 --> P1
    S3 --> P1
    P3 --> DB
    DB --> F1
    DB --> D1
    DB --> D2
    DB --> D3
    F1 -->|Import Mode| SM
    D1 -->|Import Mode| SM
    D2 -->|Import Mode| SM
    D3 -->|Import Mode| SM
```

---

## 2. Data Model & Table Architecture (TM001–TM006)

The semantic model follows a star schema with one normalized many-to-many bridge for track genres:

- **`fact_streams` (TM001):** Event-level playback fact table. Excludes podcast episodes (`spotify_track_uri IS NOT NULL`) and excludes unnecessary personal and technical metadata (`username`, `Ip_addr_decrypted`, `user_agent_decrypted`, `offline_timestamp`) from the analytical model.
- **`dim_tracks` (TM002):** Master track dimension combining unique `Track URI` values across Spotify history and Exportify playlists. Prioritizes Exportify metadata (`Track Name`, `Artist Name(s)`, `Album Name`) with fallback to Spotify metadata.
- **`dim_genres` & `bridge_track_genres` (TM003–TM004):** Normalizes comma-separated `exportify.Genres` strings into trimmed, lowercase unique genres linked via a junction table.
- **`dim_date` (TM005):** Seeded calendar dimension keyed on integer `YYYYMMDD` (`date_key`).
- **`dim_country` (TM006):** Seeded ISO 3166-1 and UN M49 reference dimension with country names, alpha-2(country_code)/alpha-3 identifiers, numeric country codes stored as text, and geographic classifications. Its **`country_code`** column is the key used to join Spotify's two-letter country codes.

### Relationships & Cardinality

- `fact_streams[track_id]` → `dim_tracks[track_id]` (**Many-to-One**, Single)
- `fact_streams[date_key]` → `dim_date[date_key]` (**Many-to-One**, Single)
- `fact_streams[country_code]` → `dim_country[country_code]` (**Many-to-One**, Single)
- `dim_tracks[track_id]` ← `bridge_track_genres[track_id]` → `dim_genres[genre_id]` (**Many-to-Many** through a bridge). Keep filtering controlled; use DAX `TREATAS` / `CROSSFILTER` where necessary rather than enabling unrestricted bidirectional paths.

---

## 3. Python Data Cleaning & Validation Layer

Python handles **source-specific preparation before database loading**. Original raw downloads remain unchanged; the pipeline is repeatable and should fail or report exceptions when validation rules are violated.

1. **Ingestion:** Read all Spotify Extended Streaming History JSON files and Exportify playlist CSV files; ingest ISO 3166 reference CSV. Preserve source-file provenance for diagnostics.
2. **Schema standardization:** Normalize column names and expected data types across files from the same source. Check required fields before processing. Retain the source-to-target mapping in documentation.
3. **Text cleaning:** Trim surrounding whitespace, normalize empty strings to nulls where appropriate, and standardize ISO alpha-2 country codes to uppercase. Avoid changing track names or identifiers in ways that alter their meaning.
4. **Date and numeric parsing:** Parse Spotify timestamps as UTC and validate `ms_played` as a nonnegative integer. Keep raw release-date precision available for SQL's documented partial-date normalization.
5. **Identifiers:** Preserve Spotify Track URIs as strings; validate URI format and flag missing identifiers. Do not deduplicate playback events simply because timestamps or track IDs match.
6. **Genre preparation:** Retain original genre strings in staging; leave genre splitting, deduplication, and bridge generation to Native SQL (Section 4).
7. **Country reference typing:** Load `country_code`, `region_code`, `sub_region_code`, and `intermediate_region_code` as **strings**, not whole numbers, to preserve leading zeros. Validate `country_code` uniqueness and code lengths. Keep nullable intermediate-region fields.
8. **Privacy:** Exclude `username`, decrypted IP address, decrypted user agent, and other unused sensitive fields from cleaned staging outputs where they are not required. Restrict access to original downloads.
9. **Validation:** Check schema completeness, null rates, expected types, duplicate reference keys, and invalid country codes. Produce validation summaries and reject or quarantine malformed rows rather than silently changing them.
10. **Staging output and load:** Write cleaned staging data (for example, UTF-8 CSV as a reproducible intermediate artifact) and load it into relational staging tables. These are **not yet** the final fact/dimension tables; SQL creates those in Section 4.

### Division of Responsibilities

| **Operation** | **Python** | **Native SQL** |
| --- | --- | --- |
| Read JSON and CSV source files | Yes | No |
| Standardize raw field types and text | Yes | No |
| Validate required columns and reference codes | Yes | Optional database constraints |
| Remove unneeded sensitive columns from staging | Yes | Enforce analytical projection |
| Merge Spotify and Exportify track metadata | No | Yes |
| Deduplicate `dim_tracks` with source precedence | No | Yes |
| Split genres and create bridge table | No | Yes |
| Generate date dimension and fact/date keys | No | Yes |
| Create analytical views for Power BI | No | Yes |

---

## 4. Native SQL Transformation Rules

Analytical transformations are pushed down to the SQL engine **after Python cleaning and staging**, before Power BI Import:

1. **Deduplication & Precedence (`dim_tracks`):** Because a track can appear in multiple Exportify playlists and thousands of Spotify stream events, `dim_tracks` deduplicates on `track_id`, preferring rows with populated Exportify audio features.
2. **String Splitting (`dim_genres` / `bridge_track_genres`):** Comma-separated genre lists are split using native SQL string/array functions.
4. **Country Lookup (`MAP-06`):** Cleaned `conn_country` is a two-character uppercase ISO alpha-2 code and joins to `dim_country.country_code`. Do not join it to `dim_country.country_code`, which represents a three-digit ISO numeric code stored as text.
5. **Fact and date keys:** Generate stable event keys according to the chosen key strategy, derive `date_key` in `YYYYMMDD` format, and create the continuous `dim_date` calendar.
6. **Quality gates:** Check final fact-to-dimension relationships and confirm uniqueness of dimension primary keys before exposing tables to Power BI.

---

## 5. PBIP Repository Conventions

- **`MusicDashboard.SemanticModel/`**: TMDL files defining tables, relationships, and explicit DAX measures.
- **`MusicDashboard.Report/`**: PBIR JSON visual definitions.
- **`src/`**: Version-controlled Python ingestion, cleaning, validation, and database-loading scripts.
- **`sql/`**: Source-controlled `.sql` scripts matching every `Value.NativeQuery` call in Power Query.
- **`data/raw/`**: Original Spotify JSON and Exportify CSV downloads; **private and Git-ignored**.
- **`data/processed/`**: Cleaned staging CSVs or local extracts; **Git-ignored** if they contain personal listening data.
- **`data/reference/`**: Small reference datasets, such as `iso3166_countries.csv`, tracked only where redistribution rights permit.
- **`data/sample/`**: Public-safe synthetic test datasets for reproducibility.
- **`requirements.txt`**: Python dependencies.
- **`.env.example`**: Documented environment-variable names without credentials.
- **`.gitignore`**: Excludes `.venv/`, `.env`, private data, `cache.abf`, and local `.pbi/` user files.

### Refresh Sequence

1. Download new source files into `data/raw/`.
2. Run Python ingestion, cleaning, and validation.
3. Load or refresh relational staging tables.
4. Execute or refresh SQL analytical views/tables.
5. Refresh the Power BI semantic model in Import mode.
6. Review validation logs and report results.

---

## 6. Logical Data Model (ERD)

The model contains one playback-event fact table, four dimensions, and one track-genre bridge. The bridge consists of two physical one-to-many relationships; genre filtering across to streams requires an intentional filter strategy.

```mermaid
erDiagram
    dim_date ||--o{ fact_streams : "date_key"
    dim_country ||--o{ fact_streams : "country_code to country_code"
    dim_tracks ||--o{ fact_streams : "track_id"
    dim_tracks ||--o{ bridge_track_genres : "track_id"
    dim_genres ||--o{ bridge_track_genres : "genre_id"

    fact_streams {
        string stream_id PK
        string track_id FK
        int date_key FK
        datetime played_at
        int ms_played
        string country_code FK
        string platform
        string reason_start
        string reason_end
        boolean is_shuffle
        boolean is_skipped
        boolean is_offline
        boolean is_incognito
    }
    dim_tracks {
        string track_id PK
        string isrc
        string track_name
        string artist_name
        string album_name
        date release_date
        int duration_ms
        int popularity
        boolean is_explicit
        string record_label
        float danceability
        float energy
        float loudness
        float speechiness
        float acousticness
        float instrumentalness
        float liveness
        float valence
        float tempo
        int musical_key
        int mode
        int time_signature
    }
    dim_genres {
        int genre_id PK
        string genre_name
    }
    bridge_track_genres {
        string track_id PK,FK
        int genre_id PK,FK
    }
    dim_date {
        int date_key PK
        date full_date
        int year
        int month
        string day_of_week
    }
    dim_country {
        string country_code PK
        string name
        string alpha_3
        string country_code
        string iso_3166_2
        string region
        string sub_region
        string intermediate_region
        string region_code
        string sub_region_code
        string intermediate_region_code
    }
```

**Key rules:**
- `fact_streams`: one row per playback event. `stream_id` must uniquely identify each event; a timestamp/track pair alone may not be unique.
- `dim_tracks`: one row per unique Spotify track URI.
- `dim_genres`: one row per normalized genre.
- `bridge_track_genres`: one row per distinct `(track_id, genre_id)` pair, with a composite key.
- `dim_country`: one row per unique `country_code`. 
- Diagram types are logical: implement `stream_id` as an integer or UUID consistently with MAP-01, and use the corresponding database and Power BI types.

---

## 8. Data Quality, Testing & Observability

| Check | Stage | Expected result |
| --- | --- | --- |
| Required source columns exist | Python ingestion | Fail with a named source file and missing column list |
| `ms_played` is numeric and nonnegative | Python cleaning | Invalid values quarantined or rejected |
| Spotify timestamps parse as UTC | Python cleaning | No silently coerced invalid timestamps |
| ISO `country_code (alpha_2)` unique and non-null | Python / SQL | Zero duplicate or null keys |
| Numeric-looking ISO/UN codes remain strings | Python / Power Query | Leading zeros preserved (`004`) |
| `dim_tracks.track_id` unique | SQL | Zero duplicate track keys |
| Bridge `(track_id, genre_id)` unique | SQL | Zero duplicate pairs |
| Fact foreign keys match dimensions | SQL | Unmatched values reported and handled explicitly |
| Event row counts reconcile | Python / SQL | Input count = accepted + rejected + intentionally excluded |
| Power BI refresh succeeds | Power BI | Expected table counts and key measures available |