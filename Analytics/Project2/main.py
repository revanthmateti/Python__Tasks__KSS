#   PROJECT NAME : IGN ANALYTICS - Exploring Game Review Trends
#   DATASET      : ign.csv  (score, genre, platform, release_year, ...)
#   TOOLS USED   : Pandas (data), NumPy (maths), Matplotlib (graphs)
#   STORY        : Video game reviews span decades and dozens of platforms
#                  and genres. In this project we load and clean the IGN
#                  dataset, visualize score trends and distributions, and
#                  uncover patterns in high scores and editor's choices.
#
#   HOW TO RUN   : Keep this script and ign.csv in the same folder, then
#                  run: python ign_analysis.py
#   NOTE         : All graphs are saved automatically inside the "graphs"
#                  folder with the exact filenames requested.
# =====================================================================
# IMPORTS  (everything the project needs, with the reason for each)
# =====================================================================
import os                          # to create the "graphs" output folder
import pandas as pd                # to load CSVs, clean data, group, filter, and aggregate
import numpy as np                 # for NumPy arrays and np.diff() calculations
import matplotlib.pyplot as plt    # to plot and save line, bar, pie, stacked, and histogram charts


# =====================================================================
# SETTINGS  (change them here only, nowhere else)
# =====================================================================
CSV_FILE = "ign.csv"               # input dataset filename
GRAPH_FOLDER = "graphs"            # folder where all generated graphs are saved

# Create the graphs directory; exist_ok=True prevents an error if it already exists
os.makedirs(GRAPH_FOLDER, exist_ok=True)


# =====================================================================
# SCENARIO 1 : Data Loading & Preprocessing
# =====================================================================
"""You are given the ign.csv dataset containing game reviews.
Tasks:
1. Load the dataset using Pandas.
2. Display:
   - First 5 rows (head())
   - Last 5 rows (tail())
   - Shape of dataset
3. Remove the unnecessary column:
   - "Unnamed: 0" (index column)
4. Check for missing values in:
   - score, genre, platform
5. Handle missing values:
   - Fill numeric column score with mean
   - Fill categorical column genre with mode
6. Ensure correct data types:
   - score -> float
   - release_year, release_month, release_day -> integer"""

print("\n" + "=" * 60)
print("SCENARIO 1 : Data Loading & Preprocessing")
print("=" * 60)

# 1. Load the dataset into a Pandas DataFrame
df = pd.read_csv(CSV_FILE)

# 2. Display first 5 rows, last 5 rows, and dataset shape (rows, columns)
print("\nFirst 5 rows:")
print(df.head())

print("\nLast 5 rows:")
print(df.tail())

print("\nDataset shape (rows, columns):", df.shape)

# 3. Remove the unnecessary "Unnamed: 0" column (exported row index from CSV)
# errors="ignore" ensures the code won't crash if the column is already absent
df = df.drop(columns=["Unnamed: 0"], errors="ignore")
print("\nColumns after dropping 'Unnamed: 0':", list(df.columns))

# 4. Check for missing (NaN) values in score, genre, and platform
cols_to_check = ["score", "genre", "platform"]
print("\nMissing values BEFORE cleaning (score, genre, platform):")
print(df[cols_to_check].isnull().sum())

# 5. Handle missing values:
# - Numeric column 'score': convert safely to numeric first, then fill NaNs with the mean
df["score"] = pd.to_numeric(df["score"], errors="coerce")
score_mean = df["score"].mean()
df["score"] = df["score"].fillna(score_mean)

# - Categorical column 'genre': mode()[0] picks the most frequent genre string
genre_mode = df["genre"].mode()[0]
df["genre"] = df["genre"].fillna(genre_mode)

# Also fill any missing platform cleanly just in case
df["platform"] = df["platform"].fillna("Unknown")

print("\nMissing values AFTER cleaning (score, genre, platform):")
print(df[cols_to_check].isnull().sum())

