import sqlite3
import json
import pandas as pd
from pathlib import Path
from contextlib import closing


# Database location
DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "processed"
    / "spotify_database.db"
)


# Connect to the SQLite database
def get_connection():
    return sqlite3.connect(DB_PATH)


# Load track, album and artist information
def load_data():
    track_query = """
        SELECT
            t.*,
            al.album_name,
            al.album_type,
            al.release_date,
            al.release_year
        FROM tracks t
        JOIN albums al
            ON t.album_id = al.album_id
    """

    artist_query = """
        SELECT
            ta.track_id,
            ar.artist_id,
            ar.artist_name,
            ar.artist_popularity,
            ar.followers,
            ar.genres
        FROM track_artists ta
        JOIN artists ar
            ON ta.artist_id = ar.artist_id
    """

    with closing(get_connection()) as conn:
        tracks = pd.read_sql_query(track_query, conn)
        artists = pd.read_sql_query(artist_query, conn)

    # Convert stored genre strings back into lists
    artists["genres"] = artists["genres"].apply(json.loads)

    # Aggregate artist information for each track
    artist_summary = (
        artists.groupby("track_id")
        .agg(
            artist_names=("artist_name", list),
            artist_popularity=("artist_popularity", "mean"),
            artist_followers=("followers", "mean"),
            artist_count=("artist_id", "nunique"),
            genres=("genres", lambda x: sorted({
                genre for genre_list in x
                for genre in genre_list
            }))
        )
        .reset_index()
    )

    # Combine track and artist information
    data = tracks.merge(
        artist_summary,
        on="track_id",
        how="left",
        validate="one_to_one"
    )

    # Maintain consistent column names with the notebook
    data = data.rename(columns={
        "track_id": "id",
        "track_name": "name"
    })

    return data


# Retrieve top artists for a selected release year
def get_top_artists(year, min_tracks=5):

    query = """
        SELECT
            ar.artist_name,
            COUNT(DISTINCT t.track_id) AS track_count,
            ROUND(AVG(t.popularity), 2) AS average_popularity
        FROM tracks t
        JOIN track_artists ta
            ON t.track_id = ta.track_id
        JOIN artists ar
            ON ta.artist_id = ar.artist_id
        JOIN albums al
            ON t.album_id = al.album_id
        WHERE al.release_year = ?
        GROUP BY ar.artist_id, ar.artist_name
        HAVING COUNT(DISTINCT t.track_id) >= ?
        ORDER BY average_popularity DESC, track_count DESC
        LIMIT 10
    """

    with closing(get_connection()) as conn:
        return pd.read_sql_query(
            query,
            conn,
            params=(year, min_tracks)
        )


# Retrieve top tracks for a selected release year
def get_top_tracks(year):

    query = """
        SELECT
            t.track_name,
            GROUP_CONCAT(ar.artist_name, ', ') AS artists,
            t.popularity,
            al.release_year
        FROM tracks t
        JOIN track_artists ta
            ON t.track_id = ta.track_id
        JOIN artists ar
            ON ta.artist_id = ar.artist_id
        JOIN albums al
            ON t.album_id = al.album_id
        WHERE al.release_year = ?
        GROUP BY t.track_id, t.track_name,
                 t.popularity, al.release_year
        ORDER BY t.popularity DESC, t.track_name
        LIMIT 10
    """

    with closing(get_connection()) as conn:
        return pd.read_sql_query(
            query,
            conn,
            params=(year,)
        )