# Music Analytics Dashboard — Architecture Documentation

## 1. Overview & Data Flow
This **Power BI Project (PBIP)** models personal Spotify listening history enriched with Exportify audio features and reference seed tables. Raw data is staged in a relational database and imported into Power BI via **Native SQL** (`Value.NativeQuery`).

```mermaid
flowchart LR
    subgraph Sources
        S1[Spotify Extended History\nJSON]
        S2[Exportify Playlist Details\nCSV]
        S3[Seed / Reference Tables\ndim_date, dim_country]
    end

    subgraph Transformation Layer - Native SQL
        F1[fact_streams]
        D1[dim_tracks]
        D2[dim_genres & bridge_track_genres]
        D3[dim_date & dim_country]
    end

    subgraph Power BI Semantic Model - TMDL
        SM[Star Schema + M2M Bridge]
        RPT[PBIR Visual Layer]
    end

    S1 --> F1
    S1 & S2 --> D1
    S2 --> D2
    S3 --> D3
    F1 & D1 & D2 & D3 -->|Import Mode| SM
    SM --> RPT
```

---

## 2. Data Model & Table Architecture (TM001–TM006)
The semantic model follows a star schema with one normalized many-to-many bridge for track genres:

* **`fact_streams` (TM001):** Event-level playback fact table. Excludes podcast episodes (`spotify_track_uri IS NOT NULL`) and drops all PII (`username`, `Ip_addr_decrypted`, `user_agent_decrypted`, `offline_timestamp`).
* **`dim_tracks` (TM002):** Master track dimension combining unique `Track URI`s across Spotify history and Exportify playlists. Prioritizes Exportify metadata (`Track Name`, `Artist Name(s)`, `Album Name`) with fallback to Spotify metadata.
* **`dim_genres` & `bridge_track_genres` (TM003–TM004):** Normalizes comma-separated `exportify.Genres` strings into trimmed, lowercase unique genres linked via a junction table.
* **`dim_date` (TM005):** Seeded calendar dimension keyed on integer `YYYYMMDD` (`date_key`).
* **`dim_country` (TM006):** Seeded ISO-3166-1 alpha-2 reference table (`country_code`, `country_name`, `region`).

### Relationships & Cardinality
* `fact_streams[track_id]` $\rightarrow$ `dim_tracks[track_id]` (**Many-to-One**, Single)
* `fact_streams[date_key]` $\rightarrow$ `dim_date[date_key]` (**Many-to-One**, Single)
* `fact_streams[country_code]` $\rightarrow$ `dim_country[country_code]` (**Many-to-One**, Single)
* `dim_tracks[track_id]` $\leftarrow$ `bridge_track_genres[track_id]` $\rightarrow$ `dim_genres[genre_id]` (**Many-to-Many** via Bridge; enable bidirectional filtering *only* from `dim_genres` to `dim_tracks` or handle via DAX `TREATAS` / `CROSSFILTER` to avoid ambiguity).

---

## 3. Native SQL Transformation Rules
All transformations are pushed down to the SQL engine before Import:

1. **Deduplication & Precedence (`dim_tracks`):** Because a track can appear in multiple Exportify playlists and thousands of Spotify stream events, `dim_tracks` deduplicates on `track_id` (e.g., via `ROW_NUMBER() OVER (PARTITION BY track_id ...)`), preferring rows with populated Exportify audio features.
2. **String Splitting (`dim_genres` / `bridge_track_genres`):** Comma-separated genre lists are split using native SQL string/array functions (e.g., `STRING_SPLIT` in T-SQL, `unnest(string_to_array(...))` in PostgreSQL, or `UNNEST(str_split(...))` in DuckDB).
3. **Partial Date Padding (`MAP-21`):** `exportify.Release Date` values formatted as `YYYY` or `YYYY-MM` are normalized to `YYYY-01-01` / `YYYY-MM-01` prior to casting to `DATE`.
4. **Country Extraction (`MAP-06`):** `conn_country` is parsed to a 2-character uppercase ISO code (`LEFT(TRIM(conn_country), 2)`).

---

## 4. PBIP Repository Conventions
* **`MusicDashboard.SemanticModel/`**: TMDL files defining tables, relationships, and explicit DAX measures.
* **`MusicDashboard.Report/`**: PBIR JSON visual definitions.
* **`sql/`**: Source-controlled `.sql` scripts matching every `Value.NativeQuery` call in Power Query.
* **`.gitignore`**: Excludes `cache.abf` and local `.pbi/` user files.