# 6. Ensure explicit data types: score -> float; year, month, day -> int
df["score"] = df["score"].astype(float)
df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce").fillna(0).astype(int)
df["release_month"] = pd.to_numeric(df["release_month"], errors="coerce").fillna(0).astype(int)
df["release_day"] = pd.to_numeric(df["release_day"], errors="coerce").fillna(0).astype(int)

print("\nData types after conversion:")
print(df[["score", "genre", "platform", "release_year", "release_month", "release_day"]].dtypes)


# =====================================================================
# SCENARIO 2 : Line Graph (Score Trend) + Save
# =====================================================================
"""You want to analyze how game scores change over time.
Tasks:
1. Group data by release_year.
2. Calculate average score per year using Pandas.
3. Convert results into NumPy arrays.
4. Plot a line graph:
   - X-axis -> release_year
   - Y-axis -> average score
5. Add:
   - Title: "Average Game Score Over Years"
   - Axis labels
6. Save the graph: plt.savefig("avg_score_trend.png")"""

print("\n" + "=" * 60)
print("SCENARIO 2 : Line Graph (Score Trend) + Save")
print("=" * 60)

# 1 & 2. Group by release_year and compute the mean review score per year
yearly_avg_score = df.groupby("release_year")["score"].mean().sort_index()
print("\nAverage score per year (preview):")
print(yearly_avg_score.round(2).head(10))

# 3. Convert the Pandas index and values into NumPy arrays
years_np = yearly_avg_score.index.to_numpy()
avg_scores_np = yearly_avg_score.to_numpy()

# 4 & 5. Plot line graph with required title and axis labels
plt.figure(figsize=(11, 5))
plt.plot(years_np, avg_scores_np, marker="o", linewidth=2, color="royalblue")
plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()

# 6. Save inside the graphs folder using the requested filename
plt.savefig(os.path.join(GRAPH_FOLDER, "avg_score_trend.png"))
plt.show()
plt.close()

# =====================================================================
# SCENARIO 3 : Filtering + Bar Chart + Save
# =====================================================================
"""You want to compare top platforms.
Tasks:
1. Filter dataset where:
   - score > 7
2. Count number of high-rated games per platform.
3. Select top 10 platforms using Pandas.
4. Convert data into NumPy arrays.
5. Plot a bar chart:
   - X-axis -> platform
   - Y-axis -> count of games
6. Rotate x-axis labels for readability.
Save the graph: plt.savefig("top_platforms_bar.png")"""

print("\n" + "=" * 60)
print("SCENARIO 3 : Filtering + Bar Chart + Save")
print("=" * 60)

# 1. Filter for high-rated games (score strictly greater than 7)
high_rated_games = df[df["score"] > 7]

# 2 & 3. Count high-rated games by platform and keep the top 10
top10_platforms = high_rated_games["platform"].value_counts().head(10)
print("\nTop 10 platforms by count of games with score > 7:")
print(top10_platforms)

# 4. Convert platform names and counts to NumPy arrays
top_platforms_np = top10_platforms.index.to_numpy()
top_platform_counts_np = top10_platforms.to_numpy()

# 5 & 6. Plot vertical bar chart and rotate X-axis labels for readability
plt.figure(figsize=(11, 6))
plt.bar(top_platforms_np, top_platform_counts_np, color="teal")
plt.title("Top 10 Platforms by High-Rated Games (Score > 7)")
plt.xlabel("Platform")
plt.ylabel("Number of High-Rated Games (Score > 7)")
plt.xticks(rotation=35, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "top_platforms_bar.png"))
plt.show()
plt.close()


# =====================================================================
# SCENARIO 4 : Aggregation + Pie Chart + Save
# =====================================================================
"""You want to analyze genre distribution.
Tasks:
1. Count the number of games per genre.
2. Select top 5 genres using Pandas.
3. Prepare labels and values.
4. Plot a pie chart:
   - Labels -> genre
   - Values -> count
5. Add percentage labels (autopct).
Save the graph: plt.savefig("genre_distribution.png")"""

