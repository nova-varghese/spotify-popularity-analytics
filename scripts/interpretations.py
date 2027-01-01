
# Full-dataset interpretations for the Streamlit dashboard

FINDINGS = {
    "distribution": """
The distribution of track popularity peaks around 40, with a 
mean of 39.78 and a median of 41. The middle half of the tracks 
have popularity scores between 29 and 52, showing that most 
tracks in the dataset have relatively low to moderate popularity.

Tracks with popularity scores of 70 or higher are relatively 
uncommon. This provides a useful starting point for examining 
whether musical or artist-related characteristics are associated 
with higher track popularity.
""",

    "categories": """
The tracks are divided into three popularity categories: 
Low (0–39), Medium (40–69) and High (70–100). These thresholds 
are used for descriptive purposes and are not official 
Spotify categories.

The low and medium categories contain a similar number of 
tracks, with 48,544 and 50,286 tracks respectively. In comparison, 
only 3,109 tracks, approximately 3% of the dataset, fall into 
the high popularity category.

The relatively small proportion of highly popular tracks 
provides useful context for examining how popularity differs 
across artist audience groups.
""",

    "audio_distributions": """
The distributions show that tracks generally have moderate 
to high danceability and energy, with average values of 
0.588 and 0.586 respectively. The average tempo is approximately 
119 BPM, while valence is more varied, reflecting a range 
of musical moods.

Instrumentalness and speechiness are concentrated around 
lower values, suggesting that many tracks contain vocals 
but relatively little spoken content. Acousticness varies 
considerably, while liveness is generally low.

These distributions describe the musical characteristics 
of the dataset but do not indicate whether individual 
audio features are associated with track popularity.
""",

    "heatmap": """
The correlation heatmap shows the strength and direction 
of linear relationships between audio features and 
track popularity.

Energy and loudness have a strong positive correlation (0.78), 
while energy and acousticness have a strong negative correlation 
(-0.72). This indicates that more energetic tracks tend to 
be louder and less acoustic.

However, although several audio features are strongly related 
to one another, their correlations with track popularity 
are considerably weaker. A strong relationship between 
musical characteristics does not necessarily translate 
into a strong association with popularity.
""",

    "audio_correlations": """
Speechiness has the strongest negative correlation with 
track popularity (-0.309), suggesting that tracks containing 
more spoken content tend to have lower popularity scores.

Loudness has the strongest positive correlation (0.240), 
followed by energy (0.154).

Interestingly, danceability, tempo and valence show very weak 
linear relationships with popularity, despite being commonly 
used to describe musical characteristics.

Overall, none of the individual audio features examined 
show particularly strong linear associations with track popularity. 
However, this does not rule out more complex relationships.
""",

    "artist_popularity": """
The scatter plot shows a clear positive relationship between 
artist popularity and track popularity. Tracks credited to 
more popular artists generally tend to achieve higher 
popularity scores.

The Pearson correlation of 0.721 is substantially higher 
than that of any individual audio feature examined.

However, considerable variation remains even among highly 
popular artists, with some tracks receiving relatively low 
popularity scores. This suggests that artist recognition 
is strongly associated with track popularity but does not 
guarantee success.

This relationship should also be interpreted cautiously 
because Spotify's artist popularity score is partly based 
on the popularity of the artist's tracks.
""",

    "followers": """
Artist follower counts vary considerably, ranging from zero 
to millions. A logarithmic transformation is applied to 
reduce the effect of extremely large values and make the 
relationship easier to visualize.

The logarithmically transformed follower count has a 
correlation of 0.558 with track popularity, compared to 
0.305 for the original follower count.

Tracks associated with larger artist audiences generally 
tend to achieve higher popularity scores. However, the 
spread of observations shows that having a large 
audience does not guarantee high track popularity.

For tracks with multiple credited artists, follower count 
represents the average across those artists.
""",

    "genres": """
Among genres represented by at least 100 tracks, emo rap 
(63.37), Miami hip hop (63.29) and trap latino (63.24) 
have the highest average popularity scores. Several hip hop 
and Latin music genres also appear among the top ten.

However, a high average popularity score does not necessarily 
mean that a genre is the most common in the dataset. 
The ranking reflects the average popularity of tracks 
associated with each genre rather than genre frequency.

These results should also be interpreted with caution 
because genres are obtained from credited artists, tracks 
can be associated with multiple genres, and approximately 
16.9% of tracks have no assigned genre information.
""",

    "albums": """
Tracks released as singles have the highest average popularity 
(41.99), followed by tracks released as albums (38.69) 
and compilations (34.64). A similar pattern can be observed 
in their median popularity scores.

However, the distributions overlap considerably, and each 
album type contains both low- and high-popularity tracks.

This suggests that release format is associated with some 
differences in popularity, but it cannot independently 
explain why individual tracks achieve higher popularity.
""",

    "years": """
Average track popularity fluctuates considerably across 
release years. A decline can be observed between the 
mid-2000s and early 2010s, followed by an increase 
towards 2018.

However, the number of tracks varies considerably between 
release years, with 77.1% of the dataset consisting of 
tracks released from 2010 onwards. Only years represented 
by at least 100 tracks are included in the comparison.

These differences may partly reflect the composition of 
the dataset rather than broader music industry trends.

The graph compares recorded popularity scores grouped by 
release year rather than historical popularity measurements 
from those years.
""",

    "reach": """
Average track popularity increases with artist audience size, 
from 30.62 in the small audience group to 40.04 in the 
medium audience group and 50.81 in the large audience group.

A similar pattern can be observed in the proportion of 
highly popular tracks, which increases from 0.29% to 0.70% 
and 8.35% respectively.

Comparing percentages rather than absolute track counts 
provides a more meaningful comparison because the audience 
groups contain different numbers of tracks.

However, 121 highly popular tracks are still associated 
with smaller artist audiences, showing that a large 
audience is not necessary for a track to achieve 
high popularity.
""",

    "comparison": """
Artist popularity (0.721) and logarithmically transformed 
follower count (0.558) show the strongest individual 
correlations with track popularity.

In comparison, speechiness has the strongest absolute 
correlation among the audio features (0.309), followed 
by loudness (0.240). The number of credited artists shows 
almost no linear relationship with popularity (-0.004).

These findings suggest that artist recognition and audience 
size are more strongly associated with track popularity 
than the individual musical characteristics examined.

However, the results describe individual linear relationships 
and do not establish causation or measure the combined 
explanatory power of either group of characteristics.
"""
}
