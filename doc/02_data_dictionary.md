# Data Dictionary

---

## Spotify Extended Streaming History

| Field Name | Data Type | Description | Example |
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