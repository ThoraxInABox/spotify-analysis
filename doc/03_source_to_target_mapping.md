# Source To Target Mapping

## Changelog

| **Date** | **Version** | **Author** | **Changelog** |
| --- | --- | --- | --- | 
| 26.12.2026 | 1.0 | A. N. | Initial Version | 


## Table Mapping 

| **Mapping ID** | **Source System** | **Source Table** | **Target Table** | **Mapping Type** | **Description** |
| --- | --- | --- | --- | --- | --- | 
| TM001 | Spotify | Spotify Extended Streaming History | | | |
| TM002 | Exportify | Playlist Details | | | |
| TM003 | N/A | N/A | dim_date | | | 


## Column Mapping 

| **Mapping ID** | **Source Column** | **Source Type** | **Target Column** | **Target Type** | **Transformation Rule** |
| --- | --- | --- | --- | --- | --- | 
| CM001 | ts | DateTime | ts | DateTime | Direct mapping | 
| CM002 | username | String | username | String | Direct mapping | 
| CM003 | platform | String | platform | String | Direct mapping | 
| CM004 | ms_played | Whole number | ms_played | Whole number | Direct mapping | 
| CM005 | conn_country | String | country_code | String | Field renaming | 
| CM006 | Ip_addr_decrypted | String | N/A | N/A | Not mapped | 
| CM007 | user_agent_decrypted | String | user_agent | String | Field renaming | 
| CM008 | master_metadata_track_name | String | track | String | Field renaming | 
| CM009 | master_metadata_album_artist_name | String | artist | String | Field renaming | 
| CM010 | master_metadata_album_album_name | String | album | String | Field renaming | 
| CM011 | spotify_track_uri | String | track_uri | String | Field renaming | 
| CM012 | epsisode_name | String | --- | --- | --- | 
| CM013 | episode_show_name | --- | --- | --- | --- | 
| CM014 | spotify_episode_uri | --- | --- | --- | --- | 
| CM015 | reason_start | --- | --- | --- | --- | 
| CM016 | reason_end | --- | --- | --- | --- | 
| CM017 | shuffle | --- | --- | --- | --- | 
| CM018 | skipped | --- | --- | --- | --- | 
| CM019 | offline | --- | --- | --- | --- | 
| CM020 | offline_timestamp | --- | --- | --- | --- | 
| CM021 | incognito_mode | --- | --- | --- | --- | 
| CM022 | Track URI | String | track_uri | String | Convert to snake_case | 
| CM023 | ISRC | string | isrc | String | --- | 
| CM024 | Track Name | --- | --- | --- | --- | 
| CM025 | Album Name  | --- | --- | --- | --- | 
| CM026 | Artist Name(s) | --- | --- | --- | --- | 
| CM027 | Release Date | --- | --- | --- | --- | 
| CM028 | Duration (ms) | --- | --- | --- | --- | 
| CM029 | Popularity | --- | --- | --- | --- | 
| CM030 | Explicit | --- | --- | --- | --- | 
| CM031 | Added By | --- | --- | --- | --- | 
| CM032 | Added At | --- | --- | --- | --- | 
| CM033 | exportify.Genres | String | dim_genres.genre_name | VARCHAR(100) | **Normalized / Deduplicated:** Split string by `,`, trim spaces, lowercase, and select `DISTINCT` values | 
| CM034 | Record Label | String | record_label | String | --- | 
| CM035 | Danceability | String | danceability | Decimal | Field renaming ; Convert String to Decimal | 
| CM036 | Energy | String | energy | Decimal | Field renaming ; Convert String to Decimal | 
| CM037 | Key | Whole number | key | Whole number | Field renaming | 
| CM038 | Loudness | String | loudness | Decimal | Field renaming ; Convert String to Decimal | 
| CM039 | Mode | Whole number | mode | Whole number | Field renaming | 
| CM040 | Speechiness | String | speechiness | Decimal | Field renaming ; Convert String to Decimal | 
| CM041 | Acousticness | String | acousticness | Decimal | Field renaming ; Convert String to Decimal | 
| CM042 | Instrumentalness | String | instrumentalness | Decimal | Field renaming ; Convert String to Decimal | 
| CM043 | Liveness | String | liveness | Decimal | Field renaming ; Convert String to Decimal | 
| CM044 | Valence | String | valence | Decimal | Field renaming ; Convert String to Decimal | 
| CM045 | Tempo | String | tempo | Decimal | Field renaming ; Convert String to Decimal | 
| CM046 | Time Signature | Whole number | time_signature | Whole number | Field renaming | 
| CM047 | --- | --- | --- | --- | --- | 
| CM048 | --- | --- | --- | --- | --- | 
| CM049 | --- | --- | --- | --- | --- | 
| CM050 | --- | --- | --- | --- | --- | 



