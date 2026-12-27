# Music Analytics Dashboard — Data Model

The Power BI semantic model uses a **star schema** with a **track-to-genre bridge**. The diagram below uses Mermaid ER syntax and renders in GitHub Markdown and compatible editors.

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

## Relationship Mapping

| Fact / bridge column | Dimension column | Cardinality | Filtering |
| --- | --- | --- | --- |
| `fact_streams.track_id` | `dim_tracks.track_id` | Many-to-one | Single, dimension to fact |
| `fact_streams.date_key` | `dim_date.date_key` | Many-to-one | Single, dimension to fact |
| `fact_streams.country_code` | `dim_country.country_code` | Many-to-one | Single, dimension to fact |
| `bridge_track_genres.track_id` | `dim_tracks.track_id` | Many-to-one | Single by default |
| `bridge_track_genres.genre_id` | `dim_genres.genre_id` | Many-to-one | Single by default |

