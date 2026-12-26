SELECT
    fact_streams.spotify_track_uri AS track_uri,
    TRY_CAST(Danceability AS DECIMAL(5,4)) AS danceability
FROM fact_streams s,
dim_tracks t,
dim_date d,
dim_country c
WHERE fact_streams.spotify_track_uri = dim_tracks.spotify_track_uri,
      fact_streams.date_id = dim_date.date_id,
      fact_streams.country_id = dim_country.country_id
