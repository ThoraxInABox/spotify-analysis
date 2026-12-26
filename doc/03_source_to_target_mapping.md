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