# Source To Target Mapping

## Changelog

| **Date** | **Version** | **Author** | **Changelog** |
| --- | --- | --- | --- | 
| 26.12.2026 | 1.0 | A. N. | Initial Version | 
| 27.12.2026 | 1.1 | A. N. | dim_country mapping updated | 


## Table Mapping 

| **Mapping ID** | **Source System** | **Source Table** | **Target Table** | **Mapping Type** | **Description** |
| --- | --- | --- | --- | --- | --- |
| TM001 | Spotify | Spotify Extended Streaming History | `fact_streams` | Direct / Fact Load | Loads individual music playback events, timestamps, device context, and playback flags (podcasts excluded) |
| TM002 | Spotify<br>Exportify | Spotify Extended Streaming History<br>Playlist Details | `dim_tracks` | Merged / Enriched | Combines unique tracks from both sources (`Track URI`), enriching streaming history with Exportify audio features and release metadata |
| TM003 | Exportify | Playlist Details | `dim_genres` | Normalized (Extracted) | Extracts, splits (by comma), trims, and deduplicates unique music genres into a standalone lookup table |
| TM004 | Exportify | Playlist Details | `bridge_track_genres` | Normalized (Junction) | Resolves the many-to-many relationship between tracks (`dim_tracks`) and genres (`dim_genres`) |
| TM005 | N/A | N/A | `dim_date` | Generated (Seed) | Manually generated calendar dimension table covering the full date range of the streaming history |
| TM006 | ISO 3166-1 / UN M49 | `data/reference/iso3166_countries.csv` | `dim_country` | Reference (Seed) | Loads country identifiers, names, and geographic classifications into a country lookup dimension; `fact_streams.country_code` joins to `dim_country.country_code`. |


## Column Mapping 

| **Mapping ID** | **Source Column** | **Source Type** | **Target Column** | **Target Type** | **Transformation Rule** |
| --- | --- | --- | --- | --- | --- |


| **FACT: `fact_streams`** | | | | | |
| MAP-01 | `N/A` | `N/A` | `fact_streams.stream_id` | `INT / UUID` | **Generated (Surrogate Key):** Auto-incrementing PK or hash of `(ts, spotify_track_uri)` |
| MAP-02 | `spotify.spotify_track_uri` | `String` | `fact_streams.track_id` | `String` | **Foreign Key Lookup:** Maps to `dim_tracks.track_id`. Filter out rows where `spotify_track_uri` is null (podcasts) |
| MAP-03 | `spotify.ts` | `DateTime` | `fact_streams.played_at` | `Timestamp` | **Direct Mapping:** UTC timestamp when playback stopped |
| MAP-04 | `spotify.ts` | `DateTime` | `fact_streams.date_key` | `Int` | **Derived / Foreign Key:** Extract date and format as `YYYYMMDD` to join with `dim_date.date_key` |
| MAP-05 | `spotify.ms_played` | `Whole number` | `fact_streams.ms_played` | `Int` | **Direct Mapping:** Duration streamed in milliseconds |
| MAP-06 | `spotify.conn_country` | `String` | `fact_streams.country_code` | `String(2)` | **Parse / Foreign Key Lookup:** Extract 2-letter ISO code (e.g., `"SE"` from `"SE - Sweden"`) matching `dim_country.country_code` |
| MAP-07 | `spotify.platform` | `String` | `fact_streams.platform` | `String` | **Direct Mapping:** Device/OS used for streaming |
| MAP-08 | `spotify.reason_start` | `String` | `fact_streams.reason_start` | `String` | **Direct Mapping:** Trigger for track start |
| MAP-09 | `spotify.reason_end` | `String` | `fact_streams.reason_end` | `String` | **Direct Mapping:** Trigger for track end |
| MAP-10 | `spotify.shuffle` | `Boolean` | `fact_streams.is_shuffle` | `Boolean` | **Field Rename:** Standardized boolean naming convention |
| MAP-11 | `spotify.skipped` | `Boolean` | `fact_streams.is_skipped` | `Boolean` | **Field Rename:** Standardized boolean naming convention |
| MAP-12 | `spotify.offline` | `Boolean` | `fact_streams.is_offline` | `Boolean` | **Field Rename:** Standardized boolean naming convention |
| MAP-13 | `spotify.incognito_mode` | `Boolean` | `fact_streams.is_incognito` | `Boolean` | **Field Rename:** Standardized boolean naming convention |
| MAP-14 | `spotify.username`<br>`spotify.Ip_addr_decrypted`<br>`spotify.user_agent_decrypted`<br>`spotify.offline_timestamp` | `String`<br>`String`<br>`String`<br>`String` | `N/A` | `N/A` | **Dropped (PII / Unused):** Sensitive personal data and unused metadata excluded from target warehouse |
| MAP-15 | `spotify.epsisode_name`<br>`spotify.episode_show_name`<br>`spotify.spotify_episode_uri` | `String`<br>`String`<br>`String` | `N/A` | `N/A` | **Dropped (Scope Exclusion):** Podcast attributes omitted; model focuses strictly on music tracks |


