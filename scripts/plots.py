import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# Default visualization style
sns.set_theme(style="whitegrid")


# Audio features used in the analysis
AUDIO_FEATURES = [
    "danceability",
    "energy",
    "valence",
    "acousticness",
    "instrumentalness",
    "liveness",
    "speechiness",
    "tempo",
    "loudness"
]


# 1. Distribution of track popularity
def plot_popularity_distribution(data):

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.histplot(
        data=data,
        x="popularity",
        bins=20,
        kde=True,
        ax=ax
    )

    ax.set_title("Distribution of Track Popularity")
    ax.set_xlabel("Popularity")
    ax.set_ylabel("Number of Tracks")

    fig.tight_layout()

    return fig


# 2. Number of tracks by popularity category
def plot_popularity_categories(data):

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.countplot(
        data=data,
        x="popularity_category",
        order=["Low", "Medium", "High"],
        ax=ax
    )

    ax.set_title("Tracks by Popularity Category")
    ax.set_xlabel("Popularity Category")
    ax.set_ylabel("Number of Tracks")

    fig.tight_layout()

    return fig


# 3. Distribution of audio features
def plot_audio_distributions(data):

    fig, axes = plt.subplots(3, 3, figsize=(15, 11))

    for feature, ax in zip(AUDIO_FEATURES, axes.flatten()):

        sns.histplot(
            data=data,
            x=feature,
            bins=30,
            ax=ax
        )

        ax.set_title(feature.capitalize())
        ax.set_ylabel("Number of Tracks")

    fig.suptitle("Distribution of Audio Features", fontsize=16)
    fig.tight_layout()

    return fig


# 4. Correlation heatmap
def plot_audio_heatmap(data):

    audio_corr = data[
        AUDIO_FEATURES + ["popularity"]
    ].corr()

    fig, ax = plt.subplots(figsize=(11, 8))

    sns.heatmap(
        audio_corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        ax=ax
    )

    ax.set_title(
        "Correlation Between Audio Features and Track Popularity"
    )

    fig.tight_layout()

    return fig


# 5. Audio feature correlations with track popularity
def plot_audio_correlations(data):

    popularity_corr = (
        data[AUDIO_FEATURES + ["popularity"]]
        .corr()["popularity"]
        .drop("popularity")
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    popularity_corr.plot(kind="barh", ax=ax)

    ax.axvline(0, color="black", linewidth=1)
    ax.set_title("Audio Feature Correlations with Track Popularity")
    ax.set_xlabel("Pearson Correlation")
    ax.set_ylabel("Audio Feature")
    ax.set_xlim(-1, 1)

    fig.tight_layout()

    return fig


# 6. Artist popularity vs track popularity
def plot_artist_popularity(data):

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.scatterplot(
        data=data,
        x="artist_popularity",
        y="popularity",
        alpha=0.15,
        s=15,
        ax=ax
    )

    ax.set_title("Artist Popularity vs Track Popularity")
    ax.set_xlabel("Average Artist Popularity")
    ax.set_ylabel("Track Popularity")

    fig.tight_layout()

    return fig


# 7. Artist followers vs track popularity
def plot_artist_followers(data):

    plot_data = data.copy()

    # Log transformation of artist followers
    plot_data["log_followers"] = np.log1p(
        plot_data["artist_followers"]
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.scatterplot(
        data=plot_data,
        x="log_followers",
        y="popularity",
        alpha=0.15,
        s=15,
        ax=ax
    )

    ax.set_title("Artist Followers vs Track Popularity")
    ax.set_xlabel("Log of Average Artist Followers")
    ax.set_ylabel("Track Popularity")

    fig.tight_layout()

    return fig


# 8. Top genres by average track popularity
def plot_top_genres(data, min_tracks=100):

    genre_data = data[
        ["id", "genres", "popularity"]
    ].explode("genres")

    genre_data = genre_data.dropna(subset=["genres"])

    genre_summary = genre_data.groupby("genres").agg(
        average_popularity=("popularity", "mean"),
        track_count=("id", "nunique")
    )

    top_genres = (
        genre_summary[
            genre_summary["track_count"] >= min_tracks
        ]
        .sort_values("average_popularity", ascending=False)
        .head(10)
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(10, 6))

    if not top_genres.empty:

        sns.barplot(
            data=top_genres,
            x="average_popularity",
            y="genres",
            ax=ax
        )

    else:
        ax.text(
            0.5, 0.5,
            "No genres meet the minimum track requirement.",
            ha="center",
            va="center",
            transform=ax.transAxes
        )

    ax.set_title("Top 10 Genres by Average Track Popularity")
    ax.set_xlabel("Average Track Popularity")
    ax.set_ylabel("Genre")
    ax.set_xlim(0, 100)

    fig.tight_layout()

    return fig


# 9. Track popularity by album type
def plot_album_type(data):

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.boxplot(
        data=data,
        x="album_type",
        y="popularity",
        ax=ax
    )

    ax.set_title("Track Popularity by Album Type")
    ax.set_xlabel("Album Type")
    ax.set_ylabel("Track Popularity")

    fig.tight_layout()

    return fig


# 10. Average track popularity by release year
def plot_yearly_popularity(data, min_tracks=100):

    yearly_summary = data.groupby("release_year").agg(
        average_popularity=("popularity", "mean"),
        track_count=("id", "nunique")
    ).reset_index()

    yearly_summary = yearly_summary[
        yearly_summary["track_count"] >= min_tracks
    ]

    fig, ax = plt.subplots(figsize=(12, 5))

    if not yearly_summary.empty:

        sns.lineplot(
            data=yearly_summary,
            x="release_year",
            y="average_popularity",
            marker="o",
            ax=ax
        )

    else:
        ax.text(
            0.5, 0.5,
            "No release years meet the minimum track requirement.",
            ha="center",
            va="center",
            transform=ax.transAxes
        )

    ax.set_title("Average Track Popularity by Release Year")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Average Track Popularity")

    fig.tight_layout()

    return fig