print("\n" + "=" * 60)
print("SCENARIO 4 : Aggregation + Pie Chart + Save")
print("=" * 60)

# 1 & 2. Count games per genre and select the top 5
top5_genres = df["genre"].value_counts().head(5)
print("\nTop 5 genres by game count:")
print(top5_genres)

# 3. Prepare labels and values
genre_labels = top5_genres.index.tolist()
genre_values = top5_genres.to_numpy()

# 4 & 5. Plot pie chart with percentage labels (1 decimal place)
plt.figure(figsize=(8, 8))
plt.pie(
    genre_values,
    labels=genre_labels,
    autopct="%1.1f%%",
    startangle=140,
    shadow=False
)
plt.title("Top 5 Genres Distribution")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "genre_distribution.png"))
plt.show()
plt.close()


# =====================================================================
# SCENARIO 5 : Advanced Analysis + Multiple Graphs
# =====================================================================
"""You are asked to perform a detailed analysis of review patterns.

Part 1: Feature Engineering
1. Create a new column:
   - score_category:
     * score >= 9 -> "Excellent"
     * 7 <= score < 9 -> "Good"
     * < 7 -> "Average"
2. Convert editors_choice:
   - Y -> 1, N -> 0

Part 2: NumPy Analysis
3. Use NumPy to:
   - Calculate yearly score growth using np.diff() on average yearly scores

Part 3: Visualizations
Line Graph
4. Plot trend of:
   - Average score per release_year
Stacked Bar Chart
5. Show count of:
   - score_category per release_year
Histogram
6. Plot distribution of:
   - score

Part 4: Save All Graphs
plt.savefig("score_trend.png")
plt.savefig("score_category_stacked.png")
plt.savefig("score_distribution.png")

Part 5: Insights
Identify:
- Which years had highest scores
- Whether high scores increased over time
- If editors_choice correlates with high scores"""

print("\n" + "=" * 60)
print("SCENARIO 5 : Advanced Analysis + Multiple Graphs")
print("=" * 60)

# ---- Part 1: Feature Engineering ----
# 1. Categorize numeric score into Excellent (>= 9), Good (7 to < 9), Average (< 7)
conditions = [
    df["score"] >= 9.0,
    (df["score"] >= 7.0) & (df["score"] < 9.0),
    df["score"] < 7.0
]
categories = ["Excellent", "Good", "Average"]
df["score_category"] = np.select(conditions, categories, default="Average")

print("\nScore category counts:")
print(df["score_category"].value_counts())

# 2. Map editors_choice ("Y" -> 1, "N" -> 0) into a numeric indicator column
df["editors_choice_flag"] = (
    df["editors_choice"]
    .astype(str)
    .str.strip()
    .str.upper()
    .map({"Y": 1, "N": 0})
    .fillna(0)
    .astype(int)
)
print("\nEditors choice flag counts (1 = Y, 0 = N):")
print(df["editors_choice_flag"].value_counts())

# ---- Part 2: NumPy Analysis ----
# 3. np.diff(arr) computes consecutive differences: arr[i+1] - arr[i].
# For N years of average scores, np.diff returns N - 1 year-over-year changes.
yearly_score_growth = np.diff(avg_scores_np)
growth_period_labels = [f"{years_np[i]}->{years_np[i+1]}" for i in range(len(yearly_score_growth))]

print("\nYear-over-year average score growth (first 10 transitions):")
for label, diff_val in list(zip(growth_period_labels, yearly_score_growth))[:10]:
    print(f"  {label}: {diff_val:+.3f}")

# ---- Part 3 & Part 4: Visualizations & Saving ----