| **DIMENSION: `dim_tracks`** | | | | | |
| MAP-16 | `exportify.Track URI`<br>`spotify.spotify_track_uri` | `String`<br>`String` | `dim_tracks.track_id` | `String` | **Merged / Primary Key:** Deduplicated URI (`COALESCE(exportify.Track URI, spotify.spotify_track_uri)`) |
| MAP-17 | `exportify.ISRC` | `String` | `dim_tracks.isrc` | `String(12)` | **Direct Mapping:** Unique sound recording identifier (`NULL` if track is only in streaming history) |
| MAP-18 | `exportify.Track Name`<br>`spotify.master_metadata_track_name` | `String`<br>`String` | `dim_tracks.track_name` | `String` | **Coalesce / Precedence:** Prefer `exportify.Track Name`; fallback to `spotify.master_metadata_track_name` |
| MAP-19 | `exportify.Artist Name(s)`<br>`spotify.master_metadata_album_artist_name` | `String`<br>`String` | `dim_tracks.artist_name` | `String` | **Coalesce / Precedence:** Prefer `exportify.Artist Name(s)`; fallback to `spotify.master_metadata_album_artist_name` |
| MAP-20 | `exportify.Album Name`<br>`spotify.master_metadata_album_album_name` | `String`<br>`String` | `dim_tracks.album_name` | `String` | **Coalesce / Precedence:** Prefer `exportify.Album Name`; fallback to `spotify.master_metadata_album_album_name` |
| MAP-21 | `exportify.Release Date` | `String` | `dim_tracks.release_date` | `Date` | **Type Cast / Clean:** Parse `YYYY-MM-DD`. For incomplete dates (`YYYY` or `YYYY-MM`), pad with `-01-01` or `-01` |
| MAP-22 | `exportify.Duration (ms)` | `Whole number` | `dim_tracks.duration_ms` | `Int` | **Field Rename:** Total track length in milliseconds |
| MAP-23 | `exportify.Popularity` | `Whole number` | `dim_tracks.popularity` | `Int` | **Direct Mapping:** Score from `0` to `100` |
| MAP-24 | `exportify.Explicit` | `Boolean` | `dim_tracks.is_explicit` | `Boolean` | **Field Rename:** Standardized boolean naming convention |
| MAP-25 | `exportify.Record Label` | `String` | `dim_tracks.record_label` | `String` | **Field Rename:** Standardized snake_case naming |
| MAP-26 | `exportify.Danceability`<br>`exportify.Energy`<br>`exportify.Loudness`<br>`exportify.Speechiness`<br>`exportify.Acousticness`<br>`exportify.Instrumentalness`<br>`exportify.Liveness`<br>`exportify.Valence`<br>`exportify.Tempo` | `String` | `dim_tracks.danceability`<br>`dim_tracks.energy`<br>`dim_tracks.loudness`<br>`dim_tracks.speechiness`<br>`dim_tracks.acousticness`<br>`dim_tracks.instrumentalness`<br>`dim_tracks.liveness`<br>`dim_tracks.valence`<br>`dim_tracks.tempo` | `Decimal / Float` | **Type Cast:** Cast string representations of audio features to numeric `FLOAT` / `DECIMAL` |
| MAP-27 | `exportify.Key`<br>`exportify.Mode`<br>`exportify.Time Signature` | `Whole number` | `dim_tracks.musical_key`<br>`dim_tracks.mode`<br>`dim_tracks.time_signature` | `Int` | **Field Rename:** Standardized snake_case (`key` renamed to `musical_key` to avoid SQL reserved keyword) |
| MAP-28 | `exportify.Added By`<br>`exportify.Added At` | `String`<br>`String` | `N/A` | `N/A` | **Dropped (Context Mismatch):** Playlist-specific metadata omitted from global track dimension |


