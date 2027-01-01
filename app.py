import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

from scripts.data_loader import (
    DB_PATH, load_data, get_top_artists, get_top_tracks
)
from scripts.custom_functions import (
    classify_popularity, classify_artist_reach, summarize_artist_reach
)
from scripts.plots import (
    AUDIO_FEATURES, plot_popularity_distribution,
    plot_popularity_categories, plot_audio_distributions,
    plot_audio_heatmap, plot_audio_correlations, plot_artist_popularity,
    plot_artist_followers, plot_top_genres, plot_album_type,
    plot_yearly_popularity
)
from scripts.interpretations import FINDINGS

from scripts.auth import require_login, show_logout

# Page configuration
GREEN = "#1DB954"
ICON_PATH = Path(__file__).parent / "assets" / "spotify_icon.png"

st.set_page_config(
    page_title="Spotify Music Popularity Analytics",
    page_icon=str(ICON_PATH) if ICON_PATH.exists() else "🎵",
    layout="wide"
)

# Green headings and metric labels; keep long text readable.
st.markdown("""
<style>
    h1, h2, h3, [data-testid="stMetricLabel"] p {
        color: #1DB954 !important;
    }
    .block-container {
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Style the existing Matplotlib and Seaborn plotting functions.
# Correlation heatmaps retain their diverging palette.
sns.set_theme(
    style="darkgrid",
    palette=[GREEN],
    rc={
        "figure.facecolor": "#121212",
        "axes.facecolor": "#181818",
        "axes.edgecolor": "#444444",
        "axes.labelcolor": "#E5E5E5",
        "axes.titlecolor": GREEN,
        "text.color": "#F2F2F2",
        "xtick.color": "#D2D2D2",
        "ytick.color": "#D2D2D2",
        "grid.color": "#363636",
        "grid.linewidth": 0.7
    }
)

# Require authentication before displaying the dashboard
require_login()

@st.cache_data
def prepare_data():
    data = load_data()
    data["popularity_category"] = data["popularity"].apply(
        classify_popularity
    )
    data["artist_reach"] = data["artist_followers"].apply(
        classify_artist_reach
    )
    data["log_followers"] = np.log1p(data["artist_followers"])
    return data


def display_plot(fig):
    st.pyplot(fig)
    plt.close(fig)


# Display a chart and its full-dataset interpretation.
def analysis_section(title, plot_function, data, explanation, wide=False):
    st.subheader(title)
    if wide:
        display_plot(plot_function(data))
        st.markdown(FINDINGS[explanation])
    else:
        chart, notes = st.columns([3, 2], gap="medium")
        with chart:
            display_plot(plot_function(data))
        with notes:
            st.markdown(FINDINGS[explanation])
    st.divider()


if not DB_PATH.exists():
    st.error("Database not found. Run the analysis notebook first.")
    st.stop()

data = prepare_data()

st.title("Spotify Music Popularity Analytics")
st.markdown("**What Makes a Track Popular: How It Sounds, or Who Releases It?**")
st.write(
    "This project explores what makes a track popular by examining "
    "its musical characteristics and the artists behind it. Using "
    "Spotify data on tracks, artists and albums, the analysis compares "
    "how these different factors are associated with track popularity.\n\n"
    "The dashboard allows users to explore the results interactively "
    "using different filters and compare popularity across groups of tracks."
)

# Display user account and logout option
show_logout()

# Sidebar filters
st.sidebar.header("Filters")
min_year = int(data["release_year"].min())
max_year = int(data["release_year"].max())

year_range = st.sidebar.slider(
    "Release year", min_value=min_year, max_value=max_year,
    value=(min_year, max_year)
)
popularity_range = st.sidebar.slider(
    "Track popularity", min_value=0, max_value=100, value=(0, 100)
)
album_types = sorted(data["album_type"].dropna().unique().tolist())
selected_album_types = st.sidebar.multiselect(
    "Album type", options=album_types,
    help="Leave empty to include all album types."
)
all_genres = sorted(data["genres"].explode().dropna().unique().tolist())
selected_genres = st.sidebar.multiselect(
    "Artist genre", options=all_genres,
    help="Leave empty to include tracks with or without genre information."
)

filtered_data = data[
    data["release_year"].between(*year_range)
    & data["popularity"].between(*popularity_range)
].copy()
if selected_album_types:
    filtered_data = filtered_data[
        filtered_data["album_type"].isin(selected_album_types)
    ]
if selected_genres:
    filtered_data = filtered_data[
        filtered_data["genres"].apply(
            lambda genres: any(genre in genres for genre in selected_genres)
        )
    ]

st.sidebar.divider()
st.sidebar.write(f"Showing {len(filtered_data):,} of {len(data):,} tracks")
st.sidebar.caption("Recorded popularity scores; releases up to 2019.")

if filtered_data.empty:
    st.warning("No tracks match the selected filters. Try a wider selection.")
    st.stop()

st.success(
    "Charts, metrics and the audience summary update based on the sidebar filters. "
    "The written explanations describe the full dataset, "
    "so filtered results may differ. " 
    "Artist and track rankings have their own year selector. "
)

# Summary metrics
high_tracks = (filtered_data["popularity_category"] == "High").sum()
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total tracks", f"{len(filtered_data):,}")
col2.metric("Average popularity", f"{filtered_data['popularity'].mean():.2f}")
col3.metric("Median popularity", f"{filtered_data['popularity'].median():.0f}")
col4.metric("Highly popular tracks", f"{high_tracks:,}")

st.divider()

overview, audio, artists, findings = st.tabs([
    "Overview", "Audio Analysis", "Artist Analysis", "Research Findings"
])

has_variation = (
    len(filtered_data) >= 2
    and filtered_data["popularity"].nunique() > 1
)

with overview:
    st.header("Popularity and release characteristics")

    analysis_section(
        "Distribution of track popularity", plot_popularity_distribution,
        filtered_data, "distribution"
    )
    analysis_section(
        "Popularity categories", plot_popularity_categories,
        filtered_data, "categories"
    )
    analysis_section(
        "Top genres by average popularity", plot_top_genres,
        filtered_data, "genres"
    )
    analysis_section(
        "Popularity by album type", plot_album_type, filtered_data, "albums"
    )
    analysis_section(
        "Popularity by release year", plot_yearly_popularity,
        filtered_data, "years"
    )

with audio:
    st.header("How it sounds")

    analysis_section(
        "Audio feature distributions", plot_audio_distributions,
        filtered_data, "audio_distributions", wide=True
    )

    if has_variation:
        analysis_section(
            "Relationships between audio features", plot_audio_heatmap,
            filtered_data, "heatmap", wide=True
        )
        analysis_section(
            "Audio features and track popularity", plot_audio_correlations,
            filtered_data, "audio_correlations"
        )
    else:
        st.info("There is insufficient variation to calculate correlations.")

with artists:
    st.header("Who releases it")

    analysis_section(
        "Artist popularity and track popularity", plot_artist_popularity,
        filtered_data, "artist_popularity"
    )
    analysis_section(
        "Artist followers and track popularity", plot_artist_followers,
        filtered_data, "followers"
    )

    st.subheader("Popularity by artist audience size")
    st.caption(
        "Small: below 10,000 followers · Medium: 10,000–99,999 · "
        "Large: 100,000 or more (average across credited artists)."
    )
    reach_summary = summarize_artist_reach(filtered_data)
    st.dataframe(
        reach_summary.rename(columns={
            "artist_reach": "Audience size",
            "total_tracks": "Total tracks",
            "average_popularity": "Average popularity",
            "high_popularity_tracks": "Highly popular tracks",
            "high_popularity_percentage": "Highly popular (%)"
        }).round(2),
        hide_index=True
    )
    st.markdown(FINDINGS["reach"])

    st.divider()

    st.header("Artist and track rankings")
    st.write(
        "Compare tracks released in a selected year using their recorded "
        "popularity scores. These SQL rankings use the entire database for the "
        "chosen year, independently of the sidebar filters."
    )

    available_years = sorted(
        data["release_year"].dropna().astype(int).unique().tolist(),
        reverse=True
    )
    col1, col2 = st.columns(2)
    with col1:
        selected_year = st.selectbox(
            "Ranking release year", available_years,
            index=available_years.index(2018) if 2018 in available_years else 0
        )
    with col2:
        min_tracks = st.number_input(
            "Minimum tracks per artist", min_value=1, value=5, step=1
        )

    top_artists = get_top_artists(int(selected_year), int(min_tracks))
    top_tracks = get_top_tracks(int(selected_year))

    left, right = st.columns(2)
    with left:
        st.subheader("Top artists")
        if top_artists.empty:
            st.info("No artists meet the minimum track requirement.")
        else:
            st.dataframe(top_artists.rename(columns={
                "artist_name": "Artist",
                "track_count": "Tracks",
                "average_popularity": "Average popularity"
            }), hide_index=True)
            leader = top_artists.iloc[0]
            st.write(
                f"Among eligible artists in {selected_year}, "
                f"{leader['artist_name']} has the highest average track "
                f"popularity ({leader['average_popularity']:.2f}) across "
                f"{leader['track_count']} tracks in the dataset."
            )
    with right:
        st.subheader("Top tracks")
        if top_tracks.empty:
            st.info("No tracks are available for this release year.")
        else:
            st.dataframe(top_tracks.rename(columns={
                "track_name": "Track", "artists": "Artists",
                "popularity": "Popularity", "release_year": "Release year"
            }), hide_index=True)
            leader = top_tracks.iloc[0]
            st.write(
                f"The highest recorded popularity among tracks released in "
                f"{selected_year} is {leader['popularity']:.0f}. "
                f"{leader['track_name']} is one track with this score."
            )

    st.caption(
        "These are rankings within the dataset, not historical Spotify charts "
        "or measures of global listening activity."
    )

with findings:
    st.header("Audio vs artist characteristics")

    st.write(
    "The individual Pearson correlations are compared by their "
    "absolute values, regardless of whether the relationships "
    "are positive or negative."
    )

    if has_variation:
        artist_features = [
            "artist_popularity", "artist_followers", "log_followers", "artist_count"
        ]
        all_features = AUDIO_FEATURES + artist_features
        combined_corr = (
            filtered_data[all_features + ["popularity"]].corr()["popularity"]
            .drop("popularity")
        )
        comparison = combined_corr.to_frame("Correlation")
        comparison["Absolute correlation"] = comparison["Correlation"].abs()
        comparison = comparison.sort_values("Absolute correlation", ascending=False)
        comparison.index.name = "Feature"
        st.dataframe(comparison.round(3))
        st.caption("This table updates with the sidebar selection.")
    else:
        st.info("There is insufficient variation to compare correlations.")

    st.markdown(FINDINGS["comparison"])
    st.divider()

    st.header("Conclusion")
    st.write(
        "The main objective of this analysis was to understand whether track "
        "popularity is more closely related to its musical characteristics "
        "or to the artist who releases it. \n\n"

        "The audio feature analysis showed that speechiness had the strongest "
        "negative correlation with track popularity (-0.309), while loudness "
        "had the strongest positive correlation (0.240). Other features, "
        "such as danceability, tempo and valence, showed relatively weak "
        "relationships with popularity. \n\n"

        "In comparison, artist popularity (0.721) and logarithmically "
        "transformed follower count (0.558) showed considerably stronger "
        "correlations with track popularity. The proportion of highly "
        "popular tracks also increased with artist audience size, from "
        "0.29% in the small audience group to 8.35% in the large audience "
        "group. Interestingly, the number of credited artists showed "
        "almost no correlation with track popularity. \n\n"

        "Differences were also observed across genres, album types and "
        "release years. Genres such as emo rap and Latin hip hop appeared "
        "among those with higher average popularity, while tracks released "
        "as singles generally had higher average popularity than those "
        "released as albums or compilations. \n\n"

        "Overall, the findings suggest that artist-related characteristics, "
        "particularly artist popularity and audience size, are more strongly "
        "associated with track popularity than the individual musical "
        "characteristics examined. Although musical features may still "
        "play a role, artist recognition appears to have a stronger "
        "relationship with popularity in this dataset."
    )

    st.subheader("Limitations")
    st.markdown("""
- **Correlation does not imply causation:** Artist popularity may 
  influence track popularity, but popular tracks may also contribute 
  to an artist becoming more popular.

- **Artist popularity calculation:** Spotify's artist popularity 
  score is partly based on the popularity of the artist's tracks, 
  which may contribute to the strong correlation between the 
  two measures.

- **Individual correlations:** The analysis examines individual 
  relationships between features and track popularity. It does 
  not measure the combined explanatory power of audio and 
  artist-related characteristics.

- **Dataset coverage:** The dataset only contains releases up to 
  2019, so the findings may not reflect more recent music industry 
  trends.

- **Popularity scores:** The scores represent the values recorded 
  when the dataset was collected rather than how popular tracks 
  actually were at the time of their release.

- **Missing genre information:** Approximately 16.9% of tracks 
  have no assigned genre. Additionally, genres are based on 
  credited artists rather than being independently assigned 
  to individual tracks.

- **Other influencing factors:** Marketing, playlist placement 
  and social media exposure were not included in the dataset, 
  even though they could also influence track popularity.
""")