# 4. Line graph: Average score per release_year -> score_trend.png
plt.figure(figsize=(11, 5))
plt.plot(years_np, avg_scores_np, marker="s", linewidth=2, color="darkorange", label="Average Score")
plt.title("Average Score Trend Per Release Year")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_FOLDER, "score_trend.png"))
plt.show()
plt.close()

# 5. Stacked bar chart: Count of score_category per release_year -> score_category_stacked.png
category_by_year = pd.crosstab(df["release_year"], df["score_category"]).sort_index()
# Ensure consistent stacking order from bottom to top
ordered_cats = [c for c in ["Average", "Good", "Excellent"] if c in category_by_year.columns]
category_by_year = category_by_year[ordered_cats]

plt.figure(figsize=(12, 6))
bottom_tracker = np.zeros(len(category_by_year))
color_map = {"Average": "indianred", "Good": "steelblue", "Excellent": "seagreen"}

for cat in ordered_cats:
    vals = category_by_year[cat].to_numpy()
    plt.bar(
        category_by_year.index.to_numpy(),
        vals,
        bottom=bottom_tracker,
        label=cat,
        color=color_map.get(cat, None),
        width=0.75
    )
    bottom_tracker = bottom_tracker + vals

plt.title("Score Category Counts Per Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Reviewed Games")
plt.legend(title="Score Category")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_FOLDER, "score_category_stacked.png"))
plt.show()
plt.close()

# 6. Histogram: Distribution of score -> score_distribution.png
plt.figure(figsize=(10, 5))
plt.hist(df["score"].to_numpy(), bins=20, color="slateblue", edgecolor="black", alpha=0.85)
plt.title("Distribution of IGN Review Scores")
plt.xlabel("Score")
plt.ylabel("Frequency (Number of Games)")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_FOLDER, "score_distribution.png"))
plt.show()
plt.close()

# ---- Part 5: Insights ----
print("\n" + "-" * 60)
print("PART 5 : KEY INSIGHTS")
print("-" * 60)

# Insight 1: Which years had the highest average scores?
top_years = yearly_avg_score.sort_values(ascending=False).head(5)
print("\n1. Top 5 years with the highest average scores:")
for yr, sc in top_years.items():
    game_cnt = (df["release_year"] == yr).sum()
    print(f"   - {yr}: average score = {sc:.2f} (across {game_cnt} reviews)")

# Insight 2: Did high scores increase over time?
# Compare the share of "Excellent" (score >= 9) games in earlier vs. later years
cat_share = category_by_year.div(category_by_year.sum(axis=1), axis=0) * 100
if "Excellent" in cat_share.columns:
    early_exc = cat_share.loc[cat_share.index <= 2000, "Excellent"].mean()
    recent_exc = cat_share.loc[cat_share.index >= 2011, "Excellent"].mean()
    print("\n2. Trend in high scores ('Excellent', score >= 9) over time:")
    print(f"   - Average 'Excellent' share up to 2000: {early_exc:.1f}%")
    print(f"   - Average 'Excellent' share from 2011 onward: {recent_exc:.1f}%")
    if recent_exc > early_exc:
        print("   -> Yes, the proportion of 'Excellent' (9+) reviews is higher in recent years.")
    else:
        print("   -> No, the proportion of 'Excellent' (9+) reviews has not increased overall.")

# Insight 3: Does editors_choice correlate with high scores?
corr_val = df["editors_choice_flag"].corr(df["score"])
ec_summary = df.groupby("editors_choice")["score"].agg(["count", "mean", "median"])
print("\n3. Relationship between editors_choice and score:")
print(f"   - Pearson correlation between editors_choice (1/0) and score: {corr_val:.3f}")
print(ec_summary.round(2))
print("   -> Yes, Editor's Choice ('Y') games have noticeably higher average and median scores than non-Editor's Choice ('N') games.")

print("\n" + "=" * 60)
print(f"ALL SCENARIOS COMPLETED. Graphs saved in '{GRAPH_FOLDER}/'.")
print("=" * 60)