| **NORMALIZED GENRES: `dim_genres` & `bridge_track_genres`** | | | | | |
| MAP-29 | `N/A` | `N/A` | `dim_genres.genre_id` | `Int` | **Generated (Surrogate Key):** Auto-incrementing Primary Key for unique genres |
| MAP-30 | `exportify.Genres` | `String` | `dim_genres.genre_name` | `String` | **Normalized / Deduplicated:** Split string by `,`, trim whitespace, lowercase, filter empty strings, and select `DISTINCT` |
| MAP-31 | `exportify.Track URI` | `String` | `bridge_track_genres.track_id` | `String` | **Foreign Key Lookup:** Maps to `dim_tracks.track_id` |
| MAP-32 | `exportify.Genres` | `String` | `bridge_track_genres.genre_id` | `Int` | **Exploded / Foreign Key Lookup:** Unnest comma-separated list into rows and join to `dim_genres` on `genre_name` |


| **DIMENSION: `dim_country`** | | | | | |
| MAP-36 | `iso3166.name` | `String` | `dim_country.name` | `String` | **Direct Mapping:** Preserve country or territory name from the reference CSV |
| MAP-37 | `iso3166.alpha_2` | `String` | `dim_country.country_code` | `String(2)` | **Direct Mapping / Field Renaming / Primary Key:** Change column name, trim, uppercase, validate two-letter codes, and deduplicate. Used to join with `fact_streams.country_code` |
| MAP-38 | `iso3166.alpha_3` | `String` | `dim_country.alpha_3` | `String(3)` | **Direct Mapping:** Trim and uppercase three-letter ISO 3166-1 code |
| MAP-39 | `iso3166.country_code` | `Whole number` | `N/A` | `N/A` | **Dropped:** Data irrelevant |
| MAP-40 | `iso3166.iso_3166_2` | `String` | `dim_country.iso_3166_2` | `String` | **Direct Mapping:** Preserve source ISO 3166-2 prefix; validate source convention |
| MAP-41 | `iso3166.region` | `String` | `dim_country.region` | `String` | **Direct Mapping:** UN M49 region for BI grouping |
| MAP-42 | `iso3166.sub_region` | `String` | `dim_country.sub_region` | `String` | **Direct Mapping:** UN M49 subregion for drill-down |
| MAP-43 | `iso3166.intermediate_region` | `String` | `dim_country.intermediate_region` | `String` | **Direct Mapping:** Preserve null when not applicable |
| MAP-44 | `iso3166.region_code`<br>`iso3166.sub_region_code`<br>`iso3166.intermediate_region_code` | `Whole number`<br>`Whole number`<br>`Whole number` | `N/A` | `N/A` | **Dropped:** Data irrelevant |


| **MANUAL DIMENSION: `dim_date`** | | | | | |
| MAP-33 | `N/A` | `N/A` | `dim_date.date_key` | `Int` | **Generated (Seed):** Primary Key in `YYYYMMDD` format |
| MAP-34 | `N/A` | `N/A` | `dim_date.full_date` | `Date` | **Generated (Seed):** Continuous calendar dates covering full streaming history range |
| MAP-35 | `N/A` | `N/A` | `dim_date.year`<br>`dim_date.month`<br>`dim_date.day_of_week` | `Int`<br>`Int`<br>`String` | **Derived (Seed):** Calendar attributes extracted from `full_date` for BI slicing |

## Transformation & Decision Log

| **Date** | **Version** | **Scope / Mapping ID** | **Change / Decision Description** |
| --- | --- | --- | --- |
| *EXAMPLE* | v1.0 | `MAP-`, `MAP-` | *EXAMPLE* Excluded podcast episodes (`spotify_episode_uri`) to keep `fact_streams` strictly focused on music tracks. |