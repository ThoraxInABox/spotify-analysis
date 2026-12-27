# Data Dictionary

The tables below are based on **raw** data, except seeds.
Hence, field names and data types may be inconsistent.

---

## Spotify Extended Streaming History (fact_streams)

| **Folder Name** | **File Type** | **Source** |
| --- | --- | --- |
| Spotify Extended Streaming History | .json | Spotify |


| **Field Name** | **Data Type** | **Description** | **Example** |
| --- | --- | --- | --- |
| ts | DateTime | Timestamp indicating when the track stopped playing | 2026-12-30T12:30:00 |
| username | String | This field is your Spotify username | xxx |
| platform | String | This field is the platform used when streaming the track | Android OS, Google Chromecast  |
| ms_played | Whole number | This field is the number of milliseconds the stream was played | 1567 |
| conn_country | String | This field is the country code of the country where the stream was played | SE - Sweden |
| Ip_addr_decrypted | String | This field contains the IP address logged when streaming the track | 77.333.333.333 | 
| user_agent_decrypted | String | This field contains the user agent used when streaming the track | a browser, like Mozilla Firefox, or Safari |
| master_metadata_track_name | String | This field is the name of the track | Blinding Lights |
| master_metadata_album_artist_name | String | This field is the name of the artist, band or podcast | The Weeknd |
| master_metadata_album_album_name | String | This field is the name of the album of the track | After Hours |
| spotify_track_uri | String | A Spotify URI, uniquely identifying the track in the form of “spotify:track:<base-62 string>” | spotify:track:5xXvWxxx |
| epsisode_name | String | This field contains the name of the episode of the podcast | Ornithology (BIRDS) with James Maley | 
| episode_show_name | String | This field contains the name of the episode of the podcast | Ologies with Arie Ward |
| spotify_episode_uri | String | A Spotify Episode URI, uniquely identifying the podcast episode in the form of “spotify:episode:<base-62 string>” | spotify:episode:5xXvWxxx |
| reason_start | String | This field is a value telling why the track started | trackdone |
| reason_end | String | This field is a value telling why the track ended | endplay |
| shuffle | Boolean | This field has the value True or False depending on if shuffle mode was used when playing the track | TRUE |
| skipped | Boolean | This field indicates if the user skipped to the next song | FALSE |
| offline | Boolean | This field indicates whether the track was played in offline mode | TRUE |
| offline_timestamp | | This field is a timestamp of when offline mode was used, if used | |
| incognito_mode | Boolean | This field indicates whether the track was played during a private session | TRUE |


## Metadata Files

### Exportify (dim_tracks)

| **Folder Name** | **File Type** | **Source** | 
| --- | --- | --- | 
| [Playlist Name] | .csv | Exportify |


| **Field Name** | **Data Type** | **Description** | **Example** | **Comment** | 
| --- | --- | --- | --- | --- | 
| Track URI | String | A Spotify URI, uniquely identifying the track | “spotify:track:<base-62 string>” | | 
| ISRC | String | A unique 12-character alphanumeric code used to identify a specific sound recording | USRC17607839 | |
| Track Name | String | This field is the name of the track | Pas de Dialogue | |
| Album Name | String | This field is the name of the album of the track | Marzipan | |
| Artist Name(s) | String | This field is the name of the artist | Charif Megarbane | |
| Release Date | String | Date when the album or single containing the track was released | 2014-03-28 | Some release dates are incomplere |
| Duration (ms) | Whole number | Length of the track in milliseconds | 215000 | |
| Popularity | Whole number | Spotify popularity score | 85 | Range: 0-100, higher values indicate greater popularity |
| Explicit | Boolean | Indicates whether the track contains explicit content | FALSE | TRUE = explicit; FALSE = not marked as explicit |
| Added By | String | Spotify user ID of the account that added the track to the playlist | hmzn25xyasxx | |
| Added At | String | Timestamp indicating when the track was added to the playlist | 2026-12-30T12:30:00 | |
| Genres | String | Music genres associated with the track's artist(s) | french jazz, black metal  | Multiple genres per line |
| Record Label | String | Name of the record label responsible for releasing the track or album | Republic Records | |
| Danceability | String | Measures how suitable a track is for dancing based on musical elements such as tempo, rhythm stability, beat strength, and regularity | 0.735 | Range: 0.0-1.0 ; higher values indicating greater danceability |
| Energy | String | Measures the perceived intensity and activity of a track | 0.842 | Range: 0.0-1.0 ; higher values indicate more energetic music | Decimal | 
| Key | Whole number | Represents the musical key of the track using pitch-class notation | 5 | Range: 0-11 ; 0 = C, 1 = C♯, 2 = D, etc. A value of -1 indicates that the key could not be detected |
| Loudness | String | Overall loudness of the track measured in decibels (dB) | -6.45 | Values are typically negative, with values closer to 0 indicating louder recordings |
| Mode | Whole number | Indicates the modality of the track's musical key | 1 | A value of 1 represents major mode, while 0 represents minor mode | |
| Speechiness | String | Measures the presence of spoken words in a track | 0.0308 | Values closer to 1.0 indicate more speech-like content | Decimal |
| Acousticness | String | A confidence measure indicating whether a track is acoustic | 0.267 | Range: 0.0-1.0 ; higher values indicating a greater likelihood that the track is acoustic |
| Instrumentalness | String | Predicts whether a track contains no vocals | 0.916 | Higher values indicate a greater likelihood that the track is instrumental. Values above 0.5 generally represent instrumental tracks |
| Liveness | String | Estimates the presence of an audience in the recording | 0.28 | Higher values indicate a greater probability that the track was performed live | Decimal |
| Valence | String | Measures the musical positiveness conveyed by a track | 0.688 | Higher values indicate more positive, cheerful, or euphoric music, while lower values indicate more negative or melancholic music |
| Tempo | String | Represents the estimated overall speed or pace of a track | 105.915 | Measured in beats per minute (BPM) |
| Time Signature | Whole number | Estimated number of beats per measure in a track | 4 | A value of 4 typically represents a 4/4 time signature |


