import spotipy
from spotipy.oauth2 import SpotifyOAuth

from config import (
    SPOTIFY_CLIENT_ID,
    SPOTIFY_CLIENT_SECRET,
    SPOTIFY_REDIRECT_URI,
    SPOTIFY_CACHE_PATH,
)


def main():
    auth_manager = SpotifyOAuth(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET,
        redirect_uri=SPOTIFY_REDIRECT_URI,
        scope="user-top-read",
        cache_path=str(SPOTIFY_CACHE_PATH),
    )
    sp = spotipy.Spotify(auth_manager=auth_manager)

    user = sp.current_user()
    print("Connected as:", user["display_name"])
    print()

    # time_range options: short_term (~4 weeks), medium_term (~6 months), long_term (~1 year)
    results = sp.current_user_top_artists(limit=10, time_range="medium_term")

    print("Top 10 artists (last ~6 months):")
    for i, artist in enumerate(results["items"], start=1):
        genres = artist["genres"][:3]
        if genres:
            genre_text = ", ".join(genres)
        else:
            genre_text = "no genres listed"
        print(f"{i:>2}. {artist['name']}  ({genre_text})")


if __name__ == "__main__":
    main()

