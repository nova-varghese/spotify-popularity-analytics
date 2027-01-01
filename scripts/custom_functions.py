import pandas as pd


# Classify tracks based on their popularity score
def classify_popularity(popularity):
    if popularity < 40:
        return "Low"
    elif popularity < 70:
        return "Medium"
    else:
        return "High"


# Classify artist audience size based on follower count
def classify_artist_reach(followers):

    if pd.isna(followers):
        return "Unknown"

    elif followers < 10000:
        return "Small"

    elif followers < 100000:
        return "Medium"

    else:
        return "Large"

# Summarize track popularity by artist audience size
def summarize_artist_reach(data):
    results = []

    for category in ["Small", "Medium", "Large"]:

        group = data[data["artist_reach"] == category]

        total_tracks = len(group)

        if total_tracks == 0:
            continue

        high_popularity_tracks = len(
            group[group["popularity_category"] == "High"]
        )

        high_popularity_percentage = (
            high_popularity_tracks / total_tracks * 100
        )

        results.append({
            "artist_reach": category,
            "total_tracks": total_tracks,
            "average_popularity": group["popularity"].mean(),
            "high_popularity_tracks": high_popularity_tracks,
            "high_popularity_percentage": high_popularity_percentage
        })

    return pd.DataFrame(results)