## Transformation Log

| **Transformation ID** | **Column** | **Operation** | **Tool** | **Notes** |
| --- | --- | --- | --- | --- |




## Other

| **Mapping ID** | **Source Column** | **Source Type** | **Target Column** | **Target Type** | **Transformation Rule** |
| --- | --- | --- | --- | --- | --- |
| **FACT: `fact_streams`** | | | | | |
| MAP-01 | `N/A` | `N/A` | `fact_streams.stream_id` | `INT / UUID` | **Generated (Surrogate Key):** Auto-incrementing PK or hash of `(ts, spotify_track_uri)`. |
| MAP-02 | `spotify.spotify_track_uri` | `String` | `fact_streams.track_id` | `String` | **Foreign Key Lookup:** Maps to `dim_tracks.track_id`. Filter out rows where `spotify_track_uri` is null (podcasts). |
| MAP-03 | `spotify.ts` | `DateTime` | `fact_streams.played_at` | `Timestamp` | **Direct Mapping:** UTC timestamp when playback stopped. |
| MAP-04 | `spotify.ts` | `DateTime` | `fact_streams.date_key` | `Int` | **Derived / Foreign Key:** Extract date and format as `YYYYMMDD` to join with `dim_date.date_key`. |
| MAP-05 | `spotify.ms_played` | `Whole number` | `fact_streams.ms_played` | `Int` | **Direct Mapping:** Duration streamed in milliseconds. |
| MAP-06 | `spotify.conn_country` | `String` | `fact_streams.country_code` | `String(2)` | **Field Rename / Parse:** Extract 2-letter ISO code (e.g., `"SE"` from `"SE - Sweden"`). |
| MAP-07 | `spotify.platform` | `String` | `fact_streams.platform` | `String` | **Direct Mapping:** Device/OS used for streaming. |
| MAP-08 | `spotify.reason_start` | `String` | `fact_streams.reason_start` | `String` | **Direct Mapping:** Trigger for track start. |
| MAP-09 | `spotify.reason_end` | `String` | `fact_streams.reason_end` | `String` | **Direct Mapping:** Trigger for track end. |
| MAP-10 | `spotify.shuffle` | `Boolean` | `fact_streams.is_shuffle` | `Boolean` | **Field Rename:** Standardized boolean naming convention. |
| MAP-11 | `spotify.skipped` | `Boolean` | `fact_streams.is_skipped` | `Boolean` | **Field Rename:** Standardized boolean naming convention. |
| MAP-12 | `spotify.offline` | `Boolean` | `fact_streams.is_offline` | `Boolean` | **Field Rename:** Standardized boolean naming convention. |
| MAP-13 | `spotify.incognito_mode` | `Boolean` | `fact_streams.is_incognito` | `Boolean` | **Field Rename:** Standardized boolean naming convention. |
| MAP-14 | `spotify.username`<br>`spotify.Ip_addr_decrypted`<br>`spotify.user_agent_decrypted`<br>`spotify.offline_timestamp` | `String`<br>`String`<br>`String`<br>`String` | `N/A` | `N/A` | **Dropped (PII / Unused):** Sensitive personal data and unused metadata excluded from target warehouse. |
| MAP-15 | `spotify.epsisode_name`<br>`spotify.episode_show_name`<br>`spotify.spotify_episode_uri` | `String`<br>`String`<br>`String` | `N/A` | `N/A` | **Dropped (Scope Exclusion):** Podcast attributes omitted; model focuses strictly on music tracks. |
| **DIMENSION: `dim_tracks`** | | | | | |
| MAP-16 | `exportify.Track URI`<br>`spotify.spotify_track_uri` | `String`<br>`String` | `dim_tracks.track_id` | `String` | **Merged / Primary Key:** Deduplicated URI (`COALESCE(exportify.Track URI, spotify.spotify_track_uri)`). |
| MAP-17 | `exportify.ISRC` | `String` | `dim_tracks.isrc` | `String(12)` | **Direct Mapping:** Unique sound recording identifier (`NULL` if track is only in streaming history). |
| MAP-18 | `exportify.Track Name`<br>`spotify.master_metadata_track_name` | `String`<br>`String` | `dim_tracks.track_name` | `String` | **Coalesce / Precedence:** Prefer `exportify.Track Name`; fallback to `spotify.master_metadata_track_name`. |
| MAP-19 | `exportify.Artist Name(s)`<br>`spotify.master_metadata_album_artist_name` | `String`<br>`String` | `dim_tracks.artist_name` | `String` | **Coalesce / Precedence:** Prefer `exportify.Artist Name(s)`; fallback to `spotify.master_metadata_album_artist_name`. |
| MAP-20 | `exportify.Album Name`<br>`spotify.master_metadata_album_album_name` | `String`<br>`String` | `dim_tracks.album_name` | `String` | **Coalesce / Precedence:** Prefer `exportify.Album Name`; fallback to `spotify.master_metadata_album_album_name`. |
| MAP-21 | `exportify.Release Date` | `String` | `dim_tracks.release_date` | `Date` | **Type Cast / Clean:** Parse `YYYY-MM-DD`. For incomplete dates (`YYYY` or `YYYY-MM`), pad with `-01-01` or `-01`. |
| MAP-22 | `exportify.Duration (ms)` | `Whole number` | `dim_tracks.duration_ms` | `Int` | **Field Rename:** Total track length in milliseconds. |
| MAP-23 | `exportify.Popularity` | `Whole number` | `dim_tracks.popularity` | `Int` | **Direct Mapping:** Score from `0` to `100`. |
| MAP-24 | `exportify.Explicit` | `Boolean` | `dim_tracks.is_explicit` | `Boolean` | **Field Rename:** Standardized boolean naming convention. |
| MAP-25 | `exportify.Record Label` | `String` | `dim_tracks.record_label` | `String` | **Field Rename:** Standardized snake_case naming. |
| MAP-26 | `exportify.Danceability`<br>`exportify.Energy`<br>`exportify.Loudness`<br>`exportify.Speechiness`<br>`exportify.Acousticness`<br>`exportify.Instrumentalness`<br>`exportify.Liveness`<br>`exportify.Valence`<br>`exportify.Tempo` | `String` | `dim_tracks.danceability`<br>`dim_tracks.energy`<br>`dim_tracks.loudness`<br>`dim_tracks.speechiness`<br>`dim_tracks.acousticness`<br>`dim_tracks.instrumentalness`<br>`dim_tracks.liveness`<br>`dim_tracks.valence`<br>`dim_tracks.tempo` | `Decimal / Float` | **Type Cast:** Cast string representations of audio features to numeric `FLOAT` / `DECIMAL`. |
| MAP-27 | `exportify.Key`<br>`exportify.Mode`<br>`exportify.Time Signature` | `Whole number` | `dim_tracks.musical_key`<br>`dim_tracks.mode`<br>`dim_tracks.time_signature` | `Int` | **Field Rename:** Standardized snake_case (`key` renamed to `musical_key` to avoid SQL reserved keyword). |
| MAP-28 | `exportify.Added By`<br>`exportify.Added At` | `String`<br>`String` | `N/A` | `N/A` | **Dropped (Context Mismatch):** Playlist-specific metadata omitted from global track dimension. |
| **NORMALIZED GENRES: `dim_genres` & `bridge_track_genres`** | | | | | |
| MAP-29 | `N/A` | `N/A` | `dim_genres.genre_id` | `Int` | **Generated (Surrogate Key):** Auto-incrementing Primary Key for unique genres. |
| MAP-30 | `exportify.Genres` | `String` | `dim_genres.genre_name` | `String` | **Normalized / Deduplicated:** Split string by `,`, trim whitespace, lowercase, filter empty strings, and select `DISTINCT`. |
| MAP-31 | `exportify.Track URI` | `String` | `bridge_track_genres.track_id` | `String` | **Foreign Key Lookup:** Maps to `dim_tracks.track_id`. |
| MAP-32 | `exportify.Genres` | `String` | `bridge_track_genres.genre_id` | `Int` | **Exploded / Foreign Key Lookup:** Unnest comma-separated list into rows and join to `dim_genres` on `genre_name`. |
| **MANUAL DIMENSION: `dim_date`** | | | | | |
| MAP-33 | `N/A` | `N/A` | `dim_date.date_key` | `Int` | **Generated (Seed):** Primary Key in `YYYYMMDD` format. |
| MAP-34 | `N/A` | `N/A` | `dim_date.full_date` | `Date` | **Generated (Seed):** Continuous calendar dates covering full streaming history range. |
| MAP-35 | `N/A` | `N/A` | `dim_date.year`<br>`dim_date.month`<br>`dim_date.day_of_week` | `Int`<br>`Int`<br>`String` | **Derived (Seed):** Calendar attributes extracted from `full_date` for BI slicing. |