## Seeds

### Country Reference (`dim_country`)

| **Table / File Name** | **File Type** | **Source** |
| --- | --- | --- |
| ISO-3166 | .csv | ISO-3166 Reference |


| **Field Name** | **Data Type** | **Description** | **Example** | 
| --- | --- | --- | --- | --- |
| name | String | Official or commonly used country or territory name | Angola |
| alpha-2 | String | Two-letter country code defined by ISO 3166-1 | AO |
| alpha-3 | String | Three-letter country code defined by ISO 3166-1 | AGO |
| country-code | Whole number | Three-digit numeric country or territory code defined by ISO 3166-1 | 24 |
| iso_3166-2 | String | Country-level prefix used in ISO 3166-2 subdivision codes | ISO 3166-2:AO |
| region | String | Geographic region assigned to the country or territory according to UN M49 | Africa |
| sub-region | String | Geographic subregion assigned to the country or territory according to UN M49 | Sub-Saharan Africa |
| intermediate-region | String | Intermediate geographic region assigned according to UN M49 | Middle Africa |
| region-code | Whole number | Three-digit UN M49 code identifying the geographic region | 2 |
| sub-region-code | Whole number | Three-digit UN M49 code identifying the geographic subregion | 202 |
| intermediate-region-code | Whole number | Three-digit UN M49 code identifying the intermediate geographic region | 17 |


### Calendar Dimension (`dim_date`)

| **Table / File Name** | **Generation Method** | **Source** |
| --- | --- | --- |
| dim_date | SQL Seed / Generated | Manual / Derived |

| **Field Name** | **Data Type** | **Description** | **Example** | **Comment** |
| --- | --- | --- | --- | --- |
| date_key | Whole number | Primary key representing the date in YYYYMMDD integer format | 20261230 | Joins to `fact_streams.date_key` |
| full_date | Date | Continuous calendar date covering the full streaming history range | 2026-12-30 | Marked as Date Table in Power BI semantic model |
| year | Whole number | Four-digit calendar year | 2026 | |
| quarter | Whole number | Calendar quarter number | 4 | Range: 1–4 |
| quarter_name | String | Formatted calendar quarter label | Q4 | |
| month | Whole number | Calendar month number | 12 | Range: 1–12 |
| month_name | String | Full name of the calendar month | December | Sorted by `month` column |
| month_short | String | Three-letter abbreviated month name | Dec | Sorted by `month` column |
| year_month | String | Year and zero-padded month for chronological trend axes | 2026-12 | |
| week_of_year | Whole number | ISO week number within the calendar year | 53 | Range: 1–53 |
| day_of_month | Whole number | Day number within the month | 30 | Range: 1–31 |
| day_of_week | Whole number | Numeric day of the week (ISO standard: Monday = 1, Sunday = 7) | 3 | Used to sort `day_name` |
| day_name | String | Full name of the day of the week | Wednesday | Sorted by `day_of_week` column |
| is_weekend | Boolean | Indicates whether the date falls on a Saturday or Sunday | FALSE | TRUE = weekend; FALSE = weekday |


